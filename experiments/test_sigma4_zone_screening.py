"""Independent infinite binary controls for the marked-zone checker."""

import unittest
from dataclasses import replace
from itertools import product
from math import factorial
from unittest.mock import patch

from sigma4_joint_zones import Answer, DFA, Domains, automaton, marked, verify_marked_path
import sigma4_zone_cover as cover


LETTERS = ("a", "b")
ZONES = ("ab", "ab")
MARKERS = ("#",)
PARITIES = ((0, 0), (1, 0), (0, 1), (1, 1))


def correlated_zones(parities, allowed_firsts):
    # Each word has two nonempty zones. A role can constrain either first
    # letter. The caller supplies all allowed pairs of first letters.
    def step(state, letter):
        if state is None:
            return None
        first_zone, first, parity = state
        if letter == "#":
            if first_zone is not None or not first or parity != parities[0]:
                return None
            return first, "", 0
        return first_zone, first or letter, parity ^ (letter == "a")

    def final(state):
        if state is None:
            return False
        first_zone, first, parity = state
        return (first_zone, first) in allowed_firsts and parity == parities[1]

    return automaton((*LETTERS, "#"), (None, "", 0), step, final)


def block_parity(residue):
    # Exactly (aab)^n, with n modulo two, including the empty even case.
    def step(state, letter):
        if state is None:
            return None
        position, parity = state
        if position == 2:
            return (0, parity ^ 1) if letter == "b" else None
        return (position + 1, parity) if letter == "a" else None

    return automaton(LETTERS, (0, 0), step, lambda state: state == (0, residue))


def witness_word(firsts, parities, n):
    # In each zone increase both runs along factorial powers. The parity
    # shift changes only one finite exponent. FO cannot distinguish a
    # factorial limit of either run from that limit followed by one letter.
    k = factorial(n)
    zones = []
    for first, parity in zip(firsts, parities):
        left, right = "a" * (k + parity), "b" * k
        zones.append(left + right if first == "a" else right + left)
    return "#".join(zones)


class InfiniteBinaryScreeningTest(unittest.TestCase):
    def assert_witness(self, domains, firsts):
        self.assertTrue(all(not d.finite() for d in domains))
        for n, role in product(range(2, 6), range(4)):
            self.assertTrue(domains[role].accepts(witness_word(firsts, PARITIES[role], n)))

    def test_group_valued_marked_tuple_without_common_finite_word(self):
        permitted = {("b", "a")}
        domains = Domains(*(correlated_zones(parities, permitted) for parities in PARITIES))
        self.assert_witness(domains, ("b", "a"))
        self.assertFalse(cover._intersection(domains))
        binder = cover.binary_binder()
        result = marked(domains, ZONES, MARKERS, binder)
        self.assertEqual(result.answer, Answer.YES)
        self.assertEqual(verify_marked_path(domains, ZONES, MARKERS, result.path,
                                            cover.binary_binder()), Answer.YES)
        before, after = result.path
        self.assertNotEqual(before.exit.u, after.entry.u)
        altered = replace(after, entry=before.entry)
        self.assertEqual(verify_marked_path(domains, ZONES, MARKERS, (before, altered), binder),
                         Answer.NO)

    def test_incompatible_branches_across_a_marker(self):
        correlated = {("a", "a"), ("b", "b")}
        all_pairs = set(product(LETTERS, repeat=2))
        only_first_a = {pair for pair in all_pairs if pair[0] == "a"}
        only_second_b = {pair for pair in all_pairs if pair[1] == "b"}
        allowed = (correlated, correlated, only_first_a, only_second_b)
        domains = Domains(*(correlated_zones(r, f) for r, f in zip(PARITIES, allowed)))
        self.assertTrue(all(not d.finite() for d in domains))
        binder = cover.binary_binder()
        # The common source must have equal zone-leading letters. Each
        # separate target arm forces a different value for that single mode.
        self.assertEqual(marked(domains, ZONES, MARKERS, binder).answer, Answer.NO)
        for retained, first in (("v1", "a"), ("v2", "b")):
            relaxed = "v2" if retained == "v1" else "v1"
            weakened = domains._replace(**{relaxed: correlated_zones(PARITIES[Domains._fields.index(relaxed)],
                                                                       all_pairs)})
            self.assert_witness(weakened, (first, first))
            result = marked(weakened, ZONES, MARKERS, binder)
            self.assertEqual(result.answer, Answer.YES)
            self.assertEqual(verify_marked_path(weakened, ZONES, MARKERS, result.path,
                                                cover.binary_binder()), Answer.YES)

    def test_tighter_resources_keep_a_true_group_instance_unknown(self):
        even, odd = block_parity(0), block_parity(1)
        domains = Domains(even, even, odd, odd)
        self.assertTrue(all(not d.finite() for d in domains))
        for n in range(2, 6):
            even_word = "aab" * factorial(n)
            odd_word = even_word + "aab"
            self.assertTrue(even.accepts(even_word))
            self.assertTrue(odd.accepts(odd_word))
            self.assertFalse(even.accepts(odd_word))
        # The common factorial term and its additional block are FO
        # equivalent. Block parity cannot be erased by capped run lengths.
        for bounds in (cover.CoverLimits(monoid=1), cover.CoverLimits(contents=16)):
            with self.subTest(bounds=bounds), patch.object(cover, "noncovering", wraps=cover.noncovering) as lower:
                outcome = marked(domains, ("ab",), (), cover.binary_binder(bounds))
                self.assertEqual(outcome.answer, Answer.UNKNOWN)
                self.assertTrue(lower.called)
                self.assertTrue(any(step.verdict is Answer.UNKNOWN for step in outcome.path))

    def test_binary_group_successor_lower_backend_exhausts_only_a_negative(self):
        even = DFA(LETTERS, ((1, 0), (0, 1)), 0, {0})
        odd = DFA(LETTERS, even.rows, 0, {1})
        used_a = DFA(LETTERS, ((1, 0), (1, 1)), 0, {1})
        only_b = DFA(LETTERS, used_a.rows, 0, {0})
        positive = Domains(even, odd, odd, even)
        negative = Domains(even, odd, used_a, only_b)
        self.assertTrue(all(not d.finite() for d in (*positive, *negative)))
        with patch.object(cover, "sigma3", wraps=cover.sigma3) as ratings:
            self.assertEqual(cover.noncovering(positive), Answer.YES)
            self.assertTrue(ratings.called)
        self.assertEqual(cover.noncovering(positive, cover.CoverLimits(monoid=1)), Answer.UNKNOWN)
        self.assertEqual(cover.noncovering(negative), Answer.NO)
        self.assertEqual(cover.noncovering(negative, cover.CoverLimits(monoid=1)), Answer.UNKNOWN)


if __name__ == "__main__":
    unittest.main()

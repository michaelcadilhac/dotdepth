import itertools
import unittest
from dataclasses import replace

from sigma4_joint_zones import Answer, DFA, Domains, automaton, marked, synchronized_tokens, verify_marked_path
from sigma4_zone_cover import CoverLimits, _capped, _token_cover, binary_binder, binary_mixed, noncovering


def finite(words, alphabet=("a", "b", "#")):
    prefixes = {word[:i] for word in words for i in range(len(word) + 1)}
    def step(word, a):
        return word + a if word is not None and word + a in prefixes else None
    return automaton(alphabet, "", step, lambda word: word in words)


class JointZonesTest(unittest.TestCase):
    def test_joint_source_and_cross_zone_states(self):
        u = finite({"a#a", "b#b"})
        left = finite({"a#a", "a#b", "b#a"})
        right = finite({"b#b", "a#b", "b#a"})
        def solve(first, second):
            return marked(Domains(u, u, first, second), ["ab", "ab"], ["#"], binary_binder())
        self.assertEqual(solve(left, right).answer, Answer.NO)
        for target in [left, right]:
            solution = solve(target, target)
            self.assertEqual(solution.answer, Answer.YES)
            before, after = solution.path
            self.assertEqual(u.step(before.exit.u, "#"), after.entry.u)
            roles = Domains(u, u, target, target)
            self.assertEqual(verify_marked_path(roles, ["ab", "ab"], "#", solution.path,
                                                binary_binder()), Answer.YES)
            altered = replace(after, entry=before.entry)
            self.assertEqual(verify_marked_path(roles, ["ab", "ab"], "#", (before, altered),
                                                binary_binder()), Answer.NO)

    def test_empty_zone_empty_language_and_carrier_validation(self):
        one = finite({"#"})
        empty = finite(set())
        for other, expected in [(one, Answer.YES), (empty, Answer.NO)]:
            answer = marked(Domains(one, one, one, other), ["", ""], "#", binary_binder())
            self.assertEqual(answer.answer, expected)
        with self.assertRaises(ValueError):
            marked(Domains(*([finite({"aa"})] * 4)), ["a", "b"], "#", binary_binder())
        with self.assertRaises(ValueError):
            synchronized_tokens(Domains(*([finite({"a#b"})] * 4)), "ab", "#", binary_binder())

    def test_unknown_and_certain_paths_do_not_merge(self):
        d = finite({"a#a", "b#b"})
        domains = Domains(d, d, d, d)
        def uncertain(piece):
            return Answer.UNKNOWN if piece.u.accepts("a") else binary_mixed(piece)
        self.assertEqual(marked(domains, ["ab", "ab"], "#", uncertain).answer, Answer.YES)
        result = marked(domains, ["ab", "ab"], "#", lambda _: Answer.UNKNOWN)
        self.assertEqual(result.answer, Answer.UNKNOWN)
        self.assertTrue(all(piece.verdict is Answer.UNKNOWN for piece in result.path))

    def test_finite_domains_exhaustive(self):
        # Selection of six correlated languages, all 6^4 role assignments.
        sets = [set(), {"a#b"}, {"b#a"}, {"a#a", "b#b"}, {"a#a", "b#a"}, {"b#b", "a#b"}]
        languages = [finite(words) for words in sets]
        bind = binary_binder()
        for indices in itertools.product(range(len(sets)), repeat=4):
            domains = Domains(*(languages[i] for i in indices))
            expected = Answer.YES if set.intersection(*(sets[i] for i in indices)) else Answer.NO
            self.assertEqual(marked(domains, ["ab", "ab"], "#", bind).answer, expected, indices)

    def test_cap_regular_images_and_cycle_residues(self):
        # Alternating residues on a; b preserves the residue.
        even = DFA(("a", "b"), ((1, 0), (0, 1)), 0, frozenset([0]))
        odd = DFA(even.alphabet, even.rows, 0, frozenset([1]))
        self.assertEqual(binary_mixed(Domains(even, even, odd, even)), Answer.YES)
        for p, q in itertools.product(range(3), repeat=2):
            for domain in [even, odd]:
                capped = _capped(domain, 2, p, q)
                for blocks in [(), ((1, 2),), ((2, 1), (1, 1))]:
                    variable = q == 2 or any(i == 2 for i, _ in blocks)
                    total = q + sum(i for i, _ in blocks)
                    self.assertEqual(capped.accepts(blocks), variable or total % 2 in domain.final)

    def test_token_noncovering_compiler(self):
        empty_word = finite({""}, ("a", "b"))
        a, b = finite({"a"}, ("a", "b")), finite({"b"}, ("a", "b"))
        source, first, second, special = _token_cover(Domains(b, a, a, empty_word))
        self.assertTrue(source.accepts("<a><a>"))
        self.assertTrue(first.accepts("<a>"))
        self.assertTrue(second.accepts("<>"))
        self.assertTrue(special.accepts("<a><b><a>"))
        for invalid in ["", "<a>", "<b><b>", "<a><b", "<b>a"]:
            self.assertFalse(special.accepts(invalid))

    def test_lower_table_common_source_and_nonempty_semigroup(self):
        even = DFA(("a",), ((1,), (0,)), 0, frozenset([0]))
        odd = DFA(even.alphabet, even.rows, 0, frozenset([1]))
        query = (even, odd, even, odd)
        self.assertEqual(noncovering(query), Answer.YES)
        self.assertEqual(noncovering(query, None), Answer.YES)
        self.assertEqual(noncovering(query, CoverLimits(monoid=1)), Answer.UNKNOWN)
        zero, one = finite({""}, ("a",)), finite({"a"}, ("a",))
        self.assertEqual(noncovering((zero, one, one, zero)), Answer.NO)

    def test_incomplete_lower_table_never_proves_a_negative(self):
        # These disjoint regular languages have a genuine comparison at the
        # factorial limit of repetitions of the same finite block.
        rows = ((1, 4), (4, 2), (3, 4), (4, 0), (4, 4))
        even = DFA(("a", "b"), rows, 0, {0})
        odd = DFA(("a", "b"), rows, 0, {2})
        roles = Domains(even, even, odd, even)
        answer = marked(roles, ["ab"], [], binary_binder(CoverLimits(monoid=1)))
        self.assertEqual(answer.answer, Answer.UNKNOWN)

    def test_same_word_is_not_required_in_unary_zones(self):
        def parity(n):
            def step(state, a):
                if state is None:
                    return None
                phase, x = state
                if a == "#" and not phase:
                    return (1, 0) if x == n else None
                return (phase, 1 - x) if a == ("a", "b")[phase] else None
            return automaton(("a", "b", "#"), (0, 0), step, lambda state: state == (1, n))
        even, odd = parity(0), parity(1)
        result = marked(Domains(even, odd, even, odd), ["a", "b"], "#", binary_binder())
        self.assertEqual(result.answer, Answer.YES)

    def test_recurring_aperiodic_obstruction(self):
        # The base DFA accepts once a completed d gap has no clean c gap.
        actions = {
            "a": (0, 1, 3, 4, 4, 5, 6), "b": (0, 1, 2, 2, 4, 5, 6),
            "c": (0, 2, 5, 5, 2, 5, 6), "d": (1, 6, 6, 6, 6, 1, 6),
        }
        decode = {"aa": "a", "ab": "b", "ba": "c", "bb": "d"}
        def step(state, symbol):
            if state is None:
                return None
            head, gap = state
            if gap is None:
                return (head, "") if symbol == "#" else None
            if symbol == "#":
                return None
            if not gap:
                return head, symbol
            return actions[decode[gap + symbol]][head], None
        def stream(accept):
            return automaton(("a", "b", "#"), (0, None), step,
                             lambda state: state is not None and state[1] is None and (state[0] == 6) == accept)
        # Verify the endpoint actions of the genuine comparison, built from
        # a <=_1 ab, the polynomial lift and the identical c,d prefixes.
        def mul(x, y):
            return tuple(y[r] for r in x)
        def omega(x):
            y = x
            while mul(y, y) != y:
                y = mul(y, x)
            return y
        left, right = actions["a"], mul(actions["a"], actions["b"])
        for marker in [None, "c", "d"]:
            if marker is not None:
                left, right = mul(actions[marker], left), mul(actions[marker], right)
            e = omega(right)
            left, right = e, mul(mul(e, left), e)
        self.assertEqual((left[0], right[0]), (5, 6))
        source, target = stream(False), stream(True)
        # A fully synchronized program has identical finite payloads at every
        # step. This is a terminal miss on valid streams, even with powers.
        result = synchronized_tokens(Domains(source, source, target, source), "ab", "#", binary_binder())
        self.assertEqual(result.answer, Answer.NO)
        self.assertEqual(synchronized_tokens(Domains(*([target] * 4)), "ab", "#",
                                                   binary_binder()).answer, Answer.YES)


if __name__ == "__main__":
    unittest.main()

import unittest
from dataclasses import replace

from finite_input import OrderedQuery
from finite_terms import FiniteMorphism, TermGraph, TermNode
from proof_replay import (
    AlignmentPath, Certificate, Checker, Judgment, PathGuard, Period, Proof, TermPool,
    Tokens, verify,
)


class ProofReplayTests(unittest.TestCase):
    def setUp(self):
        self.morphism = FiniteMorphism(3, {"a": (1, 2, 0), "b": (0, 0, 0)})
        self.terms = TermPool()
        self.a = self.terms.letter("a")
        self.b = self.terms.letter("b")
        self.checker = Checker(tuple(self.morphism.images), self.terms)

    def certificate(self, proofs, root=None):
        if root is None:
            root = len(proofs) - 1
        return Certificate(tuple(self.morphism.images), self.terms.graph(), tuple(proofs), root, "test")

    def test_group_shift_checks_each_endpoint(self):
        proofs = [Proof("power_shift", (self.a, 0), level=4)]
        query = OrderedQuery((0, 1, 2), (1, 2, 0))
        cert = self.certificate(proofs)
        self.assertEqual(verify(self.morphism, query, cert).status, "accepted")
        self.assertEqual(verify(self.morphism, replace(query, target=(1, 1, 0)), cert).status, "invalid")
        self.assertEqual(verify(self.morphism, OrderedQuery(query.target, query.source), cert).status, "invalid")

    def test_downsets_and_polynomial_sandwich(self):
        ab = self.terms.mul(self.a, self.b)
        ba = self.terms.mul(self.b, self.a)
        cycle = self.terms.omega(ab)
        self.checker.append(Proof("scattered", (ba, cycle)))
        with self.assertRaisesRegex(ValueError, "downsets"):
            self.checker.append(Proof("scattered", (ba, ab)))
        for parent in range(3):
            self.checker.append(Proof("sandwich", (parent,)))
        claim = self.checker.judgments[-1]
        self.assertEqual(claim.level, 4)
        self.assertNotEqual(claim.left, claim.right)
        with self.assertRaisesRegex(ValueError, "level four"):
            self.checker.append(Proof("sandwich", (3,)))

    def test_scattered_state_limit_reports_inconclusive(self):
        aa = self.terms.mul(self.a, self.a)
        proofs = [
            Proof("scattered", (self.a, aa)),
            Proof("sandwich", (0,)),
            Proof("sandwich", (1,)),
            Proof("sandwich", (2,)),
        ]
        query = OrderedQuery((0, 1, 2), (1, 2, 0))
        result = verify(self.morphism, query, self.certificate(proofs), state_limit=1)
        self.assertEqual(result.status, "resource_exhausted")

    def test_period_uses_proved_replacements_and_raw_support(self):
        a_power = self.terms.omega(self.a)
        shift = self.terms.mul(a_power, self.a)
        tokens = Tokens(("i", "j"), (shift, a_power), (("i", "j", 0),))
        graph = TermGraph((TermNode("letter", letter="i"),))
        period = Period(tokens, ("j",), graph, 0)
        self.checker.append(Proof("power_shift", (self.a, 1), level=2))
        claim = self.checker.append(Proof("period", data=period))
        frame = self.terms.omega(a_power)
        self.assertEqual(claim, Judgment(3, frame, self.terms.sandwich(frame, shift)))
        no_proof = replace(period, tokens=replace(tokens, replacements=()))
        with self.assertRaisesRegex(ValueError, "period guard"):
            self.checker.append(Proof("period", data=no_proof))
        with self.assertRaisesRegex(ValueError, "period guard"):
            self.checker.append(Proof("period", data=replace(period, period=("j", "j"))))
        proofs = (Proof("power_shift", (self.a, 1), level=2), Proof("period", data=period),
                  Proof("sandwich", (1,)))
        ep = self.checker.append(proofs[-1])
        values = self.morphism.evaluate(self.terms.graph())
        query = OrderedQuery(values[ep.left], values[ep.right])
        self.assertEqual(verify(self.morphism, query, self.certificate(proofs)).status, "accepted")

    def test_path_bridges_must_name_the_actual_projections(self):
        a_power = self.terms.omega(self.a)
        shift = self.terms.mul(a_power, self.a)
        tokens = Tokens(("i", "j"), (shift, a_power), (("i", "j", 0),))
        graph = TermGraph((TermNode("letter", letter="edge"),))
        guard = PathGuard(FiniteMorphism(2, {"edge": (1, 1)}), 0, (1,))
        path = AlignmentPath(tokens, (("edge", "i", "j"),), graph, 0, shift, a_power, 1, 2, guard)
        self.checker.append(Proof("power_shift", (self.a, 1), level=2))
        self.checker.append(Proof("refl", (shift,), level=2))
        self.checker.append(Proof("refl", (a_power,), level=2))
        claim = self.checker.append(Proof("align_path", data=path))
        self.assertEqual(claim, Judgment(3, a_power, self.terms.sandwich(a_power, shift)))
        with self.assertRaisesRegex(ValueError, "second path bridge"):
            self.checker.append(Proof("align_path", data=replace(path, from_projection=1)))
        with self.assertRaisesRegex(ValueError, "regular constraint"):
            self.checker.append(Proof("align_path", data=replace(path, guard=replace(guard, accepting=(0,)))))

    def test_transitivity_rejects_equal_action_with_different_syntax(self):
        a_power = self.terms.omega(self.a)
        same_action = self.terms.omega(a_power)
        self.checker.append(Proof("refl", (a_power,), level=4))
        self.checker.append(Proof("refl", (same_action,), level=4))
        with self.assertRaisesRegex(ValueError, "common named term"):
            self.checker.append(Proof("trans", (0, 1)))

    def test_substitution_and_product(self):
        self.checker.append(Proof("power_shift", (self.a, 0), level=4))
        substituted = self.checker.append(Proof("substitution", (0,), data=(self.b, self.a)))
        b_power = self.terms.omega(self.b)
        self.assertEqual(substituted, Judgment(4, b_power, self.terms.mul(b_power, self.b)))
        context = self.checker.append(Proof("refl", (self.a,), level=4))
        result = self.checker.append(Proof("product", (2, 1)))
        self.assertEqual(result, Judgment(4, self.terms.mul(context.left, substituted.left),
                                         self.terms.mul(context.right, substituted.right)))


if __name__ == "__main__":
    unittest.main()

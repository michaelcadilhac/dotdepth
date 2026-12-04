import unittest

from sigma4_equation_registers import DFA, Registers
from sigma4_rank_limits import RankSystem
from sigma4_rank_seams import profile, unbounded, verify_connectors
from test_sigma4_rank_limits import gate


class RankSeamsTest(unittest.TestCase):
    def test_erasing_and_repeated_boundaries(self):
        h = {"A": "ABCA", "B": "", "C": "C"}
        self.assertTrue(unbounded(h, ("A", "C")))
        self.assertFalse(unbounded(h, ("A", "A")))
        self.assertFalse(unbounded({"A": "BB", "B": ""}, ("B", "B")))
        self.assertFalse(unbounded({"A": "BA", "B": "B"}, ("B", "A")))
        self.assertTrue(unbounded({"A": "BA", "B": "B"}, ("B", "B")))

    def test_periodic_connectors(self):
        k = Registers(DFA(("a",), ((1,), (0,)), 0, {0}))
        a = k.literal("a")
        s = RankSystem(k, {"A": "ABA", "B": "BAB"}, {"A": a, "B": a})
        both = frozenset("AB")
        good = {("A", "B"), ("B", "A")}
        self.assertEqual(profile(s), (good, {both}, {both}))
        one, flip = k.identity, a.value
        reps = {one: "", flip: "a"}
        colors = {i: i for i in both}
        cuts = {"A": (one, flip), "B": (flip, one)}
        self.assertFalse(verify_connectors(s, reps, colors, [(one, cuts, good)]))
        with self.assertRaisesRegex(ValueError, "unbounded unabsorbed"):
            verify_connectors(s, reps, colors, [])
        with self.assertRaisesRegex(ValueError, "inner action"):
            verify_connectors(s, reps, colors, [(one, cuts, good | {("A", "A")})])

    def test_proved_gate_exclusion(self):
        s = gate()
        frequent, compressed, failed = profile(s)
        self.assertEqual(len(frequent), 11)
        self.assertIn(("U", "V"), frequent)
        self.assertEqual(compressed, {frozenset(s.h)})
        self.assertEqual(failed, compressed)
        m = s.actions()
        self.assertEqual((len(set(m["U"])), len(set(m["V"]))), (6, 5))


if __name__ == "__main__":
    unittest.main()

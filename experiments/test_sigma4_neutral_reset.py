import unittest

from sigma4_equation_registers import DFA, Registers
from sigma4_rank_limits import RankSystem
from sigma4_neutral_reset import reset_terms


def crossing():
    # Disjoint copies in one DFA. Retain the complete action on every state.
    gate = [(0, 1, 3, 4, 4, 5, 6), (0, 1, 2, 2, 4, 5, 6),
            (0, 2, 5, 5, 2, 5, 6), (1, 6, 6, 6, 6, 1, 6)]
    alphabet = "abcdefghijkl01"
    rows = []
    for state in range(21):
        r, q = divmod(state, 7)
        rows.append(tuple(7*r + gate[i%4][q] if r == i//4 else state for i in range(14)))
    k = Registers(DFA(tuple(alphabet), rows, 0, {5}))
    literals = list(map(k.literal, alphabet))
    def pair(a, b, c, d, level):
        x, y = a, k.mul(a, b)
        for mark in (None, c, d)[:level-1]:
            if mark is not None:
                x, y = k.mul(mark, x), k.mul(mark, y)
            e = k.power(y)
            x, y = e, k.mul(e, x, e)
        return x, y
    p, q = pair(*literals[:4], 3)
    x, X = pair(*literals[4:8], 4)
    y, Y = pair(*literals[8:12], 4)
    zero, one = literals[-2:]
    seeds = {"a": k.mul(zero, p, x, y), "b": k.mul(one, p, x, y),
             "U": k.mul(zero, q, x, y), "X": k.mul(zero, q, X, y),
             "Y": k.mul(zero, q, x, Y)}
    h = {i: "ab" + i + "ba" for i in seeds}
    permanent = [(3, "a", "U"), (4, "U", "X"), (4, "U", "Y")]
    # Also exercise an ordinary (non-permanent) level-two induction on a
    # second reset block, with the same finite neutral action.
    seeds.update(C=seeds["a"], V=seeds["U"])
    h.update(C="CCC", V="CCCVCCC")
    return RankSystem(k, h, seeds, [(2, "C", "CC"), (2, "CC", "C"), (2, "C", "V")],
                      permanent=permanent, growth="CV")


class ResetTest(unittest.TestCase):
    def test_shared_nonparallel_crossings(self):
        s = crossing()
        k = s.run
        cert = s.synthesize()
        t = reset_terms(s, cert, "abC")
        self.assertEqual(len({t[i].value for i in "aUXY"}), 4)
        self.assertTrue(k.proves(2, t["C"], t["V"]))
        self.assertNotEqual(t["C"].value, t["V"].value)
        for level, a, b in s.permanent:
            self.assertTrue(k.proves(level, t[a], t[b]))
        for i in "UXY":
            self.assertEqual(s.expand(i).count(i), 1)
            self.assertNotIn(i, s.expand("ab"))
        # Distinct adjacent cuts share the same subject node.
        u = k.mul(t["U"], t["U"])
        self.assertTrue(k.proves(3, k.mul(t["a"], t["a"]), u))
        self.assertTrue(k.proves(4, u, k.mul(t["X"], t["U"])))
        self.assertTrue(k.proves(4, u, k.mul(t["U"], t["Y"])))
        with self.assertRaisesRegex(ValueError, "non-neutral residual"):
            reset_terms(s, cert, "a")
        with self.assertRaisesRegex(ValueError, "neutral group"):
            reset_terms(s, cert, "abCU")


if __name__ == "__main__":
    unittest.main()

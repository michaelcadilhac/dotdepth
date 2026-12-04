import unittest
from dataclasses import replace

from sigma4_equation_registers import DFA, Registers
from sigma4_rank_limits import RankSystem


def gate():
    actions = {"a": (0, 1, 3, 4, 4, 5, 6), "b": (0, 1, 2, 2, 4, 5, 6),
               "c": (0, 2, 5, 5, 2, 5, 6), "d": (1, 6, 6, 6, 6, 1, 6)}
    k = Registers(DFA(tuple(actions), tuple(zip(*actions.values())), 0, {5}))
    a, b, c, d = map(k.literal, actions)
    def repeat(t):
        return k.mul(*([t] * 7))
    p = repeat(k.mul(a, b))
    h = {"U": "UUU", "V": "UUUVUUU", "c": "c", "d": "d"}
    seeds = {"U": p, "V": k.mul(p, a, p), "c": c, "d": d}
    rules = [(2, "U", "V")]
    def symmetric(i, j):
        for l in range(1, 5):
            rules.extend(((l, i, j), (l, j, i)))
    symmetric("U", "UU")
    symmetric("V", "UVU")
    for t, level, left, right in (("X", 3, "cU", "cV"), ("Y", 4, "dX", "dXcUX")):
        block = "".join(h[i] for i in right)
        h[t] = (t*3 + block)*2 + t*3
        seeds[t] = repeat(k.mul(*(seeds[i] for i in right)))
        symmetric(t, t*2)
        symmetric(t, t+right+t)
        rules.append((level, t, t+left+t))
    return RankSystem(k, h, seeds, rules, growth="UV")


class RankLimitsTest(unittest.TestCase):
    def test_gate(self):
        system = gate()
        cert = system.synthesize()
        ports = system.bind(cert)
        k = system.run
        x, y = ports["Y"], k.mul(*(ports[i] for i in "YdXY"))
        self.assertTrue(k.proves(4, x, y))
        self.assertEqual((x.value[0], y.value[0]), (5, 6))
        # Carry the proved pair through synchronized copies of Thue–Morse.
        # Neither the verifier nor the observer imposes a prefix equation.
        lifted = RankSystem(k, {"L": "LM", "M": "ML", "R": "RS", "S": "SR"},
                            {"L": x, "M": k.literal("a"), "R": y, "S": k.literal("a")},
                            permanent=[(4, "L", "R"), (4, "M", "S")])
        pair = lifted.bind(lifted.synthesize())
        self.assertTrue(k.proves(4, pair["L"], pair["R"]))
        self.assertEqual((pair["L"].value[0], pair["R"].value[0]), (5, 6))

    def test_missing_rank_checks(self):
        k = Registers(DFA(("a", "b"), ((0, 0),), 0, {0}))
        a, b = map(k.literal, "ab")
        h = {"X": "XXX", "Y": "XXXYXXX"}
        with self.assertRaisesRegex(ValueError, "full-support"):
            RankSystem(k, h, {"X": a, "Y": b}, growth="XY")
        s = RankSystem(k, h, {"X": a, "Y": k.mul(a, a)},
                       [(2, "X", "XX"), (2, "XX", "X"), (2, "X", "Y")], growth="XY")
        cert = s.synthesize()
        n = len(k.nodes)
        paths = cert.paths.copy()
        del paths[1, "Y", "X"]
        with self.assertRaisesRegex(ValueError, "missing contextual"):
            s.bind(replace(cert, paths=paths))
        matches = cert.matches.copy()
        matches[2, "X", "Y"] = (3, 1, 6)
        with self.assertRaisesRegex(ValueError, "invalid matched"):
            s.bind(replace(cert, matches=matches))
        self.assertEqual(len(k.nodes), n)

    def test_periodic_and_permanent(self):
        k = Registers(DFA(("a", "b"), ((1, 0), (0, 0)), 0, {0}))
        a, b = map(k.literal, "ab")
        h = {"A": "B", "B": "C", "C": "B"}
        s = RankSystem(k, h, {"A": a, "B": a, "C": b})
        self.assertEqual(s.actions(), {"A": b.value, "B": a.value, "C": b.value})
        e = k.power(a)
        shifted = k.mul(e, a)
        seeds = {"L": e, "R": shifted}
        with self.assertRaisesRegex(ValueError, "expansion-compatible"):
            RankSystem(k, {"L": "LL", "R": "R"}, seeds, permanent=[(4, "L", "R")])
        with self.assertRaisesRegex(ValueError, "seed comparison"):
            RankSystem(k, {"L": "L", "R": "R"}, {"L": a, "R": b}, permanent=[(4, "L", "R")])
        system = RankSystem(k, {"L": "LLL", "R": "RRR"}, seeds, permanent=[(4, "L", "R")])
        ports = system.bind(system.synthesize())
        self.assertTrue(k.proves(4, ports["L"], ports["R"]))
        self.assertNotEqual(ports["L"].value, ports["R"].value)


if __name__ == "__main__":
    unittest.main()

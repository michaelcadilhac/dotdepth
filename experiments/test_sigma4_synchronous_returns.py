import random
import unittest

from sigma4_equation_registers import DFA, Registers
from sigma4_rank_limits import RankSystem
from sigma4_synchronous_returns import compile_returns, substitute
from test_sigma4_neutral_reset import crossing


def windows(compilation, limit=5):
    """An independent BΣ₂ observer never used in the grouping calculation."""
    def summary(s):
        return s[:limit], s[-limit:], frozenset(
            s[i:i+limit] for i in range(len(s) - limit + 1))
    def mul(x, y):
        return ((x[0] + y[0])[:limit], (x[1] + y[1])[-limit:],
                x[2] | y[2] | summary(x[1] + y[0])[2])
    def fold(seq):
        a = summary("")
        for b in seq:
            a = mul(a, b)
        return a
    def omega(x):
        y = x
        for _ in range(2*limit+2):
            z = mul(y, x)
            if z == y:
                return y
            y = z
        raise AssertionError("window powers did not stabilize")
    todo = list(compilation.ports.values())
    seen = set(todo)
    for t in todo:
        if t.op in ("mul", "power"):
            for u in t.args:
                if u not in seen:
                    seen.add(u)
                    todo.append(u)
    values = {}
    for t in sorted(todo, key=lambda t: t.index):
        if t.op == "empty":
            values[t] = summary("")
        elif t.op == "literal":
            values[t] = summary(t.args[0])
        elif t.op == "mul":
            values[t] = mul(*(values[u] for u in t.args))
        elif t.op == "power":
            values[t] = omega(values[t.args[0]])
        else:
            raise AssertionError("opaque variable in ground replacement")
    final = {i: values[compilation.ports[i]] for i in compilation.g}
    for operator in (compilation.g, compilation.modified):
        if substitute(operator, final, fold, omega) != final:
            raise AssertionError("unstable independent window observation")


class SynchronousTest(unittest.TestCase):
    def test_crossings_and_growth(self):
        s = crossing()
        c = compile_returns(s, s.synthesize())
        self.assertEqual({i: t.value for i, t in c.ports.items()}, s.actions())
        self.assertEqual(len({c.ports[i].value for i in "aUXY"}), 4)
        self.assertTrue(c.marks)
        windows(c)

    def test_nonparallel_fringes_transients_and_erasure(self):
        actions = [(0, 1, 3, 4, 4, 5, 6), (0, 1, 2, 2, 4, 5, 6),
                   (0, 2, 5, 5, 2, 5, 6), (1, 6, 6, 6, 6, 1, 6), tuple(range(7))]
        k = Registers(DFA(tuple("abcd#"), tuple(zip(*actions)), 0, {5}))
        a, b, c, d, tag = map(k.literal, "abcd#")
        x, y = a, k.mul(a, b)
        for mark in (None, c, d):
            if mark:
                x, y = k.mul(mark, x), k.mul(mark, y)
            f = k.power(y)
            x, y = f, k.mul(f, x, f)
        h = {"A": "xAcAx", "B": "BBcBy", "x": "xxcxx", "y": "yycyy",
             "c": "de", "d": "d", "e": ""}
        s = RankSystem(k, h, {"A": x, "x": x, "B": y, "y": y,
                               "c": tag, "d": tag, "e": a},
                       permanent=[(4, "A", "B"), (4, "x", "B"), (4, "x", "y")])
        result = compile_returns(s, s.synthesize())
        self.assertEqual(result.ports["e"].op, "empty")
        self.assertEqual((result.ports["A"].value[0], result.ports["B"].value[0]), (5, 6))
        self.assertGreater(result.grouping, 1)
        windows(result)

    def test_public_recursive_gate(self):
        from test_sigma4_rank_limits import gate
        s = gate()
        c = compile_returns(s, s.synthesize())
        self.assertEqual(c.ports["Y"].value[0], 5)
        self.assertEqual(s.run.mul(*(c.ports[i] for i in "YdXY")).value[0], 6)
        windows(c)

    def test_random_one_observer_all_component_shapes(self):
        rng = random.Random(2847)
        for _ in range(35):
            names = "abc"
            h = {i: "".join(rng.choices(names, k=rng.randrange(4))) for i in names}
            k = Registers(DFA(tuple(names), ((0, 0, 0),), 0, {0}))
            s = RankSystem(k, h, {i: k.literal(i) for i in names})
            result = compile_returns(s, s.synthesize())
            windows(result, 7)


if __name__ == "__main__":
    unittest.main()

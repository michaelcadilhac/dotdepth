import unittest

from sigma4_equation_registers import Answer, DFA, Domain, Registers, generate, compose
from sigma4_zone_cover import CoverLimits, lower_star
from test_sigma4_joint_zones import finite


def trivial(alphabet="ab"):
    return DFA(tuple(alphabet), ((0,) * len(alphabet),), 0, {0})


def singleton(word):
    return Domain(finite({word}, ("a", "b")), (0,))


class EquationRegistersTest(unittest.TestCase):
    def test_missing_equations_and_forbidden_alias(self):
        k = Registers(trivial())
        a, b = singleton("a"), singleton("b")
        self.assertEqual(k.bind_binary(a, a, a, b), (Answer.NO, ()))
        self.assertFalse(k.nodes)
        _, (z, x, y, t) = k.bind_binary(a, a, a, a)
        _, (other, _, foreign, _) = k.bind_binary(b, b, b, b)
        self.assertEqual(x.value, foreign.value)
        self.assertFalse(k.proves(4, x, foreign))
        with self.assertRaisesRegex(ValueError, "joint premise"):
            k.release(z, x, y, foreign)
        e, f, g = map(k.power, (x, y, t))
        k.mul(e, z, e)
        k.mul(f, other, g)
        with self.assertRaisesRegex(ValueError, "exact power or product"):
            k.release(z, x, y, t)
        target = k.mul(f, z, g)
        n = len(k.nodes)
        self.assertEqual(k.release(z, x, y, t), (e, target))
        self.assertEqual(len(k.nodes), n)
        with self.assertRaisesRegex(ValueError, "created in this run"):
            k.mul(e, Registers(trivial()).literal("a"))

    def test_factored_star(self):
        k = Registers(trivial())
        a, b, ab = map(singleton, ("a", "b", "ab"))
        self.assertEqual(k.bind_star((ab,), (a,), (a, b)), (Answer.NO, ()))
        self.assertFalse(k.nodes)
        ans, ((x,), (y, z), (t,)) = k.bind_star((ab,), (a, b), (ab,))
        self.assertIs(ans, Answer.YES)
        self.assertTrue(k.proves(3, x, k.mul(y, z)))
        self.assertTrue(k.proves(3, x, t))
        self.assertFalse(k.proves(3, x, y))
        self.assertFalse(k.proves(3, x, k.mul(z, y)))
        self.assertEqual(len({x, y, z, t}), 4)

    def test_observer_fibers_and_actual_lower_solver(self):
        even = DFA(("a", "b"), ((1, 2), (0, 2), (2, 2)), 0, {0})
        odd = DFA(even.alphabet, even.rows, 0, {1})
        self.assertEqual(lower_star((even, odd, even)), Answer.YES)
        cap = Registers(even, CoverLimits(monoid=1))
        e, o = Domain(even, (0, 1, 2)), Domain(odd, (1, 0, 2))
        self.assertEqual(cap.bind_star((e,), (o,)), (Answer.UNKNOWN, ()))
        self.assertFalse(cap.nodes)
        k = Registers(even)
        self.assertEqual(k.bind_star((e,), (Domain(odd, e.image),)), (Answer.NO, ()))
        ans, ((x,), (y,)) = k.bind_star((e,), (o,))
        self.assertIs(ans, Answer.YES)
        self.assertNotEqual(x.value, y.value)
        self.assertTrue(k.proves(3, x, y))

    def test_aperiodic_bridges_keep_group_actions(self):
        k = Registers(DFA(("a", "b"), ((1, 0), (0, 0)), 0, {0}))
        a, b, one = k.literal("a"), k.literal("b"), k.mul()
        e = k.power(a)
        self.assertNotEqual(e.value, k.mul(e, a).value)
        for x, y in [(k.mul(e, a), e), (k.mul(a, e), e), (k.mul(one, a), a),
                     (k.power(e), e), (k.power(k.mul(a, k.mul(a, a), a, a)), e),
                     (k.mul(a, k.power(k.mul(b, a))), k.mul(k.power(k.mul(a, b)), a)),
                     (k.mul(a, b, a), k.mul(a, k.mul(b, a)))]:
            self.assertTrue(k.proves(4, x, y) and k.proves(4, y, x))
        self.assertFalse(k.proves(4, a, b))

    def test_core_diagram_generation(self):
        parity = DFA(("a",), ((1,), (0,)), 0, {0})
        short, full = generate(parity, 2), generate(parity, 3)
        self.assertEqual((short.diagrams, full.diagrams), (8, 32))
        self.assertTrue(short.exhaustive and full.exhaustive)
        pair = ((0, 1), (1, 0))
        self.assertNotIn(pair, short.witnessed)
        run, x, y = full.witnessed[pair]
        self.assertTrue(run.proves(4, x, y))
        self.assertEqual((x.value, y.value), pair)
        even = DFA(("a", "b"), ((1, 2), (0, 2), (2, 2)), 0, {0})
        odd = DFA(even.alphabet, even.rows, 0, {1})
        e, o = Domain(even, (0, 1, 2)), Domain(odd, (1, 0, 2))
        menu = [((e,), (o,))]
        limited = generate(even, 2, level=3, stars=menu, limits=CoverLimits(monoid=1))
        self.assertFalse(limited.exhaustive)
        self.assertEqual(limited.unknown, {0})
        solved = generate(even, 2, level=3, stars=menu)
        self.assertTrue(solved.exhaustive)
        self.assertIn((e.image, o.image), solved.witnessed)

    def test_strict_gate(self):
        actions = {"a": (0, 1, 3, 4, 4, 5, 6), "b": (0, 1, 2, 2, 4, 5, 6),
                   "c": (0, 2, 5, 5, 2, 5, 6), "d": (1, 6, 6, 6, 6, 1, 6)}
        k = Registers(DFA(tuple(actions), tuple(zip(*actions.values())), 0, {5}))
        monoid = [k.identity]
        for x in monoid:
            for generator in actions.values():
                z = compose(x, generator)
                if z not in monoid:
                    monoid.append(z)
            y = x
            for _ in range(7):
                y = compose(y, x)
            self.assertEqual(compose(y, x), y)
        self.assertEqual(len(monoid), 37)
        a, b, c, d = map(k.literal, actions)
        x, y = a, k.mul(a, b)
        for mark in (None, c, d):
            if mark:
                x, y = k.mul(mark, x), k.mul(mark, y)
            e = k.power(y)
            x, y = e, k.mul(e, x, e)
        self.assertTrue(k.proves(4, x, y))
        self.assertEqual((x.value[0], y.value[0]), (5, 6))

    def test_public_clock_proof(self):
        # Published positive comparison. Collapse every action deliberately.
        k = Registers(trivial("ABXY|PSpqho"))
        A, B, X, Y, bar, primary, secondary, p, q, h, o = map(k.literal, k.observer.alphabet)
        t = k.power(k.mul(A, B))
        i, j = (k.mul(t, k.mul(x, x), t) for x in (A, B))
        v1, v0 = k.rotation(t, i, j)
        f = k.power(k.mul(X, Y))
        flag = k.mul(f, X, f)
        def code(first, bit, clock):
            return k.mul(first, bar, bit, clock)
        a, b, c = code(f, v0, primary), code(f, v1, primary), code(flag, v0, primary)
        u, v = code(f, v0, secondary), code(f, v1, secondary)
        l, r = k.uniform_insert((a, b), (a, a, a))
        L, R = k.uniform_insert((u, v), (u,))
        d, g = k.mul(c, r), k.mul(c, l)
        D = k.power(d)
        G = k.mul(D, g, D)
        z, wA = k.periodic_insert((c, a, a, b), (a, b, c), D)
        wB = k.mul(z, G, z)
        def frame(outside, inside):
            return k.mul(k.mul(p, outside, o), k.mul(h, inside, o), k.mul(q, outside, o))
        W, U, V = frame(L, z), frame(R, wA), frame(R, wB)
        e, last = k.power(U), k.power(V)
        k.mul(e, W, e)
        target = k.mul(e, W, last)
        shifted = k.mul(e, U)
        self.assertTrue(k.proves(3, W, U))
        self.assertTrue(k.proves(4, U, V))
        self.assertEqual(k.release(W, U, U, V), (e, target))
        self.assertTrue(k.proves(4, shifted, target))
        self.assertFalse(k.proves(2, c, a))

    def test_missing_phase_guard(self):
        k = Registers(trivial())
        a, b = map(k.literal, "ab")
        x, y = k.periodic_insert((a, b), (a, b), k.power(k.mul(b, a)))
        self.assertFalse(k.proves(3, x, y))
        with self.assertRaisesRegex(ValueError, "whole-period"):
            k.periodic_insert((a, b), (a, b), a)


if __name__ == "__main__":
    unittest.main()

"""A hand-checked ordinary rank induction on a periodic observer."""

import unittest
from dataclasses import replace
from math import factorial

from sigma4_equation_registers import DFA, Registers
from sigma4_rank_limits import Certificate, RankSystem


class RankLimitScreeningTest(unittest.TestCase):
    def test_ordinary_obligations_through_four_with_cyclic_actions(self):
        observer = DFA(("a",), ((1,), (2,), (3,), (0,)), 0, {1})
        registers = Registers(observer)
        seed = registers.literal("a")
        rules = [(level, x, y) for level in (2, 3, 4) for x, y in (("A", "AA"), ("AA", "A"))]
        system = RankSystem(registers, {"A": "AAA"}, {"A": seed}, rules, growth="A")
        matches, paths = {}, {}

        def match_path(level, x, y):
            if x == y:
                return
            self.assertTrue(x and y)
            if level == 1:
                paths[level, x, y] = ((0, x, y),)
            elif len(x) < len(y):
                paths[level, x, y] = ((0, "A", "AA"),) * (len(y) - len(x))
            else:
                paths[level, x, y] = ((0, "AA", "A"),) * (len(x) - len(y))

        for level, p, q in rules:
            match_path(level - 1, q, p)
            p_expanded, q_expanded = p * 3, q * 3
            positions = (0, *([1] * (len(p_expanded) - 2)), len(q_expanded) - 1)
            matches[level, p, q] = positions
            for i, t in enumerate(positions):
                match_path(level, p_expanded[:i], q_expanded[:t])
                match_path(level, p_expanded[i + 1:], q_expanded[t + 1:])

        certificate = Certificate(matches, paths)
        missing = paths.copy()
        del missing[3, "AA", "A"]
        with self.assertRaisesRegex(ValueError, "missing contextual derivation"):
            system.bind(replace(certificate, paths=missing))

        x = system.bind(certificate)["A"]
        square = registers.mul(x, x)
        self.assertTrue(registers.proves(4, x, square))
        self.assertTrue(registers.proves(4, square, x))
        for n in range(2, 6):
            residue = pow(3, factorial(n), 4)
            self.assertEqual(x.value, tuple((q + residue) % 4 for q in range(4)))
        self.assertEqual(square.value, (2, 3, 0, 1))
        self.assertNotEqual(x.value, registers.mul(x, x, x).value)


if __name__ == "__main__":
    unittest.main()

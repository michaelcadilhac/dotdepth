"""A regular equal-output guard can fail under independent return wrapping."""

import unittest

from sigma4_equation_registers import DFA, Registers
from sigma4_rank_limits import RankSystem
from sigma4_synchronous_returns import compile_returns


def spell(t):
    return "ab" if t == "R" else t


def children(t):
    if t == "R":
        return ("a", "bb", "ab", "aab")
    w = "".join("abba" if a == "a" else "baab" for a in t)
    return tuple(w[j:j+len(t)] for j in range(0, len(w), len(t)))


def example(moore):
    k = Registers(DFA(("a", "b"), ((1, 1), (1, 1)), 0, {1}))
    names = {}
    h, seeds = {}, {}

    def visit(t, out):
        key = (t, out) if moore else (t, spell(t))
        if key in names:
            return names[key]
        name = names[key] = chr(65 + len(names))
        seeds[name] = k.mul(*(k.literal(c) for c in key[1]))
        h[name] = "".join(visit(u, spell(t)[j:j+1]) for j, u in enumerate(children(t)))
        return name

    roots = (visit("ab", "a"), visit("R", "a"))
    return RankSystem(k, h, seeds), roots


def letter(root, pos):
    """One letter of a ground term, without expanding its prefixes."""
    cap = pos + 1
    lengths = {}
    todo = [root]
    while todo:
        t = todo[-1]
        if t in lengths:
            todo.pop()
        elif t.op == "literal":
            lengths[t] = 1
        elif t.op == "empty":
            lengths[t] = 0
        elif any(x not in lengths for x in t.args):
            todo.extend(x for x in t.args if x not in lengths)
        elif t.op == "power":
            lengths[t] = cap if lengths[t.args[0]] else 0
        elif t.op == "mul":
            lengths[t] = min(cap, sum(lengths[x] for x in t.args))
        else:
            raise ValueError("expected a ground term")
    assert lengths[root] > pos
    while root.op != "literal":
        if root.op == "power":
            root = root.args[0]
            pos %= lengths[root]
        else:
            a, b = root.args
            if pos < lengths[a]:
                root = a
            else:
                pos -= lengths[a]
                root = b
    return root.args[0]


class OneLimbTest(unittest.TestCase):
    def test_live_shift(self):
        for moore in (False, True):
            with self.subTest(moore=moore):
                s, (a, x) = example(moore)
                words = {i: "".join(letter(t, j) for j in range(self.size(t)))
                         for i, t in s.seeds.items()}
                for _ in range(5):
                    words = {i: "".join(words[j] for j in w) for i, w in s.h.items()}
                    self.assertEqual(words[a], words[x])
                    self.assertTrue(all(words.values()))
                    self.assertEqual(len(words[s.h[a][0]]), 2*len(words[s.h[x][0]]))
                c = compile_returns(s, s.synthesize())
                self.assertEqual(c.ports[a].value, c.ports[x].value)
                self.assertEqual([(start, len(path)) for owner, start, path in c.marks
                                  if owner == (x,)], [])
                for root in (a, s.h[x][0]):
                    self.assertEqual([(start, len(path)) for owner, start, path in c.marks
                                      if owner == (root,)], [(1, 2), (3, 4)])
                L = 4 ** c.grouping
                q = L ** (c.depth - 1) // (4 if moore else 1)
                pos = (L + 1) * q
                self.assertEqual((letter(c.ports[a], pos), letter(c.ports[x], pos)), ("a", "b"))

    @staticmethod
    def size(t):
        return sum(OneLimbTest.size(x) for x in t.args) if t.op == "mul" else int(t.op == "literal")


if __name__ == "__main__":
    unittest.main()

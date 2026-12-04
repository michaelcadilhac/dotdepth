import unittest

from sigma4_hierarchical_rank import check_hierarchy
from test_sigma4_rank_limits import gate


class HierarchyTest(unittest.TestCase):
    def test_full_gate_peel_and_base(self):
        s = gate()
        cert = s.synthesize()
        k = s.run
        a, b, c, d = map(k.literal, "abcd")
        u = k.power(k.mul(a, b))
        v = k.mul(u, a, u)
        # Explicit associativity bridges for U V U = V.
        k.mul(u, k.mul(u, a), u)
        k.mul(u, u, a)
        k.mul(v, u)
        k.mul(k.mul(u, a), k.mul(u, u))
        base = {"U": u, "V": v, "c": c, "d": d}
        self.assertEqual(check_hierarchy(s, cert, "YX", base), (("Y", 8, 17), ("X", 8, 17)))
        with self.assertRaisesRegex(ValueError, "protected branching"):
            check_hierarchy(s, cert, "XY", base)
        with self.assertRaisesRegex(ValueError, "ground base action"):
            check_hierarchy(s, cert, "YX", {**base, "V": u})


if __name__ == "__main__":
    unittest.main()

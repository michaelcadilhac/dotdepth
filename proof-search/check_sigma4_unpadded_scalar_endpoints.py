"""Verify the flagged ternary clock witnesses and tail coordinates in saved M777."""
from functools import reduce
from pathlib import Path
import pickle

from check_sigma4_clocked_endpoints import first_double


def main():
    graph = pickle.loads((Path(__file__).parent /
                          "_archive/research-cache/rated-idle-selector/input.pkl").read_bytes())
    states = graph["elements"]
    index = {x: i for i, x in enumerate(states)}
    images = dict(zip("abcuvpqho", graph["generator_indices"], strict=True))

    def product(s, t):
        return index[tuple(states[t][p] if p >= 0 else -1 for p in states[s])]

    def old(*letters):
        return reduce(product, letters, 0)

    def omega(s):
        value = s
        for _ in range(len(states) + 1):
            following = product(value, s)
            if following == value:
                return value
            value = following
        raise AssertionError("power did not stabilize")

    for n in (1, 2, 6, 24):
        t, flag = "AB" * n, "XY" * n
        i, j = t + "AA" + t, t + "BB" + t
        low = ((j + i) * n, (i + j) * n)
        for label in "abcuv":
            payload = (flag if label != "c" else flag + "X" + flag) + "|" + low[label in "bv"]
            bit = first_double("".join(ch for ch in payload if ch in "AB"))
            actual = ("uv"[bit] if label in "uv" else
                      "c" if "XX" in payload else "ab"[bit])
            assert actual == label
        z, l = "caab" * n, "ab" * n
        work = z + ("c" + l + "aaa" + l) * n + z
        top = "caab" * (n * (n + 3))
        assert len(work) == len(top)
        assert all(x != "c" or y == "c" for x, y in zip(work, top, strict=True))

    a, b, c, u, v, p, q, h, o = images.values()
    l, z, outer = omega(old(a, b)), omega(old(c, a, a, b)), omega(old(u, v))
    d, g = old(c, l, a, a, a, l), old(c, l)
    work_a, work_b = old(z, omega(d), z), old(z, omega(d), g, omega(d), z)
    active = old(outer, u, outer)

    def tail(aux, work):
        return old(aux, o, h, work, o, q, aux, o)

    high_tail = tail(active, work_a)
    high = old(p, high_tail)
    other, idle = old(p, tail(active, work_b)), old(p, tail(outer, z))
    # A nonempty idempotent power of high has head p and tail high_tail high^ω.
    # The latter formula holds by the stabilization of sufficiently large powers.
    powered_tail = old(high_tail, omega(high))
    x = old(powered_tail, high)
    y = old(powered_tail, idle, omega(other))
    assert (d, work_a, work_b) == (20, 20, 21)
    assert (x, y, old(p, x), old(p, y)) == (129, 603, 72, 385)
    assert states[old(p, x)][0] == 0 and states[old(p, y)][1] == 2
    print(f"triple-a work d={d}, w_A={work_a}, w_B={work_b}")
    print(f"κ={x},{y}; projected old pair {old(p, x)},{old(p, y)}")


if __name__ == "__main__":
    main()

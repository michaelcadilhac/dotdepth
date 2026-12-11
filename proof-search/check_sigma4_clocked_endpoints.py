"""Verify clock labels and the two new tail coordinates on the saved M777 table."""
from functools import reduce
from pathlib import Path
import pickle


def first_double(data):
    return int(next((a for a, b in zip(data, data[1:]) if a == b), None) == "A")


def main():
    path = Path(__file__).parent / "_archive/research-cache/rated-idle-selector/input.pkl"
    old = pickle.loads(path.read_bytes())
    states = old["elements"]
    index = {x: i for i, x in enumerate(states)}
    images = dict(zip("abcuvpqho", old["generator_indices"], strict=True))

    def product(s, t):
        return index[tuple(states[t][p] if p >= 0 else -1 for p in states[s])]

    for padding, repeats in ((1, 1), (2, 3), (6, 5), (10, 4)):
        t = "AB" * padding
        i, j = t + "AA" + t, t + "BB" + t
        codes = ((j + i) * repeats, (i + j) * repeats)
        assert tuple(map(first_double, codes)) == (0, 1)
        for letter, bits in zip("abcuv", ((0, 0), (0, 1), (1, 0), (0, 0), (1, 0))):
            payload = "|".join(codes[bit] for bit in bits)
            actual = tuple(map(first_double, payload.split("|")))
            decoded = ("uv"[actual[0]] if letter in "uv" else
                       {(0, 0): "a", (0, 1): "b", (1, 0): "c"}[actual])
            assert decoded == letter

    def full(pair):
        head, tail = pair
        return product(images[head], tail) if head else 0

    def multiply(left, right):
        return (left[0], product(left[1], full(right))) if left[0] else right

    def concat(*pairs):
        return reduce(multiply, pairs, ("", 0))

    def omega(pair):
        current = pair
        for _ in range(len(states) + 1):
            following = multiply(current, pair)
            if following == current:
                return current
            current = following
        raise AssertionError("power did not stabilize")

    a, b, c, u, v, p, q, h, o = [(letter, 0) for letter in images]
    z = omega(concat(c, a, a, b))
    l = omega(concat(a, b))
    r = concat(l, a, l)
    d, g = concat(c, r), concat(c, l)
    w_a = concat(z, omega(d), z)
    w_b = concat(z, omega(d), g, omega(d), z)
    idle = omega(concat(u, v))
    active = concat(idle, u, idle)

    def frame(aux, work):
        return concat(p, aux, o, h, work, o, q, aux, o)

    high, other = frame(active, w_a), frame(active, w_b)
    x = concat(omega(high), high)
    y = concat(omega(high), frame(idle, z), omega(other))
    assert (full(x), full(y)) == (72, 385)
    assert states[full(x)][0] == 0 and states[full(y)][1] == 2
    print(f"first and tail X={x}, Y={y}; old outputs {full(x)}, {full(y)}")
    print(f"work first/tail z={z}, w_A={w_a}, w_B={w_b}")


if __name__ == "__main__":
    main()

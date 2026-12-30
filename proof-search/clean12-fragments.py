"""Finite regression for the upper fragments in clean12-architecture.md.
Run with Python 3 and assertions enabled. Uses the unchanged clean-12 checks.
"""
from itertools import product
from pathlib import Path
from runpy import run_path

checks = run_path(str(Path(__file__).resolve().parents[1] / "archive/clean-12/records/check-examples.py"))
generate = checks["generate"]
preorder = checks["next_relation"]
a, b, c = (1, 2, 0), (2, 1, 0), (1, 1, 1)


def mul(x, y):
    if x == 1:
        return y
    if y == 1:
        return x
    if x == 0 or y == 0 or x[1] != y[0] or x[2] + y[2] > 1:
        return 0
    return x[0], y[1], x[2] + y[2]


def join(x, y):
    return mul(x[0], y[0]), max(x[1], y[1])


def check(bit):
    H = generate([(1, 0), (a, 0), (b, 0), (c, bit)], join)
    assert len(H) == 10 + bit
    assert all(join(x, join(y, z)) == join(join(x, y), z)
               for x, y, z in product(H, repeat=3))
    assert all(join(x, x) == join(join(x, x), x) for x in H)
    accepts = {x for x in H if x[0] in (0, 1) or x[0][2] == 0}
    R1 = preorder(H, join, set(product(H, repeat=2)))
    R2 = preorder(H, join, R1)
    # Scattered-subword pairs arise from keeping or skipping letters.
    # Allow whole words as generators since each is a product of letters.
    pairs = generate([(x, x) for x in H] + [((1, 0), x) for x in H],
                     lambda x, y: (join(x[0], y[0]), join(x[1], y[1])))
    e = (mul(a, b), 0)
    assert ((c, bit), e) not in pairs
    assert (((c, bit), e) in R1) == (bit == 0)
    assert pairs <= R1
    violations = {(x, y) for x, y in R2 if x in accepts and y not in accepts}
    assert ((e, (c, bit)) in violations) == (bit == 0)
    assert (len(pairs), len(R1), len(R2), len(violations)) == (
        (86, 86, 19, 0) if bit else (75, 91, 22, 4))
    print(f"{len(H)} elements, {len(pairs)} scattered-subword pairs, "
          f"|R1|={len(R1)}, |R2|={len(R2)}, {len(violations)} violations")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check(0)
    check(1)

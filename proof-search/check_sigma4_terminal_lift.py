"""Reproduce the reachable decoder evaluation and its lifted explicit terms."""

import pickle
from functools import lru_cache
from pathlib import Path


def main():
    artifact = Path(__file__).parent / "_archive/research-cache/rated-idle-selector/input.pkl"
    with artifact.open("rb") as stream:
        old = pickle.load(stream)
    old_terms = old["terms"]
    old_values = old["elements"]
    old_index = {value: i for i, value in enumerate(old_values)}
    alphabet = old["original_alphabet"]

    @lru_cache(maxsize=50000)
    def old_product(x, y):
        tx, ty = old_values[x], old_values[y]
        return old_index[tuple(ty[p] if p >= 0 else -1 for p in tx)]

    identity = (-1, 0, 0)
    raw = {"#": (1, 0, 0), "0": (0, 0, 0)}
    raw.update({a: (0, 0, i) for a, i in zip(alphabet, old["generator_indices"])})

    def product(x, y):
        dx, x0, x1 = x
        dy, y0, y1 = y
        return (
            dx if dy < 0 else dy,
            old_product(x0, y1 if dx == 1 else y0),
            old_product(x1, y0 if dx == 0 else y1),
        )

    def concatenate(*values):
        result = identity
        for value in values:
            result = product(result, value)
        return result

    def omega(value):
        current = value
        # Aperiodicity is proved by the one-bit product law and the old input.
        for _ in range(len(old_values) + 2):
            successor = product(current, value)
            if successor == current:
                return current
            current = successor
        raise AssertionError("power did not stabilize")

    reachable = [identity]
    ids = {identity: 0}
    for current in reachable:
        for generator in raw.values():
            target = product(current, generator)
            if target not in ids:
                ids[target] = len(reachable)
                reachable.append(target)
    assert all(omega(v) in ids for v in reachable)

    tail = omega(concatenate(*(raw[a] for a in ["0", *alphabet])))
    code = {a: concatenate(raw["#"], raw[a], tail) for a in ["0", *alphabet]}
    neutral = omega(code["0"])
    mu = {a: concatenate(neutral, code[a], neutral) for a in alphabet}
    assert all(mu[a] == (0, i, i) for a, i in zip(alphabet, old["generator_indices"]))

    a, b, c = (mu[g] for g in "abc")
    z = omega(concatenate(c, a, a, b))
    inner_l = omega(concatenate(a, b))
    inner_r = concatenate(inner_l, a, inner_l)
    d, g = concatenate(c, inner_r), concatenate(c, inner_l)
    d_power = omega(d)
    work_a = concatenate(z, d_power, z)
    work_b = concatenate(z, d_power, g, d_power, z)
    gate_l = omega(concatenate(mu["u"], mu["v"]))
    gate_r = concatenate(gate_l, mu["u"], gate_l)

    def marked(gate, work):
        return concatenate(
            mu["p"], gate, mu["o"], mu["h"], work, mu["o"],
            mu["q"], gate, mu["o"],
        )

    source_block = marked(gate_r, work_a)
    upper_block = marked(gate_r, work_b)
    idle = marked(gate_l, z)
    x = concatenate(omega(source_block), source_block)
    y = concatenate(omega(source_block), idle, omega(upper_block))
    assert x == (0, old_terms["X"], old_terms["X"])
    assert y == (0, old_terms["Y"], old_terms["Y"])
    print(f"{len(reachable)} reachable aperiodic scalars on {len(raw)} raw symbols")
    print(f"X = {x} at BFS index {ids[x]}, Y = {y} at BFS index {ids[y]}")


if __name__ == "__main__":
    main()

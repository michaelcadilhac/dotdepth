"""Verify the finite decoder image and the explicit repaired-rule counterexample."""

import argparse
import pickle
from functools import lru_cache
from pathlib import Path


def main():
    options = argparse.ArgumentParser()
    options.add_argument("--full-content", action="store_true")
    args = options.parse_args()
    artifact = Path(__file__).parent / "_archive/research-cache/rated-idle-selector/input.pkl"
    with artifact.open("rb") as stream:
        old = pickle.load(stream)
    old_values = old["elements"]
    old_ids = {v: i for i, v in enumerate(old_values)}
    work = "abcuv"
    gates = "pqho"
    raw_letters = "#0" + work + gates
    observed = raw_letters if args.full_content else gates
    masks = {letter: 1 << i for i, letter in enumerate(observed)}

    @lru_cache(maxsize=60000)
    def old_product(x, y):
        tx, ty = old_values[x], old_values[y]
        return old_ids[tuple(ty[p] if p >= 0 else -1 for p in tx)]

    identity = (-1, 0, 0, 0)
    raw = {"#": (1, 0, 0, masks.get("#", 0)), "0": (0, 0, 0, masks.get("0", 0))}
    for letter, scalar in zip(old["original_alphabet"], old["generator_indices"]):
        raw[letter] = (0, scalar if letter in gates else 0, scalar, masks.get(letter, 0))

    def product(x, y):
        dx, x0, x1, cx = x
        dy, y0, y1, cy = y
        return (
            dx if dy < 0 else dy,
            old_product(x0, y1 if dx == 1 else y0),
            old_product(x1, y0 if dx == 0 else y1),
            cx | cy,
        )

    def concat(*values):
        result = identity
        for value in values:
            result = product(result, value)
        return result

    def omega(value):
        current = value
        for _ in range(len(old_values) + 2):
            successor = product(current, value)
            if successor == current:
                return current
            current = successor
        raise AssertionError("power failed to stabilize")

    states = [identity]
    ids = {identity: 0}
    for x in states:
        for letter in raw_letters:
            y = product(x, raw[letter])
            if y not in ids:
                ids[y] = len(states)
                states.append(y)
    assert all(omega(x) in ids for x in states)

    tail = omega(concat(*(raw[g] for g in "0" + work)))
    code = {g: concat(raw["#"], raw[g], tail) for g in "0" + work}
    neutral = omega(code["0"])
    mu = {g: concat(neutral, code[g], neutral) for g in work}
    mu.update({g: raw[g] for g in gates})
    a, b, c = (mu[g] for g in "abc")
    z = omega(concat(c, a, a, b))
    l = omega(concat(a, b))
    r = concat(l, a, l)
    d, g = concat(c, r), concat(c, l)
    D = omega(d)
    work_a, work_b = concat(z, D, z), concat(z, D, g, D, z)
    gate_l = omega(concat(mu["u"], mu["v"]))
    gate_r = concat(gate_l, mu["u"], gate_l)

    def frame(gate, body):
        return concat(mu["p"], gate, mu["o"], mu["h"], body, mu["o"],
                      mu["q"], gate, mu["o"])

    lower = frame(gate_r, work_a)
    upper = frame(gate_r, work_b)
    idle = frame(gate_l, z)
    x, y = concat(omega(lower), lower), concat(omega(lower), idle, omega(upper))
    mask = (1 << len(observed)) - 1
    assert x == (0, old["terms"]["X"], old["terms"]["X"], mask)
    assert y == (0, old["terms"]["Y"], old["terms"]["Y"], mask)
    print(f"{len(states)} reachable aperiodic scalars; mask alphabet {observed}")
    print(f"X={x} at {ids[x]}, Y={y} at {ids[y]}")


if __name__ == "__main__":
    main()

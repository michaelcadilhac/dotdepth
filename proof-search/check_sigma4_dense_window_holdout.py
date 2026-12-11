"""Independently reconstruct and verify the changed-schedule raw-letter holdout."""

import argparse
import json
from collections import deque
from functools import reduce
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "experiments/sigma4-blind/fixtures/query-04.json"
LETTERS = "#ab"
START = ("idle", 0, False, "before")
NAMES = {"#": "x1", "a": "x2", "b": "x0"}


def emit(mode, count, seen, payload):
    if payload == "before":
        return mode, count, seen
    if payload != "aa":
        count = min(4, count + 1)
        return mode, count, seen or count == 4
    if mode == "found":
        return mode, 0, seen
    if count == 3:
        mode = "armed" if mode == "idle" else "found"
    elif mode != "idle":
        if count == 4 and mode == "armed-after-two":
            mode = "idle"
        else:
            mode = "armed-after-two" if count == 2 else "armed"
    return mode, 0, seen


def step(state, letter):
    mode, count, seen, payload = state
    if letter == "#":
        return (*emit(mode, count, seen, payload), "other")
    if payload in ("before", "aa"):
        return state
    if letter == "a":
        payload = "aa" if payload == "a" else "a"
    else:
        payload = "other"
    return mode, count, seen, payload


def observer():
    states = [START]
    index = {START: 0}
    rows, outputs = [], []
    for state in states:
        mode, _, seen = emit(*state)
        outputs.append((mode == "found", seen))
        row = []
        for letter in LETTERS:
            child = step(state, letter)
            if child not in index:
                index[child] = len(states)
                states.append(child)
            row.append(index[child])
        rows.append(row)
    classes = [int(found) * 2 + int(seen) for found, seen in outputs]
    while True:
        seen_keys = {}
        updated = []
        for i, row in enumerate(rows):
            key = (classes[i], *(classes[j] for j in row))
            updated.append(seen_keys.setdefault(key, len(seen_keys)))
        if updated == classes:
            break
        classes = updated
    reps = [classes.index(i) for i in range(max(classes) + 1)]
    actions = {letter: tuple(classes[rows[i][k]] for i in reps)
               for k, letter in enumerate(LETTERS)}
    return actions, [outputs[i] for i in reps], classes[0]


def product(*values):
    return reduce(lambda x, y: tuple(y[j] for j in x), values)


def power(x, n):
    out = tuple(range(len(x)))
    while n:
        if n & 1:
            out = product(out, x)
        x = product(x, x)
        n //= 2
    return out


def omega(x):
    # Every raw word acts aperiodically. Fail on finding a nontrivial cycle.
    result = power(x, len(x))
    assert product(result, x) == result
    return result


def endpoints(raw, pow_op=omega):
    mark, a, b = (raw[c] for c in LETTERS)
    t = pow_op(product(a, b))
    zero, one = product(mark, t), product(mark, t, a, t)
    short = product(zero, one)
    two = product(zero, short)
    marker = product(zero, two)
    dense = pow_op(short)
    tail = product(pow_op(zero), one)
    q = pow_op(product(dense, two, short, tail))
    v = pow_op(product(dense, two, zero, zero, tail))
    x = product(marker, q)
    y = product(marker, q, v, q)
    u = pow_op(y)
    return q, v, u, product(u, x, u)


def main():
    argp = argparse.ArgumentParser(description=__doc__)
    argp.add_argument("--write-fixture", action="store_true")
    args = argp.parse_args()
    raw, outputs, start = observer()
    q, v, u, target = endpoints(raw)
    assert outputs[q[start]][1] and outputs[v[start]][1]
    assert outputs[u[start]] == (False, True)
    assert outputs[target[start]] == (True, True)
    for n in (24, 120):
        assert endpoints(raw, lambda x: power(x, n)) == (q, v, u, target)
    expected = {"format": "transformation-generators", "composition": "left_to_right",
                "state_count": len(u), "undefined": -1,
                "generators": [{"letter": NAMES[c], "action": list(raw[c])}
                               for c in sorted(LETTERS, key=NAMES.get)],
                "query": {"source": list(u), "target": list(target)}}
    if args.write_fixture:
        FIXTURE.write_text(json.dumps(expected, indent=2) + "\n")
    assert json.loads(FIXTURE.read_text()) == expected
    print(f"Verified {len(u)} states and {sum(a != b for a, b in zip(u, target))} differing coordinates.")


if __name__ == "__main__":
    main()

"""Check x²=x³ on full reachable presentations and their maximal quotients."""

from collections import Counter, deque
import json
from pathlib import Path
import pickle

import check_sigma4_proper_alphabet as proper

ROOT = Path(__file__).resolve().parent


def multiply(x, y):
    return tuple(y[p] if p >= 0 else -1 for p in x)


def bfs(identity, generators, product):
    elements, ids, reps = [identity], {identity: 0}, [()]
    for i, x in enumerate(elements):
        for a, generator in generators.items():
            y = product(x, generator)
            if y not in ids:
                ids[y] = len(elements)
                elements.append(y)
                reps.append(reps[i] + (a,))
    return elements, ids, reps


def screen(label, identity, generators, product, endpoints, size):
    elements, ids, reps = bfs(identity, generators, product)
    assert len(elements) == size
    parent = list(range(size))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    todo = deque()
    powers = Counter()
    failures = []
    for i, x in enumerate(elements):
        square = product(x, x)
        cube = product(square, x)
        if square != cube:
            failures.append(i)
            todo.append((ids[square], ids[cube]))
        power = x
        for n in range(1, size + 1):
            nxt = product(power, x)
            if nxt == power:
                powers[n] += 1
                break
            power = nxt
        else:
            raise AssertionError("non-aperiodic element")
    while todo:
        i, j = todo.popleft()
        a, b = root(i), root(j)
        if a == b:
            continue
        parent[max(a, b)] = min(a, b)
        x, y = elements[a], elements[b]
        for g in generators.values():
            todo.append((ids[product(g, x)], ids[product(g, y)]))
            todo.append((ids[product(x, g)], ids[product(y, g)]))

    for i, x in enumerate(elements):
        y = elements[root(i)]
        x2 = product(x, x)
        assert root(ids[x2]) == root(ids[product(x2, x)])
        for g in generators.values():
            assert root(ids[product(x, g)]) == root(ids[product(y, g)])
            assert root(ids[product(g, x)]) == root(ids[product(g, y)])
    print(label, "powers", dict(sorted(powers.items())), "failures", len(failures),
          "first", "".join(reps[failures[0]]) if failures else None,
          "quotient", len({root(i) for i in range(size)}),
          "pair", endpoints, "classes", tuple(map(root, endpoints)))


def screen_m33():
    data = json.loads((ROOT / "counterexamples/m33.json").read_text())
    actions = {g["letter"]: tuple(g["action"]) for g in data["generators"]}
    screen("M33", tuple(range(data["state_count"])), actions, multiply,
           data["directed_pairs"][0]["indices"], 33)


def screen_m1157():
    states, ids = proper.reachable(proper.START, proper.transition)
    _, start, successor = proper.minimize(states, ids)
    states, ids = proper.reachable(start, successor)
    generators = {a: tuple(ids[successor(s, a)] for s in states)
                  for a in proper.ALPHABET}
    screen("M1157", tuple(range(len(states))), generators, multiply, (326, 46), 1157)


def screen_m8953():
    with (ROOT / "research-cache/rated-idle-selector/input.pkl").open("rb") as stream:
        old = pickle.load(stream)
    values = old["elements"]
    ids = {value: i for i, value in enumerate(values)}
    old_gens = dict(zip(old["original_alphabet"], old["generator_indices"]))
    old_gens = {a: (0, 0, i) for a, i in old_gens.items()}

    def product(x, y):
        dx, x0, x1 = x
        dy, y0, y1 = y
        z0 = ids[multiply(values[x0], values[y1 if dx == 1 else y0])]
        z1 = ids[multiply(values[x1], values[y0 if dx == 0 else y1])]
        return dx if dy < 0 else dy, z0, z1

    generators = {"#": (1, 0, 0), "0": (0, 0, 0), **old_gens}
    screen("M8953", (-1, 0, 0), generators, product, (403, 3054), 8953)


if __name__ == "__main__":
    screen_m33()
    screen_m1157()
    screen_m8953()

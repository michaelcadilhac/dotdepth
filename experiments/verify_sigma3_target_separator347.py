"""Verify graph completeness for M347 by four six-state Σ₃ separators."""
import argparse
import gzip
import json
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_sigma3_target_separator157 import certify_base, compose


GENERATORS = (
    (-1, 0, -1, 3, 4, 5, 7, 8, -1, 11, -1, -1),
    (1, -1, 2, -1, -1, 4, 6, 7, 8, 9, 10, 11),
    (3, 4, 5, -1, -1, -1, 6, 7, 8, 9, 10, 11),
    (-1, -1, -1, 0, 1, 2, 6, 7, 8, 9, 10, 11),
    (6, 7, 8, 9, 10, 11, -1, -1, -1, -1, -1, -1),
    (-1, -1, -1, -1, -1, -1, 0, 1, 2, 3, 4, 5),
)


def matrices():
    elements = [tuple(range(12))]
    index = {elements[0]: 0}
    for x in elements:
        for g in GENERATORS:
            y = compose(x, g)
            if y not in index:
                index[y] = len(elements)
                elements.append(y)
    return (elements, [[index[compose(x, y)] for y in elements] for x in elements],
            [index[g] for g in GENERATORS])


def step(state, letter):
    if state >= 4:
        return state
    upper, row = divmod(state, 2)
    if upper and letter == 0:
        return 5
    if not upper and row and letter == 1:
        return 4
    if letter == 4:
        return 2 + row
    if letter == 5:
        return row
    if not upper and letter in (2, 3):
        return int(letter == 2)
    return state


def verify(proof):
    elements, table, gens = matrices()
    ex = Expansion(table)
    rows, base = certify_base(table, gens, ex, proof)
    first_generators = []
    for s in range(len(table)):
        f = 1 << s
        if table[s][s] == s:
            f |= ex.product(ex.product(f, rows[s]), f)
        first_generators.append((s, f))
    first, _, _ = ex.generate(first_generators)
    graph = ex.graph(first)
    by_root = [0] * len(table)
    for s, t in graph:
        by_root[s] |= 1 << t
    defects = set()
    for e, h in enumerate(by_root):
        if table[e][e] == e:
            bad = ex.product(ex.product(h, rows[e]), h) & ~h
            defects.update((e, t) for t in ex.members(bad))
    profiles = []
    checked = []
    for layer in range(4):
        reached = [(0, layer)]
        seen = set(reached)
        for s, q in reached:
            for a, g in enumerate(gens):
                nxt = table[s][g], step(q, a)
                if nxt not in seen:
                    seen.add(nxt)
                    reached.append(nxt)
        profiles.append(len(seen))
        for e, t in sorted(defects):
            if elements[e][3*layer + 2] != 3*layer + 2:
                continue
            source = sorted(q for x, q in reached if x == e)
            target = sorted(q for x, q in reached if x == t)
            assert source and 5 not in source and target == [5]
            checked.append({'e': e, 't': t, 'layer': layer,
                            'source_states': source, 'target_states': target})
    assert {(c['e'], c['t']) for c in checked} == defects
    assert (len(elements), len(first), len(graph), len(defects)) == (347, 1355, 1131, 8)
    return {'verified': True, 'method': 'base finite cover and primitive defect separators',
            'base': base, 'monoid': len(elements), 'first_size': len(first),
            'graph': len(graph), 'primitive_defects': checked,
            'reachable_profile_states': profiles}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positive', type=Path)
    args = parser.parse_args()
    with gzip.open(args.positive, 'rt') as source:
        print(json.dumps(verify(json.load(source)), indent=2))

"""Verify a stable relational refinement on M347 × an eight-element BΣ₂ profile."""
import argparse
from array import array
import gzip
import json
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_sigma3_target_separator157 import certify_base
from verify_sigma3_target_separator347 import matrices


EVENTS = {(1, 0): 1}


def profile_step(profile, a):
    result = []
    for half, bits in profile:
        final = 1 if a == 4 else 0 if a == 5 else half
        result.append((final, bits | EVENTS.get((half, a), 0)))
    return tuple(result)


def profile_product(left, right):
    return tuple((right[h][0], bits | right[h][1]) for h, bits in left)


def refine(table, gens):
    identity = ((0, 0), (1, 0))
    profiles = [identity]
    index = {identity: 0}
    transitions = []
    for p in profiles:
        row = []
        for a in range(len(gens)):
            q = profile_step(p, a)
            if q not in index:
                index[q] = len(profiles)
                profiles.append(q)
            row.append(index[q])
        transitions.append(row)
    product = [[index[profile_product(p, q)] for q in profiles] for p in profiles]

    states = [(0, 0)]
    packed = {states[0]: 0}
    images = [0] * len(profiles)
    for s, p in states:
        images[p] |= 1 << s
        for a, g in enumerate(gens):
            nxt = table[s][g], transitions[p][a]
            if nxt not in packed:
                packed[nxt] = len(states)
                states.append(nxt)
    ntab = [array('H', (packed[table[x][y], product[p][q]] for y, q in states))
            for x, p in states]

    upper = []
    for p in profiles:
        allowed = 0
        for q, images_q in zip(profiles, images):
            if all(h == k and c & ~b == 0 for (h, b), (k, c) in zip(p, q)):
                allowed |= images_q
        upper.append(allowed)
    return states, ntab, upper


def verify(certificate):
    _, table, gens = matrices()
    ex = Expansion(table)
    rows, base = certify_base(table, gens, ex, certificate)
    first_generators = []
    for e, row in enumerate(rows):
        f = 1 << e
        if table[e][e] == e:
            f |= ex.product(ex.product(f, row), f)
        first_generators.append((e, f))
    first, _, _ = ex.generate(first_generators)
    graph = ex.graph(first)

    states, ntab, upper = refine(table, gens)
    middle = {i: rows[e] & upper[p] for i, (e, p) in enumerate(states)
              if ntab[i][i] == i}
    ratings = [1 << e for e, _ in states]
    while True:
        old = ratings.copy()
        for i, m in middle.items():
            f = ratings[i]
            ratings[i] |= ex.product(ex.product(f, m), f)
        for i, row in enumerate(ntab):
            f = ratings[i]
            for j, ij in enumerate(row):
                ratings[ij] |= ex.product(f, ratings[j])
        if old == ratings:
            break

    for i, (e, _) in enumerate(states):
        assert ratings[i] & (1 << e)
        if i in middle:
            assert ex.product(ex.product(ratings[i], middle[i]), ratings[i]) & ~ratings[i] == 0
        for j, ij in enumerate(ntab[i]):
            assert ex.product(ratings[i], ratings[j]) & ~ratings[ij] == 0
    projected = {(x, t) for (x, p), f in zip(states, ratings) for t in ex.members(f)}
    assert projected == graph
    assert (len(upper), len(states), len(graph)) == (8, 634, 1131)
    return {'verified': True, 'method': 'stable relational map on input times BΣ₂ profile',
            'base': base, 'profile_elements': len(upper), 'states': len(states),
            'checked_products': len(states)**2, 'checked_idempotents': len(middle),
            'rating_memberships': sum(f.bit_count() for f in ratings),
            'projected_graph': len(graph)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base', type=Path)
    args = parser.parse_args()
    with gzip.open(args.base, 'rt') as source:
        print(json.dumps(verify(json.load(source)), indent=2))

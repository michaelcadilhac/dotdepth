#!/usr/bin/env python3
"""Check an obstruction to repairing ratings on one fixed expansion.

This does NOT refute the modified algorithm. It proves that a specified
expansion admits no stable relational rating extending its current ratings
whose projected graph consists only of genuine Sigma_3 pairs.
"""
import argparse
from functools import lru_cache
import json

from verify_sigma2_pair_certificate import verify as verify_sigma2
from verify_sigma3_upper_bound import verify as verify_sigma3_upper


def verify(certificate):
    generators = [tuple(g) for g in certificate['monoid_generators']]
    degree = len(generators[0])

    def compose(s, t):
        return tuple(-1 if q == -1 else t[q] for q in s)

    elements = [tuple(range(degree))]
    index = {elements[0]: 0}
    for s in elements:
        for g in generators:
            t = compose(s, g)
            if t not in index:
                index[t] = len(elements)
                elements.append(t)
    table = [[index[compose(s, t)] for t in elements] for s in elements]
    gi = [index[g] for g in generators]
    for s in range(len(elements)):
        power = s
        seen = set()
        while table[power][s] != power:
            assert power not in seen, 'Input is not aperiodic'
            seen.add(power)
            power = table[power][s]

    expansion = [(s, sum(1 << t for t in f)) for s, f in certificate['expansion']]
    assert all(f >> s & 1 for s, f in expansion)
    assert expansion[0] == (0, 1)
    expansion_index = {x: i for i, x in enumerate(expansion)}
    assert len(expansion_index) == len(expansion)

    @lru_cache(None)
    def members(f):
        return tuple(s for s in range(len(elements)) if f >> s & 1)

    @lru_cache(maxsize=100000)
    def product(f, g):
        out = 0
        for s in members(f):
            for t in members(g):
                out |= 1 << table[s][t]
        return out

    etable = [[expansion_index[table[s][t], product(f, g)] for t, g in expansion]
              for s, f in expansion]
    base_pairs, base_report = verify_sigma2(etable, certificate['base_pair_derivations'])

    upper = {'S': {}, 'U': {}}
    for s, b, ratings in certificate['sigma3_upper']['S']:
        upper['S'][s, b] = {sum(1 << t for t in f) for f in ratings}
    for s, b, ratings in certificate['sigma3_upper']['U']:
        upper['U'][s, b] = {
            frozenset((t, sum(1 << v for v in f)) for t, f in inner)
            for inner in ratings}
    upper['pairs'] = {(s, t) for (s, b), row in upper['S'].items()
                      for f in row for t in members(f)}
    upper_report = verify_sigma3_upper(table, gi, upper)

    proved = set()
    for conclusion, reason in certificate['forced_stability_derivation']['steps']:
        x, t = conclusion
        rule = reason[0]
        if rule == 'initial':
            assert expansion[x][1] >> t & 1
        elif rule == 'mul':
            (y, a), (z, b) = reason[1:]
            assert (y, a) in proved and (z, b) in proved
            assert etable[y][z] == x and table[a][b] == t
        elif rule == 'sandwich':
            (y, a), middle, (z, b) = reason[1:]
            assert y == z == x and etable[x][x] == x
            assert (x, a) in proved and (x, b) in proved
            assert (middle, x) in base_pairs
            assert table[table[a][expansion[middle][0]]][b] == t
        else:
            raise ValueError('Unknown forced stability step')
        proved.add((x, t))
    x, t = certificate['forced_stability_derivation']['conclusion']
    assert (x, t) in proved
    projected = expansion[x][0], t
    assert projected not in upper['pairs']
    return {'verified': True,
            'scope': 'no stable relational rating on this fixed expansion can extend its ratings and remain Sigma_3-correct',
            'not_a_counterexample_to_the_algorithm': True,
            'monoid_size': len(elements), 'expansion_size': len(expansion),
            'forced_pair': list(projected), 'forced_steps': len(proved),
            'base_derivation': base_report, 'sigma3_upper': upper_report}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate')
    args = parser.parse_args()
    with open(args.certificate) as stream:
        certificate = json.load(stream)
    print(json.dumps(verify(certificate), indent=2))

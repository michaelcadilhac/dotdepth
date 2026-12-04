"""Reconstruct the gated M378 and check its direct joint-base forest bound."""
import argparse
import gzip
import json
from pathlib import Path

from full_expansion_sigma1 import Expansion
from sigma3_joint_base_filter import joint_defects
from verify_sigma3_target_separator157 import GENERATORS, certify_base, compose


def verify(proof):
    generators = [g + tuple(t+10 if t >= 0 else -1 for t in g) + (20, 21, 22)
                  for g in GENERATORS]
    for edges in ({20: 9, 21: 18}, {8: 21, 19: 20}):
        generators.append(tuple(edges.get(q, -1) for q in range(23)))
    elements = [tuple(range(23))]
    index = {elements[0]: 0}
    for x in elements:
        for g in generators:
            y = compose(x, g)
            if y not in index:
                index[y] = len(elements)
                elements.append(y)
    table = [[index[compose(x, y)] for y in elements] for x in elements]
    ex = Expansion(table)
    rows, base = certify_base(table, [index[g] for g in generators], ex, proof)
    seeds = []
    for s, m in enumerate(rows):
        f = 1 << s
        if table[s][s] == s:
            f |= ex.product(ex.product(f, m), f)
        seeds.append((s, f))
    first, _, _ = ex.generate(seeds)
    graph = ex.graph(first)
    points = [proof['proofs'][i][:3] for i in proof['maximal_roots']]
    defects, tests = joint_defects(table, graph, points)
    assert not defects
    assert (len(elements), len(first), len(graph), tests) == (378, 2905, 1639, 1767)
    return {'verified': True, 'method': 'finite joint-base forest criterion',
            'base': base, 'monoid': len(elements), 'first_size': len(first),
            'graph': len(graph), 'joint_checks': tests, 'escapes': len(defects)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positive', type=Path)
    args = parser.parse_args()
    with gzip.open(args.positive, 'rt') as source:
        print(json.dumps(verify(json.load(source)), indent=2))

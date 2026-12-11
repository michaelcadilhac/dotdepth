"""Verify that the full elementary power-before-pair graph misses M411's ordinary repair."""
import json
import subprocess
from collections import deque
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_projected_sigma2_positive import read_tables, verify as verify_positive


def main():
    folder = Path('proof-search/_archive/research-cache/211-capped-counter/cap4-411')
    engine_path = Path('proof-search/_archive/research-cache/bin/verify-projected-upper')
    table_path, pi_path = folder / 'base.in', folder / 'base.projection.txt'
    base, letters, pi, root = read_tables(table_path, pi_path)
    n = len(base)
    assert pi == list(range(n)) and base == root and n == 411
    oracle = json.loads((folder / 'base.jsonl').read_text().splitlines()[-1])
    proof = json.loads((folder / 'base-positive.json').read_text())
    positive = verify_positive(base, letters, pi, root, proof, oracle)
    upper_path = folder / 'base-upper.txt'
    upper = json.loads(subprocess.check_output([engine_path, table_path, pi_path, upper_path]))
    assert upper['verified_upper']
    all_pairs = set()
    with upper_path.open() as stream:
        for _ in range(int(next(stream))):
            s, _, length, *members = map(int, next(stream).split())
            assert length == len(members)
            all_pairs.update((s, v) for v in members)
        assert not stream.read().strip()
    assert set(map(tuple, oracle['projected_sigma2_pairs'])) == all_pairs
    powers = []
    for s in range(n):
        x = s
        for _ in range(n):
            y = base[x][s]
            if y == x:
                break
            x = y
        else:
            raise AssertionError(('periodic input', s))
        powers.append(x)
    seeds = {(s, s) for s in range(n)}
    for t, s in all_pairs:
        e = powers[s]
        seeds.add((e, base[base[e][t]][e]))
    graph, queue = {(0, 0)}, deque([(0, 0)])
    while queue:
        x, y = queue.popleft()
        for s, t in seeds:
            pair = base[x][s], base[y][t]
            if pair not in graph:
                graph.add(pair)
                queue.append(pair)
    assert len(graph) == 1411 and (333, 365) not in graph

    ex = Expansion(base)
    internal_rows = [0] * n
    for t, s in all_pairs:
        internal_rows[s] |= 1 << t
    first_generators = []
    for s in range(n):
        f = 1 << s
        if base[s][s] == s:
            f |= ex.product(ex.product(f, internal_rows[s]), f)
        first_generators.append((s, f))
    elements, _, _ = ex.generate(first_generators)
    assert len(elements) == 1539 and ex.graph(elements) == graph
    indices = {value: i for i, value in enumerate(elements)}
    multiplication = [[indices[ex.multiply(x, y)] for y in elements] for x in elements]
    certificate = json.loads((folder / 'ordinary-positive-333-365.json').read_text())
    premise = verify_positive(multiplication, certificate['generators'],
                              [s for s, f in elements], root, certificate)
    node, = certificate['maximal_roots']
    middle, _, ends = certificate['proofs'][node][:3]
    carrier = (333, sum(1 << x for x in (23, 239, 291, 333)))
    assert ex.multiply(carrier, carrier) == carrier
    assert indices[carrier] in ends and middle == 147 and base[base[333][middle]][239] == 365
    print(json.dumps({'verified': True, 'input': n, 'aperiodic': True,
                      'base_positive': positive, 'base_upper': upper,
                      'all_lower_pairs': len(all_pairs), 'seeds_including_all_diagonals': len(seeds),
                      'elementary_graph': len(graph), 'missing': [333, 365],
                      'ordinary_positive_middle': middle, 'ordinary_positive_premise': premise},
                     indent=2))


if __name__ == '__main__':
    main()

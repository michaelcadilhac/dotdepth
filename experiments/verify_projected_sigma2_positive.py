#!/usr/bin/env python3
"""Check projected Pol(AT) derivations without running a saturation.

All multiplication and content sets are recomputed from the supplied tables.
The checker imports no search-engine code. Together with the separate upper
checker, this certifies equality with the projected Sigma_2 relation.
"""
import argparse
from array import array
from collections import Counter, defaultdict, deque
from functools import lru_cache
import json
from pathlib import Path


def read_tables(table_path, projection_path):
    def integers(path):
        with path.open() as source:
            for line in source:
                yield from map(int, line.split())
    stream = integers(table_path)
    n, k = next(stream), next(stream)
    assert n > 0 and 0 <= k <= 12
    generators = [next(stream) for _ in range(k)]
    table = [array('I', (next(stream) for _ in range(n))) for _ in range(n)]
    assert next(stream, None) is None
    assert all(0 <= g < n for g in generators)
    assert all(v < n for row in table for v in row)
    stream = integers(projection_path)
    m = next(stream)
    assert m > 0
    projection = [next(stream) for _ in range(n)]
    root = [array('I', (next(stream) for _ in range(m))) for _ in range(m)]
    assert next(stream, None) is None
    assert all(0 <= s < m for s in projection)
    assert all(v < m for row in root for v in row)
    assert projection[0] == 0
    assert all(projection[table[x][y]] == root[projection[x]][projection[y]]
               for x in range(n) for y in range(n))
    return table, generators, projection, root


def verify(table, generators, projection, root, certificate, expected=None):
    n, m = len(table), len(root)
    assert certificate['rating_size'] == n and certificate['root_size'] == m
    assert certificate['generators'] == generators
    states = {(0, 0)}
    pending = deque(states)
    content = defaultdict(int)
    while pending:
        s, b = pending.popleft()
        content[b] |= 1 << s
        for a, g in enumerate(generators):
            nxt = table[s][g], b | (1 << a)
            if nxt not in states:
                states.add(nxt)
                pending.append(nxt)
    root_states = {(projection[s], b) for s, b in states}

    @lru_cache(maxsize=100000)
    def members(f):
        values = []
        while f:
            bit = f & -f
            values.append(bit.bit_length() - 1)
            f -= bit
        return values

    @lru_cache(maxsize=100000)
    def product(f, g):
        out = 0
        for s in members(f):
            for t in members(g):
                out |= 1 << table[s][t]
        return out

    checked = []
    counts = Counter()
    for i, (s, b, values, rule, left, right) in enumerate(certificate['proofs']):
        assert (s, b) in root_states, ('unreachable root/content', i)
        assert all(0 <= t < n for t in values)
        f = sum(1 << t for t in set(values))
        assert f and f & ~content[b] == 0
        if rule == 0:
            assert left == right == -1 and len(values) == 1
            t = values[0]
            assert projection[t] == s and (t, b) in states
        elif rule == 1:
            assert 0 <= left < i and 0 <= right < i
            u, c, g = checked[left]
            v, d, h = checked[right]
            assert s == root[u][v] and b == c | d
            assert f == product(g, h), ('product', i)
        elif rule == 2:
            assert 0 <= left < i and right == -1
            u, c, g = checked[left]
            assert u == s and c == b and root[s][s] == s
            power, seen = g, set()
            while product(power, power) != power:
                assert power not in seen, 'No idempotent power'
                seen.add(power)
                power = product(power, g)
            assert f == product(product(power, content[b]), power), ('omega', i)
        else:
            raise ValueError('Unknown positive projected Sigma_2 rule')
        checked.append((s, b, f))
        counts[rule] += 1
    roots = {checked[i] for i in certificate['maximal_roots']}
    pairs = {(s, t) for s, b, f in roots for t in members(f)}
    if expected is not None:
        assert pairs == set(map(tuple, expected['projected_sigma2_pairs']))
        assert roots == {(s, b, sum(1 << t for t in set(values)))
                         for s, b, values in expected['maximal_pointed_ratings']}
    return {'verified': True, 'root_size': m, 'rating_size': n,
            'proof_nodes': len(checked), 'rules': dict(sorted(counts.items())),
            'maximal_ratings': len(roots), 'projected_pairs': len(pairs),
            'content_states': len(states), 'matches_expected': expected is not None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table', type=Path)
    parser.add_argument('projection', type=Path)
    parser.add_argument('certificate', type=Path)
    parser.add_argument('--expected', type=Path)
    args = parser.parse_args()
    expected = None
    if args.expected:
        expected = json.loads(args.expected.read_text().splitlines()[-1])
    tables = read_tables(args.table, args.projection)
    print(json.dumps(verify(*tables, json.loads(args.certificate.read_text()), expected)))


if __name__ == '__main__':
    main()

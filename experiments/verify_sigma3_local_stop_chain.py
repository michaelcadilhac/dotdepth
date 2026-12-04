#!/usr/bin/env python3
"""Assemble a stopping certificate from positive lower and local upper data.

If the exact next expansion E2 and a computed lower monoid L have the
same downward closure, and down(L) is closed under its own update, then
the following exact update has the same downward closure as E2.
"""
import argparse
from collections import deque
from functools import lru_cache
import json
from pathlib import Path
import pickle

from verify_projected_sigma2_positive import read_tables, verify as positive
from verify_sigma3_local_factor_stop import verify as local_upper


def verify(partial_path, ordinary_path, strong_path, base_report):
    d = pickle.load(partial_path.open('rb'))
    table = d['input']['table']
    n = len(table)
    source = d['source_oracle']['elements']
    target = d['elements']
    prefix = partial_path.with_name(partial_path.name.replace(
        '-partial-next.pkl', '-expansion.input.round-1'))
    tables = read_tables(Path(str(prefix)+'.txt'),
                         Path(str(prefix)+'.projection.txt'))
    expected = json.loads(Path(str(prefix)+'.projected.jsonl').read_text().splitlines()[-1])
    certificate = json.loads(Path(str(prefix)+'.positive.json').read_text())
    positive_report = positive(*tables, certificate, expected)
    rows = [0] * len(source)
    for r, x in expected['projected_sigma2_pairs']:
        rows[x] |= 1 << r
    assert rows == d['source_oracle']['rows']

    @lru_cache(None)
    def members(f):
        return tuple(t for t in range(n) if f >> t & 1)

    @lru_cache(maxsize=100000)
    def product(f, g):
        h = 0
        for s in members(f):
            for t in members(g):
                h |= 1 << table[s][t]
        return h

    def multiply(x, y):
        return table[x[0]][y[0]], product(x[1], y[1])

    # Bind the positive certificate's evaluation monoid and projection to
    # the actual source coordinates, not only to their cardinality.
    source_table, source_gens, projection, root_table = tables
    assert [list(row) for row in root_table] == table
    assert projection == [s for s, f in source]
    index_source = {x: i for i, x in enumerate(source)}
    for i, x in enumerate(source):
        for a in source_gens:
            assert source_table[i][a] == index_source[multiply(x, source[a])]
    # A full table is uniquely determined by the reachable Cayley graph.
    words = {0: ()}
    pending = deque([0])
    while pending:
        x = pending.popleft()
        for a in source_gens:
            y = source_table[x][a]
            if y not in words:
                words[y] = words[x] + (a,)
                pending.append(y)
    assert len(words) == len(source)
    for i in range(len(source)):
        for j, word in words.items():
            y = i
            for a in word:
                y = source_table[y][a]
            assert source_table[i][j] == y

    updates = {(s, f | product(product(f, rows[i]), f))
               if table[s][s] == s and product(f, f) == f else (s, f)
               for i, (s, f) in enumerate(source)}
    index = {x: i for i, x in enumerate(target)}
    assert updates <= set(target)
    generators = d['generators']
    assert set(generators) <= updates
    reached, pending = {0}, deque([0])
    while pending:
        x = pending.popleft()
        for g in generators:
            y = index[multiply(target[x], g)]
            if y not in reached:
                reached.add(y)
                pending.append(y)
    assert len(reached) == len(target)
    graph = {(s, t) for s, f in target for t in members(f)}
    assert graph == d['pairs']

    ordinary = pickle.load(ordinary_path.open('rb'))
    strong = pickle.load(strong_path.open('rb'))
    assert ordinary['input']['source_oracle']['elements'] == source
    assert ordinary['input']['elements'] == target
    assert strong['input']['source_oracle']['elements'] == target
    assert strong['strong']
    ordinary_report = local_upper(ordinary, True, True)
    strong_report = local_upper(strong, False)
    base = json.loads(base_report.read_text())
    assert base['upper']['verified_upper'] and base['positive']['verified']
    assert base['relation_matches_input']
    return {'verified': True, 'input_size': n,
            'first_expansion_size': len(source),
            'second_expansion_downward_cover_size': len(target),
            'returned_pair_count': len(graph),
            'algorithm_halts_no_later_than_third_update': True,
            'positive_lower': positive_report,
            'ordinary_upper': ordinary_report,
            'strong_upper': strong_report,
            'base_verification': str(base_report),
            'argument': 'Positive lower updates generate L. Ordinary upper gives down(E2)=down(L). Strong upper makes down(L) closed under its own full-idempotent update. Inclusion E2 into down(L) then gives down(E3)=down(E2).'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('partial', type=Path)
    parser.add_argument('ordinary', type=Path)
    parser.add_argument('strong', type=Path)
    parser.add_argument('base_report', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = verify(args.partial, args.ordinary, args.strong, args.base_report)
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))

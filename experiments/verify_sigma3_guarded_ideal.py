"""Check the finite hypotheses for the guarded-ideal Sigma3 upper bound."""
import argparse
from collections import defaultdict, deque
import hashlib
import json
from pathlib import Path
import pickle


def read_pickle(path):
    with path.open('rb') as stream:
        return pickle.load(stream)


def bind_tables(data, table_path, projection_path):
    table = data['table']
    n = len(table)
    elements = data['elements']
    generators = data['generator_indices']
    assert len(set(elements)) == n
    assert elements[0] == tuple(range(len(elements[0])))
    assert [elements[g] for g in generators] == list(data['generators'])
    for s, row in enumerate(table):
        for t, u in enumerate(row):
            right = elements[t]
            assert elements[u] == tuple(right[i] if i >= 0 else -1 for i in elements[s])
    with table_path.open() as stream:
        assert list(map(int, next(stream).split())) == [n, len(generators)]
        assert list(map(int, next(stream).split())) == generators
        assert all(list(map(int, next(stream).split())) == row for row in table)
        assert not stream.read().strip()
    with projection_path.open() as stream:
        assert int(next(stream)) == n
        assert list(map(int, next(stream).split())) == list(range(n))
        assert all(list(map(int, next(stream).split())) == row for row in table)
        assert not stream.read().strip()


def first_graph(table, oracle):
    n = len(table)
    partners = defaultdict(set)
    for r, e in oracle['projected_sigma2_pairs']:
        partners[e].add(r)
    seeds = {(s, s) for s in range(n)}
    for e, row in enumerate(table):
        if row[e] == e:
            seeds.update((e, table[row[r]][e]) for r in partners[e])
    graph = {(0, 0)}
    queue = deque(graph)
    while queue:
        s, t = queue.popleft()
        left, right = table[s], table[t]
        for u, v in seeds:
            pair = left[u], right[v]
            if pair not in graph:
                graph.add(pair)
                queue.append(pair)
    return graph, partners


def verify(first_path, oracle_path, old_input_path, old_upper_path, table_path, projection_path):
    first = read_pickle(first_path)
    data = first['input']
    table = data['table']
    n = len(table)
    bind_tables(data, table_path, projection_path)
    embed = data['old_embedding']
    old = set(embed)
    base = read_pickle(old_input_path)['input']
    old_upper = read_pickle(old_upper_path)['pairs']
    assert len(old) == len(embed) == len(base['table'])
    assert embed[0] == 0
    letters = data['generator_indices']
    old_letters = [embed[s] for s in base['generator_indices']]
    assert letters[:len(old_letters)] == old_letters
    assert all(g not in old for g in letters[len(old_letters):])
    assert all(table[embed[s]][embed[t]] == embed[v]
               for s, row in enumerate(base['table']) for t, v in enumerate(row))
    assert all((u in old) == (s in old and t in old)
               for s, row in enumerate(table) for t, u in enumerate(row))
    for s in range(n):
        power = s
        for _ in range(n):
            following = table[power][s]
            if following == power:
                break
            power = following
        else:
            raise AssertionError(('periodic input', s))

    with oracle_path.open() as stream:
        summary = json.loads(next(stream))
        assert summary.get('complete') is not False
        assert summary['root_size'] == summary['rating_size'] == n
        oracle = json.loads(next(stream))
    assert summary['projected_pairs'] == len(oracle['projected_sigma2_pairs'])
    graph, partners = first_graph(table, oracle)
    assert graph == first['pairs']
    assert {(embed[s], embed[t]) for s, t in old_upper} == {
        (s, t) for s, t in graph if s in old}
    rows = defaultdict(set)
    for s, t in graph:
        rows[s].add(t)
    ideal_idempotents = checks = 0
    for e in range(n):
        if e in old or table[e][e] != e:
            continue
        ideal_idempotents += 1
        left = {table[u][r] for u in rows[e] for r in partners[e]}
        for p in left:
            for v in rows[e]:
                assert table[p][v] in rows[e], ('ideal tightness', e, p, v)
                checks += 1
    return dict(monoid_size=n, first_graph_pairs=len(graph), old_pairs=len(old_upper),
                ideal_idempotents=ideal_idempotents, distinct_sandwich_checks=checks,
                table_sha256=hashlib.sha256(table_path.read_bytes()).hexdigest(),
                projection_sha256=hashlib.sha256(projection_path.read_bytes()).hexdigest(),
                oracle_sha256=hashlib.sha256(oracle_path.read_bytes()).hexdigest(),
                old_upper_sha256=hashlib.sha256(old_upper_path.read_bytes()).hexdigest(),
                scope='guarded ideal hypotheses verified using supplied base and old certificates')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('first','oracle','old_input','old_upper','table','projection','report'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    result = verify(args.first, args.oracle, args.old_input, args.old_upper, args.table, args.projection)
    args.report.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))

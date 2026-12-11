"""Verify the capped counter's ordinary repair, finite upper and stopping test."""

import argparse
import hashlib
import json
from pathlib import Path
import pickle
import subprocess

from full_expansion_sigma1 import Expansion
from sigma3_joint_base_filter import joint_defects
from sigma3_local_factor_upper import refine
from verify_projected_sigma2_positive import read_tables, verify as verify_positive
from verify_sigma3_joint_base import check_first
from verify_sigma3_local_factor_stop import verify as verify_local


def bind_cayley(engine, monoid, chosen):
    elements = monoid['elements']
    locations = {x: i for i, x in enumerate(elements)}
    assert len(locations) == len(elements) and elements[0] == (0, 1)
    assert set(chosen) <= locations.keys() and set(monoid['generators']) <= set(chosen)
    right = [[locations[engine.multiply(x, a)] for a in monoid['generators']] for x in elements]
    assert right == monoid['transitions']
    order, parent = [0], {0: None}
    for i in order:
        for letter, j in enumerate(right[i]):
            if j not in parent:
                parent[j] = i, letter
                order.append(j)
    assert len(order) == len(elements)
    return right, locations, order, parent


def compact_premise(certificate, node):
    original = certificate['proofs']
    ancestors, pending = {node}, [node]
    for i in pending:
        for child in original[i][-2:]:
            if child >= 0 and child not in ancestors:
                ancestors.add(child)
                pending.append(child)
    indices = {-1: -1} | {i: j for j, i in enumerate(sorted(ancestors))}
    return dict(certificate,
                proofs=[[*original[i][:-2], *(indices[j] for j in original[i][-2:])]
                        for i in sorted(ancestors)], maximal_roots=[indices[node]])


def check(folder, upper_checker):
    table, first_graph, base_points, base_report = check_first(folder, upper_checker)
    first_path, second_path = folder / 'first.pkl', folder / 'second-lower.pkl'
    first = pickle.loads(first_path.read_bytes())
    second = pickle.loads(second_path.read_bytes())
    data = first['input']
    assert data == second['input']
    assert data['cap'] == 4 and data['counter_letter'] == 1 and data['counter_location'] == 2
    old = pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())
    old_input = old['monoid211']
    width = data['cap'] + 1
    for letter, (original, decorated) in enumerate(zip(old_input['generators'], data['generators'], strict=True)):
        for q, target in enumerate(original):
            expected = width * target if target >= 0 else -1
            extra = int(letter == 1 and q == 2)
            assert tuple(decorated[q * width:(q + 1) * width]) == tuple(
                expected + min(4, i + extra) if expected >= 0 else -1 for i in range(width))
    projection = data['projection211']
    assert set(projection) == set(range(211))
    for value, image in zip(data['elements'], projection, strict=True):
        assert tuple(q // width if q >= 0 else -1 for q in value[::width]) == old_input['elements'][image]
    assert all(projection[u] == old_input['table'][projection[s]][projection[t]]
               for s, row in enumerate(table) for t, u in enumerate(row))

    engine = Expansion(table)
    rows = [0] * len(table)
    for r, s in data['sigma2_pairs']:
        rows[s] |= 1 << r
    base_transcript = json.loads((folder / 'base.jsonl').read_text().splitlines()[-1])
    assert set(map(tuple, data['sigma2_pairs'])) == set(map(tuple, base_transcript['projected_sigma2_pairs']))
    updates = [(s, f | engine.product(engine.product(f, rows[s]), f)) if table[s][s] == s else (s, f)
               for s, f in ((s, 1 << s) for s in range(len(table)))]
    right, locations, order, parents = bind_cayley(engine, first, updates)
    assert first['elements'] == second['source_oracle']['elements']

    in_path = folder / 'first-source.in'
    projection_path = folder / 'first-source.projection.txt'
    proof_path = folder / 'first-source-positive.json'
    oracle_path = folder / 'first-source.jsonl'
    source_table, sources, first_projection, root_table = read_tables(in_path, projection_path)
    assert table == [list(row) for row in root_table]
    assert sources == [locations[g] for g in first['generators']]
    assert first_projection == [s for s, f in first['elements']]
    for s, row in enumerate(source_table):
        assert row[0] == s
        for i in order[1:]:
            parent, a = parents[i]
            assert row[i] == right[row[parent]][a]
    stats, oracle = map(json.loads, oracle_path.read_text().splitlines())
    proof = json.loads(proof_path.read_text())
    positive = verify_positive(source_table, sources, first_projection, root_table, proof, oracle)
    rows = [0] * len(first['elements'])
    for r, s in oracle['projected_sigma2_pairs']:
        rows[s] |= 1 << r
    assert rows == second['source_oracle']['rows']
    lower_updates = []
    for i, (s, f) in enumerate(first['elements']):
        full = table[s][s] == s and engine.product(f, f) == f
        lower_updates.append((s, f | engine.product(engine.product(f, rows[i]), f) if full else f))
    _, locations_second, _, _ = bind_cayley(engine, second, lower_updates)

    pair, source, middle = (333, 365), 1358, 147
    left, right_factor, node = 333, 239, 15135
    assert source == locations[333, sum(1 << x for x in (23, 239, 291, 333))]
    candidate = first['elements'][source]
    assert engine.multiply(candidate, candidate) == candidate
    assert left in engine.members(candidate[1]) and right_factor in engine.members(candidate[1])
    assert node in proof['maximal_roots'] and proof['proofs'][node][0] == middle
    assert source in proof['proofs'][node][2] and table[table[left][middle]][right_factor] == pair[1]
    compact = compact_premise(proof, node)
    compact_report = verify_positive(source_table, sources, first_projection, root_table, compact)
    (folder / 'ordinary-positive-333-365.json').write_text(json.dumps(compact, indent=2) + '\n')
    assert pair not in first_graph
    graph = engine.graph(second['elements'])
    assert graph == second['pairs'] and {pair, (333, 409)} <= graph
    assert {(projection[s], projection[t]) for s, t in graph} == old['sigma3_211']
    defects, tests = joint_defects(table, graph, base_points)
    assert not defects

    ordinary = refine(second, sources, lengths=(2, 3, 4), strong=False)
    assert not ordinary['uncertain']
    ordinary_report = verify_local(ordinary, True, True)
    (folder / 'ordinary-upper.pkl').write_bytes(pickle.dumps(ordinary))
    strong_source = dict(second, source_oracle={'elements': second['elements']})
    second_generators = [locations_second[g] for g in second['generators']]
    strong = refine(strong_source, second_generators, lengths=(2, 3, 4), strong=True)
    assert not strong['uncertain']
    strong_report = verify_local(strong, False, True)
    (folder / 'strong-upper.pkl').write_bytes(pickle.dumps(strong))
    return {'verified': True, 'base': base_report, 'first_size': len(first['elements']),
            'second_size': len(second['elements']), 'source_positive': positive,
            'first_graph_pairs': len(first_graph), 'second_graph_pairs': len(graph),
            'projected_second_graph_pairs': len(old['sigma3_211']), 'joint_defect_checks': tests,
            'oracle_claimed_complete': stats.get('complete'), 'ordinary_upper': ordinary_report,
            'strong_upper': strong_report, 'ordinary_repair': {'pair': pair, 'source': source,
            'outside': [left, right_factor], 'middle': middle, 'compact_positive': compact_report},
            'exact_algorithm_stop_and_reference_graph': True,
            'sha256': {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                       for path in (first_path, second_path, in_path, projection_path, proof_path, oracle_path)}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--upper-checker', type=Path,
                        default=Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
    args = parser.parse_args()
    report = json.dumps(check(args.folder, args.upper_checker), indent=2) + '\n'
    (args.folder / 'ordinary-repair-verification.json').write_text(report)
    print(report, end='')

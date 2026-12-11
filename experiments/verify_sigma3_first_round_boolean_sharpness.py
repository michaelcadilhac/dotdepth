"""Verify exact Boolean alternation height four for four saved benchmark presentations."""
import gzip
import hashlib
import json
import pickle
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_sigma3_guarded_ideal import first_graph
from verify_sigma3_target_separator157 import transforms, verify as verify157
from verify_sigma3_target_separator347 import matrices, verify as verify347


def check_order(table, graph, zero, upper_idempotent):
    n = len(table)
    assert all(table[x][zero] == zero == table[zero][x] for x in range(n))
    assert upper_idempotent != zero and table[upper_idempotent][upper_idempotent] == upper_idempotent
    assert (zero, upper_idempotent) in graph
    # first_graph reverses these ordered positive pairs to obtain the dual
    # premise row, then closes the elementary idempotent sandwiches.
    fourth, _ = first_graph(table, {'projected_sigma2_pairs': graph})
    rows = [set() for _ in table]
    for s, t in fourth:
        rows[s].add(t)
    for s, row in enumerate(rows):
        assert s in row
        assert all(rows[t] <= row for t in row)
        assert all(s == t or s not in rows[t] for t in row)
    return {'size': n, 'sigma3_pairs': len(graph), 'sigma4_pairs': len(fourth),
            'zero': zero, 'sigma3_nonzero_upper_idempotent': upper_idempotent,
            'sigma4_partial_order': True, 'Boolean_alternation_height': 4}


def direct_small(size):
    proof_file = Path(f'proof-search/_archive/sigma3-{size}-target-base-positive.json.gz')
    with gzip.open(proof_file, 'rt') as stream:
        proof = json.load(stream)
    if size == 157:
        table, _ = transforms()
        report = verify157(proof)
        count = report['first_graph']
    else:
        _, table, _ = matrices()
        report = verify347(proof)
        count = report['graph']
    pairs = {(proof['proofs'][i][0], v) for i in proof['maximal_roots'] for v in proof['proofs'][i][2]}
    graph, _ = first_graph(table, {'projected_sigma2_pairs': pairs})
    assert len(graph) == count and report['verified']
    return check_order(table, graph, 13, 91) if size == 157 else check_order(table, graph, 28, 313)


def capped_gate():
    folder = Path('proof-search/_archive/research-cache/211-capped-counter/cap4-411')
    report = json.loads((folder / 'ordinary-repair-verification.json').read_text())
    assert report['verified'] and report['exact_algorithm_stop_and_reference_graph']
    for name, digest in report['sha256'].items():
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest
    second = pickle.loads((folder / 'second-lower.pkl').read_bytes())
    data = second['input']
    table, projection = data['table'], data['projection211']
    graph = Expansion(table).graph(second['elements'])
    assert graph == second['pairs'] and len(graph) == report['second_graph_pairs'] == 1443
    projected_graph = {(projection[s], projection[t]) for s, t in graph}
    old = pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())['monoid211']
    old_table = old['table']
    assert set(projection) == set(range(211))
    assert all(projection[u] == old_table[projection[s]][projection[t]]
               for s, row in enumerate(table) for t, u in enumerate(row))
    assert [projection[g] for g in data['generator_indices']] == old['generator_indices']
    return [check_order(old_table, projected_graph, 23, 185), check_order(table, graph, 23, 221)]


if __name__ == '__main__':
    reports = [direct_small(157), direct_small(347), *capped_gate()]
    assert {r['size']: r['sigma4_pairs'] for r in reports} == {157: 257, 347: 491, 211: 307, 411: 635}
    print(json.dumps({'verified': True, 'cases': sorted(reports, key=lambda r: r['size'])}, indent=2))

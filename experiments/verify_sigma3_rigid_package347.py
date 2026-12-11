"""Verify the M347 obstruction to carrying two idempotent upper images together."""
import gzip
import json
import pickle
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from full_expansion_sigma1 import Expansion
from verify_projected_sigma2_positive import verify as verify_positive
from verify_sigma3_guarded_ideal import first_graph
from verify_sigma3_profile_obstruction347 import verify as verify_common_source
from verify_sigma3_target_separator347 import matrices, verify as verify_exact_graph


def main():
    output = Path('proof-search/_archive')
    with gzip.open(output / 'sigma3-347-target-base-positive.json.gz', 'rt') as stream:
        base_proof = json.load(stream)
        common = verify_common_source(base_proof, json.loads(
            (output / 'sigma3-347-profile-obstruction-premise.json').read_text()))
    exact_graph = verify_exact_graph(base_proof)
    e, upper_images = common['sound_rating']
    assert e == 28 and {151, 305} <= set(upper_images)
    _, table, _ = matrices()
    expansion = Expansion(table)
    with (output / 'sigma3-347-invariant-data.pkl').open('rb') as stream:
        data = pickle.load(stream)
    elements = data['source']
    assert elements == data['expansions'][-1] and set(elements) == set(data['next_elements'])
    assert table == data['input']['table'] and len(elements) == 1611
    index = {x: i for i, x in enumerate(elements)}
    multiplication = [[index[expansion.multiply(x, y)] for y in elements] for x in elements]
    with gzip.open(output / 'sigma3-347-positive.json.gz', 'rt') as stream:
        proof = json.load(stream)
    generators = proof['generators']
    projection = [s for s, _ in elements]
    positive = verify_positive(multiplication, generators, projection, table, proof)
    rows = [0] * len(elements)
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        table_path, projection_path, upper_path = [folder / x for x in ('E', 'pi', 'upper')]
        with table_path.open('w') as stream:
            print(len(elements), len(generators), file=stream)
            print(*generators, file=stream)
            for row in multiplication:
                print(*row, file=stream)
        with projection_path.open('w') as stream:
            print(len(table), file=stream)
            print(*projection, file=stream)
            for row in table:
                print(*row, file=stream)
        with gzip.open(output / 'sigma3-347-upper.txt.gz', 'rb') as source, upper_path.open('wb') as target:
            shutil.copyfileobj(source, target)
        checker = output / 'research-cache/bin/verify-projected-upper'
        upper = json.loads(subprocess.check_output([checker, table_path, projection_path, upper_path]))
        assert upper['verified_upper']
        with upper_path.open() as stream:
            count = int(next(stream))
            for _ in range(count):
                root, _, length, *members = map(int, next(stream).split())
                assert len(members) == length
                for member in members:
                    rows[member] |= 1 << root
            assert not stream.read().strip()
    positive_rows = [0] * len(elements)
    for node in proof['maximal_roots']:
        root, _, members = proof['proofs'][node][:3]
        for member in members:
            positive_rows[member] |= 1 << root
    assert rows == positive_rows == data['projected_pi2_rows']
    rates_by_anchor = [[] for _ in table]
    for s, rating in elements:
        rates_by_anchor[s].append(rating)
    strong_checks = 0
    for i, (s, rating) in enumerate(elements):
        power = rating
        while expansion.product(power, power) != power:
            power = expansion.product(power, rating)
        e = s
        while table[e][e] != e:
            e = table[e][s]
        strong = power | expansion.product(expansion.product(power, rows[i]), power)
        assert any(strong & ~g == 0 for g in rates_by_anchor[e])
        strong_checks += 1
    assert table[151][151] == 151 and table[305][305] == 305
    candidates = []
    for i, (s, rating) in enumerate(elements):
        if s == e and all((rating >> v) & 1 for v in (151, 305)):
            missing = [v for v in upper_images if not ((rows[i] >> v) & 1)]
            assert 305 in missing
            candidates.append({'index': i, 'missing': missing})
    assert [r['index'] for r in candidates] == [444, 495]
    row_members = [set() for _ in table]
    for s, rating in elements:
        row_members[s].update(expansion.members(rating))
    single_checks = 0
    failed_double_checks = 0
    protected = set()
    for s, rating in elements:
        if table[s][s] != s:
            continue
        compatible = [g for i, (e, g) in enumerate(elements) if e == s and rating & ~rows[i] == 0]
        idempotent_carriers = [g for g in compatible if expansion.product(g, g) == g]
        requested = [f for f in expansion.members(rating) if table[f][f] == f]
        for f in requested:
            assert any((g >> f) & 1 for g in idempotent_carriers)
            single_checks += 1
            for h in requested:
                if any((g >> f) & 1 and (g >> h) & 1 for g in compatible):
                    continue
                failed_double_checks += 1
                for t in range(len(table)):
                    if table[f][t] == t == table[t][h]:
                        assert t in row_members[s]
                        protected.add((s, f, t, h))
    assert failed_double_checks == 32
    bases = [sum(1 << v for v in members) for members in row_members]
    envelope_checks = {'base_points': 0, 'single': 0, 'double': 0, 'double_unavailable': 0}
    for node in base_proof['maximal_roots']:
        s, _, members = base_proof['proofs'][node][:3]
        if table[s][s] != s:
            continue
        envelope_checks['base_points'] += 1
        support = bases[s] & sum(1 << v for v in set(members))
        while True:
            smaller = support & expansion.product(support, support)
            if smaller == support:
                break
            support = smaller
        compatible = [g for i, (e, g) in enumerate(elements) if e == s and
                      support & ~rows[i] == 0 and expansion.product(g, g) == g]
        requested = [v for v in expansion.members(support) if table[v][v] == v]
        for f in requested:
            assert any((g >> f) & 1 for g in compatible)
            envelope_checks['single'] += 1
            for h in requested:
                envelope_checks['double'] += 1
                if not any((g >> f) & 1 and (g >> h) & 1 for g in compatible):
                    envelope_checks['double_unavailable'] += 1
                    assert all(t in row_members[s] for t in range(len(table))
                               if table[f][t] == t == table[t][h])
    base_pairs = {(base_proof['proofs'][i][0], v) for i in base_proof['maximal_roots']
                  for v in base_proof['proofs'][i][2]}
    first, _ = first_graph(table, {'projected_sigma2_pairs': base_pairs})
    assert first == {(e, v) for e, row in enumerate(row_members) for v in row}
    assert exact_graph['graph'] == len(first) == 1131
    print(json.dumps({'verified': True, 'sound_point': common['sound_rating'],
                      'checked_base': positive, 'checked_upper': upper,
                      'strong_to_downset_checks': strong_checks,
                      'double_carriers': candidates,
                      'single_idempotent_tests': single_checks,
                      'failed_double_tests': failed_double_checks,
                      'distinct_protected_combinations': len(protected),
                      'protected_by_151_305': sorted(t for s, f, t, h in protected
                                                     if (s, f, h) == (28, 151, 305)),
                      'protected_by_305_151': sorted(t for s, f, t, h in protected
                                                     if (s, f, h) == (28, 305, 151)),
                      'all_source_envelopes': envelope_checks}, indent=2))


if __name__ == '__main__':
    main()

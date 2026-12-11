"""Bind the high-rank rating oracle data to products in M299 × 2^M299."""

import argparse
import hashlib
import json
from pathlib import Path
import pickle
import subprocess

from full_expansion_sigma1 import Expansion
from verify_projected_sigma2_positive import read_tables, verify


def check(folder, ambient, upper_checker):
    data = pickle.loads((folder / 'input.pkl').read_bytes())
    stem = next(name for name in ('base-extended', 'base-recovered', 'base')
                if (folder / (name + '-positive.json')).is_file())
    oracle_path = folder / (stem + '.jsonl')
    proof_path = folder / (stem + '-positive.json')
    stats, oracle = map(json.loads, oracle_path.read_text().splitlines())
    paths = [folder / 'base.in', folder / 'base.projection.txt']
    table, generators, identity_projection, root = read_tables(*paths)
    assert [list(row) for row in table] == data['table']
    assert generators == data['generator_indices']
    assert identity_projection == list(range(len(table))) and root == table

    elements = data['elements']
    engine = Expansion(ambient['table'])
    assert len(set(elements)) == len(table) == len(elements) and elements[0] == (0, 1)
    assert all(rating >> s & 1 and rating.bit_length() <= engine.n for s, rating in elements)
    assert all(elements[u] == engine.multiply(elements[s], elements[t])
               for s, row in enumerate(table) for t, u in enumerate(row))
    queue, reached = [0], {0}
    for s in queue:
        for g in generators:
            target = table[s][g]
            if target not in reached:
                queue.append(target)
                reached.add(target)
    assert len(reached) == len(elements)
    for s, row in enumerate(table):
        value = row[s]
        for _ in range(len(table)):
            next_value = table[value][s]
            if next_value == value:
                break
            value = next_value
        else:
            raise AssertionError(('periodic input', s))
    old = data['old211']
    old_indices = {x: i for i, x in enumerate(old['elements'])}
    projection211 = [old_indices[ambient['elements'][s]] for s, rating in elements]
    assert projection211 == data['projection211'] and set(projection211) == set(range(211))
    assert all(old['table'][projection211[s]][projection211[t]] == projection211[u]
               for s, row in enumerate(table) for t, u in enumerate(row))

    positive = verify(table, generators, identity_projection, root,
                      json.loads(proof_path.read_text()), oracle)
    points = oracle['maximal_pointed_ratings']
    upper_path = folder / (stem + '-upper.txt')
    with upper_path.open('w') as stream:
        print(len(points), file=stream)
        for s, b, values in points:
            print(s, b, len(values), *values, file=stream)
    process = subprocess.run([upper_checker, *paths, upper_path], capture_output=True, text=True)
    if process.returncode == 0:
        upper = json.loads(process.stdout)
        assert upper['verified_upper']
    else:
        upper = {'verified_upper': False, 'exit': process.returncode,
                 'stdout': process.stdout, 'stderr': process.stderr}
    return {'verified': upper['verified_upper'], 'oracle_complete': stats.get('complete'),
            'input_size': len(table), 'generator_reachable_values': len(reached),
            'projection211_surjective': True,
            'positive': positive, 'upper': upper,
            'sha256': {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                       for path in [*paths, oracle_path, proof_path, upper_path, folder / 'input.pkl']}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders', type=Path, nargs='+')
    parser.add_argument('--upper-checker', type=Path,
                        default=Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
    args = parser.parse_args()
    ambient = pickle.loads(Path('proof-search/_archive/research-cache/211-source-extensions/trial16-299/first.pkl')
                           .read_bytes())['input']
    for folder in args.folders:
        result = check(folder, ambient, args.upper_checker)
        (folder / 'base-verification.json').write_text(json.dumps(result, indent=2) + '\n')
        print(folder.name, result['upper'], flush=True)

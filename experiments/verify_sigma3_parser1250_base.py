"""Certify the saved M1250 base oracle and first expansion without a source table."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import pickle
import subprocess
from tempfile import TemporaryDirectory

from full_expansion_sigma1 import Expansion
from sigma3_lower_profile_parser import compose, generators, monoid, verify as verify_parser
from verify_projected_sigma2_positive import read_tables, verify as verify_positive


def verify(folder, upper_checker):
    oracle_path = folder / 'base.jsonl.gz'
    proof_path = folder / 'base-positive.json.gz'
    first_path = folder / 'first.pkl.gz'
    with gzip.open(oracle_path, 'rt') as stream:
        summary, oracle = map(json.loads, stream.read().splitlines())
    assert summary.get('complete') is not False
    with gzip.open(proof_path, 'rt') as stream:
        proof = json.load(stream)
    with gzip.open(first_path, 'rb') as stream:
        first = pickle.load(stream)

    letters = generators()
    values, index, transitions = monoid(letters)
    parser = verify_parser(letters, values, index, transitions)
    table = first['table']
    size = len(values)
    assert len(table) == size
    assert all(row == [index[compose(left, right)] for right in values]
               for left, row in zip(values, table, strict=True))
    letters = parser['generator_indices']
    with TemporaryDirectory(prefix='sigma3-parser1250-base-') as name:
        temporary = Path(name)
        table_path = temporary / 'base.in'
        projection_path = temporary / 'base.projection.txt'
        upper_path = temporary / 'base-upper.txt'
        with table_path.open('w') as source, projection_path.open('w') as projection:
            print(size, len(letters), file=source)
            print(*letters, file=source)
            print(size, file=projection)
            print(*range(size), file=projection)
            for row in table:
                encoded = ' '.join(map(str, row)) + '\n'
                source.write(encoded)
                projection.write(encoded)
        positive = verify_positive(*read_tables(table_path, projection_path), proof, oracle)
        points = oracle['maximal_pointed_ratings']
        with upper_path.open('w') as stream:
            print(len(points), file=stream)
            for root, content, members in points:
                print(root, content, len(members), *members, file=stream)
        process = subprocess.run([upper_checker, table_path, projection_path, upper_path],
                                 check=True, capture_output=True, text=True)
        upper = json.loads(process.stdout)
        assert upper['verified_upper']

    engine = Expansion(table)
    rows = [0] * size
    for r, s in oracle['projected_sigma2_pairs']:
        rows[s] |= 1 << r
    assert rows == first['base_rows']
    seeds = set()
    for s, row in enumerate(table):
        diagonal = 1 << s
        rating = diagonal
        if row[s] == s:
            rating |= engine.product(engine.product(diagonal, rows[s]), diagonal)
        seeds.add((s, rating))

    elements = first['elements']
    chosen = first['generators']
    locations = {element: i for i, element in enumerate(elements)}
    assert len(locations) == len(elements) and elements[0] == (0, 1)
    assert seeds <= locations.keys() and set(chosen) <= seeds
    assert len(first['transitions']) == len(elements)
    assert all(row == [locations[engine.multiply(element, letter)] for letter in chosen]
               for element, row in zip(elements, first['transitions'], strict=True))
    reachable = [0]
    seen = {0}
    for source in reachable:
        for target in first['transitions'][source]:
            if target not in seen:
                seen.add(target)
                reachable.append(target)
    assert len(seen) == len(elements)
    assert engine.graph(elements) == first['pairs']
    return {'verified': True, 'parser': parser, 'base_positive': positive, 'base_upper': upper,
            'first_expansion_size': len(elements), 'first_generators': len(chosen),
            'first_maximal_ratings': len(engine.maximal(elements)), 'first_graph_pairs': len(first['pairs']),
            'sha256': {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                       for path in (oracle_path, proof_path, first_path)}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--upper-checker', type=Path,
                        default=Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
    args = parser.parse_args()
    report = json.dumps(verify(args.folder, args.upper_checker), indent=2) + '\n'
    (args.folder / 'base-verification.json').write_text(report)
    print(report, end='')

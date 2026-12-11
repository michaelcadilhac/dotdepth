"""Screen a capped counter on a single edge of the old M211 action."""

import argparse
import json
from pathlib import Path
import pickle
import subprocess

from full_expansion_fast_search import monoid, write_input
from sigma3_211_first_embedding import expansion
from sigma3_joint_base_filter import joint_defects


def prepare(old, cap, letter, location):
    width = cap + 1
    generators = [tuple(-1 if t < 0 else width * t + min(cap, i + (a == letter and s == location))
                        for s, t in enumerate(g) for i in range(width))
                  for a, g in enumerate(old['generators'])]
    elements, table, indices, words, omega = monoid(generators, limit=5000)
    old_index = {value: i for i, value in enumerate(old['elements'])}
    projection = [old_index[tuple(t // width if t >= 0 else -1 for t in value[::width])]
                  for value in elements]
    assert set(projection) == set(range(len(old['elements'])))
    assert all(projection[u] == old['table'][projection[s]][projection[t]]
               for s, row in enumerate(table) for t, u in enumerate(row))
    return {'cap': cap, 'counter_letter': letter, 'counter_location': location,
            'elements': elements, 'table': table, 'generator_indices': indices,
            'generators': generators, 'words': words, 'omega': omega, 'projection211': projection}


def run(folder, data, old_graph, oracle_seconds):
    table_path, projection_path = folder / 'base.in', folder / 'base.projection.txt'
    table = data['table']
    with (folder / 'input.pkl').open('wb') as stream:
        pickle.dump(data, stream)
    write_input(table_path, (data['elements'], table, data['generator_indices'], None, None))
    with projection_path.open('w') as stream:
        print(len(table), file=stream)
        print(*range(len(table)), file=stream)
        for row in table:
            print(*row, file=stream)
    oracle_path = folder / 'base.jsonl'
    with oracle_path.open('w') as out, (folder / 'base.log').open('w') as err:
        proc = subprocess.run(['proof-search/_archive/research-cache/bin/sigma2-projected',
                               table_path, projection_path, '1500000',
                               folder / 'base-positive.json', str(oracle_seconds)], stdout=out, stderr=err)
    if proc.returncode:
        return {'size': len(table), 'base_oracle_exit': proc.returncode}

    stats, oracle = map(json.loads, oracle_path.read_text().splitlines())
    assert stats.get('complete') is not False
    pairs = oracle['projected_sigma2_pairs']
    data['sigma2_pairs'] = pairs
    engine, _, elements, generators, transitions = expansion(data, pairs)
    graph = engine.graph(elements)
    projection = data['projection211']
    projected_graph = {(projection[s], projection[t]) for s, t in graph}
    defects, tests = joint_defects(table, graph, oracle['maximal_pointed_ratings'])
    with (folder / 'first.pkl').open('wb') as stream:
        pickle.dump({'input': data, 'elements': elements, 'generators': generators,
                     'transitions': transitions, 'pairs': graph}, stream)
    return {'size': len(table), 'base_oracle_exit': proc.returncode, 'first_size': len(elements),
            'first_generators': len(generators), 'first_graph': len(graph),
            'projected_first': len(projected_graph), 'missing_true_projections': sorted(old_graph - projected_graph),
            'root_fiber_195': [i for i, s in enumerate(projection) if s == 195],
            'target_fiber_135': [i for i, s in enumerate(projection) if s == 135],
            'first_lifts_195_135': sorted((s, t) for s, t in graph
                                          if (projection[s], projection[t]) == (195, 135)),
            'joint_tests': tests, 'joint_defects': [[s, t, *w] for (s, t), w in sorted(defects.items())]}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--cap', type=int, default=4)
    parser.add_argument('--letter', type=int, default=1)
    parser.add_argument('--location', type=int, default=2)
    parser.add_argument('--oracle-seconds', type=int, default=120)
    args = parser.parse_args()
    with Path('proof-search/_archive/sigma3-394-verification.pkl').open('rb') as stream:
        old_bundle = pickle.load(stream)
    args.folder.mkdir(exist_ok=True, parents=True)
    result = run(args.folder, prepare(old_bundle['monoid211'], args.cap, args.letter, args.location),
                 old_bundle['sigma3_211'], args.oracle_seconds)
    report = json.dumps(result, indent=2) + '\n'
    (args.folder / 'first-summary.json').write_text(report)
    print(report, end='')

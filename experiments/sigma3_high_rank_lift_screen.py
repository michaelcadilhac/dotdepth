"""Screen the high-rank rating inputs for an inherited ordinary repair."""

import argparse
from collections import Counter, defaultdict
import hashlib
from itertools import islice, product
import json
from math import prod
from pathlib import Path
import pickle

from full_expansion_sigma1 import Expansion
from sigma3_211_first_embedding import expansion


DEFECT_ROOTS = {88, 120, 195, 206}


def project_mask(rating, projection):
    result = 0
    while rating:
        bit = rating & -rating
        rating ^= bit
        result |= 1 << projection[bit.bit_length() - 1]
    return result


def scan(folder, old_bundle, max_assignments):
    with (folder / 'input.pkl').open('rb') as stream:
        data = pickle.load(stream)
    stem = next(name for name in ('base-extended', 'base-recovered', 'base')
                if (folder / (name + '-positive.json')).is_file())
    name = stem + '.jsonl'
    raw_oracle = (folder / name).read_bytes()
    lines = raw_oracle.splitlines()
    if len(lines) != 2:
        return {'base_complete': False, 'base_oracle': name}
    if json.loads(lines[0]).get('complete') is False:
        report_path = folder / 'base-verification.json'
        if not report_path.is_file():
            return {'base_complete': False, 'base_oracle': name}
        report = json.loads(report_path.read_text())
        if not (report['verified'] and report['sha256'].get(name) == hashlib.sha256(raw_oracle).hexdigest()):
            return {'base_complete': False, 'base_oracle': name}
    oracle = json.loads(lines[1])
    projection = data['projection211']
    old_graph = old_bundle['sigma3_211']
    old = old_bundle['monoid211']
    assert old == data['old211']
    old_engine, _, old_elements, old_generators, old_transitions = expansion(old, old['sigma2_pairs'])
    old_first = old_engine.graph(old_elements)
    zero = 23
    assert set(old['table'][zero]) == {zero} and all(row[zero] == zero for row in old['table'])
    assert all(s != zero for s, t in old_graph - old_first)
    new_engine, _, new_elements, new_generators, new_transitions = expansion(
        data, oracle['projected_sigma2_pairs'])
    graph = new_engine.graph(new_elements)
    projected_graph = {(projection[s], projection[t]) for s, t in graph}
    assert projected_graph <= old_first
    summary = {'size': len(projection), 'first_graph': len(graph),
               'projected_first': len(projected_graph),
               'missing_true_projections': sorted(old_graph - projected_graph)}
    summary_path = folder / 'first-summary.json'
    if summary_path.exists():
        assert json.loads(summary_path.read_text()) == json.loads(json.dumps(summary))
    else:
        summary_path.write_text(json.dumps(summary, indent=2) + '\n')

    by_root = defaultdict(list)
    for i, (s, rating) in enumerate(new_elements):
        by_root[projection[s]].append((i, project_mask(rating, projection)))
    choices = []
    for s, rating in old_generators:
        candidates = [i for i, image in by_root[s] if rating & ~image == 0]
        candidates.sort(key=lambda i: (new_elements[i][1].bit_count(), i))
        choices.append(candidates)
    count = prod(map(len, choices))
    print(folder.name, 'first expansion', len(new_elements), 'choices', list(map(len, choices)),
          'assignments', count, flush=True)
    old_idempotents = [old_engine.multiply(x, x) == x for x in old_elements]
    new_idempotents = [new_engine.multiply(x, x) == x for x in new_elements]
    new_indices = {x: i for i, x in enumerate(new_elements)}
    lift_transitions = {}
    assignments = []
    for assignment in islice(product(*choices), max_assignments):
        for i in assignment:
            if i not in lift_transitions:
                lift = new_elements[i]
                lift_transitions[i] = [new_indices[new_engine.multiply(x, lift)] for x in new_elements]
        transitions = [lift_transitions[i] for i in assignment]
        paired = [(0, 0)]
        seen = set(paired)
        for small, big in paired:
            for a, nxt in enumerate(old_transitions[small]):
                target = nxt, transitions[a][big]
                if target not in seen:
                    seen.add(target)
                    paired.append(target)
        bad_roots = Counter(old_elements[small][0] for small, big in paired
                            if old_idempotents[small] and not new_idempotents[big])
        assignments.append({'lift_indices': assignment, 'paired_states': len(paired),
                            'nonidempotent_lifts': sum(bad_roots.values()), 'bad_roots': bad_roots,
                            'bad_primitive_roots': sorted(DEFECT_ROOTS & bad_roots.keys()),
                            'only_bad_root_is_absorbing_zero': set(bad_roots) <= {zero}})
        if not DEFECT_ROOTS & bad_roots.keys():
            print(folder.name, 'all primitive roots lift', assignment, dict(bad_roots), flush=True)
            break

    lifts_path = folder / 'first-lift-input.pkl'
    with lifts_path.open('wb') as stream:
        pickle.dump({'input': data, 'elements': new_elements, 'generators': new_generators,
                     'transitions': new_transitions, 'pairs': graph}, stream)
    return dict(summary, base_complete=True, base_oracle=name, first_expansion_size=len(new_elements),
                first_generators=len(new_generators), lift_choices=choices, lift_assignments=count,
                exhaustive_assignments=len(assignments) == count, assignments=assignments)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders', type=Path, nargs='+')
    parser.add_argument('--max-assignments', type=int, default=128)
    args = parser.parse_args()
    with Path('proof-search/_archive/sigma3-394-verification.pkl').open('rb') as stream:
        old_bundle = pickle.load(stream)
    for folder in args.folders:
        report = scan(folder, old_bundle, args.max_assignments)
        (folder / 'relational-lift-screen.json').write_text(json.dumps(report, indent=2) + '\n')

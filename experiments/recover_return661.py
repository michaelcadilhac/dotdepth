#!/usr/bin/env python3
"""Reconstruct the promising 661-element return-bridge example durably.

This only constructs the input and its exact first expansion.  It does not
claim that the expansion has stopped, or that its graph is incomplete.
"""
import argparse
import json
from pathlib import Path
import pickle
import subprocess

from full_expansion_fast_search import monoid, write_input
from full_expansion_sigma1 import Expansion
from full_expansion_sigma3 import write_expansion_table
from sigma3_counterexample_validate import minimize_generators
from sigma2_tightness_search import tightness_failure, trivial_from_sigma2
from trivial_pairs_corrected import contents


def projection_file(path, table, elements):
    with path.open('w') as stream:
        stream.write(str(len(table))+'\n')
        stream.write(' '.join(str(s) for s, f in elements)+'\n')
        for row in table:
            stream.write(' '.join(map(str, row))+'\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path('proof-search/_archive/sigma3-394-verification.pkl'))
    parser.add_argument('--output', type=Path, default=Path('proof-search/_archive/research-cache/661-return'))
    parser.add_argument('--engine', type=Path, default=Path('proof-search/_archive/research-cache/bin/sigma2-projected'))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with args.base.open('rb') as stream:
        base = pickle.load(stream)['input']
    generators = list(map(list, base['generators']))
    generators[0][2] = 12
    generators[1][12] = 2
    generators = tuple(map(tuple, generators))
    raw = monoid(generators, 1000)
    assert raw is not None and len(raw[0]) == 661
    elements, table, gi, words, omega = raw
    states, images, _ = contents(table, gi)
    data = {'generators': generators, 'elements': elements, 'table': table,
            'generator_indices': gi, 'words': words, 'omega': omega,
            'content_states': states, 'content_images': images,
            'cross_edits': ((0, 2, 12), (1, 12, 2)),
            'parent_input': str(args.base),
            'description': 'M394 with a:2->12 and b:12->2; states and letters zero-based.'}
    write_input(args.output/'base.in', raw)
    diagonal = [(s, 1 << s) for s in range(len(table))]
    projection_file(args.output/'base.projection.txt', table, diagonal)
    transcript = args.output/'base.projected.jsonl'
    if not transcript.exists() or transcript.stat().st_size == 0:
        with transcript.open('w') as out, (args.output/'base.log').open('w') as err:
            process = subprocess.run([str(args.engine), str(args.output/'base.in'),
                                      str(args.output/'base.projection.txt'), '1500000',
                                      str(args.output/'base-positive.json'), '60'],
                                     stdout=out, stderr=err)
        assert process.returncode == 0, 'Base oracle incomplete; retain its lower certificate.'
    events = [json.loads(line) for line in transcript.open()]
    assert events[0]['complete']
    Q = set(map(tuple, events[-1]['projected_sigma2_pairs']))
    assert len(Q) == 20257
    data['sigma2_pairs'] = Q
    data['trivial_sigma3_pairs'] = trivial_from_sigma2(table, gi, omega, Q)
    assert len(data['trivial_sigma3_pairs']) == 2945
    data['failure'] = tightness_failure(table, Q, data['trivial_sigma3_pairs'])
    pickle.dump(data, (args.output/'input.pkl').open('wb'))
    rows = [0] * len(table)
    for y, x in Q:
        rows[x] |= 1 << y
    ex = Expansion(table, 20000)
    updated = [(s, (1 << s) | ex.product(ex.product(1 << s, rows[s]), 1 << s))
               if table[s][s] == s else (s, 1 << s) for s in range(len(table))]
    E, gs, tr = ex.generate(updated)
    gs, tr = minimize_generators(gs, tr)
    result = {'input': data, 'elements': E, 'generators': gs, 'transitions': tr,
              'pairs': ex.graph(E), 'base_projected_pi2': rows}
    summary = {'input_size': len(table), 'sigma2_pairs': len(Q),
               'expansion_size': len(E), 'generators': len(gs),
               'maximal_elements': len(ex.maximal(E)), 'graph_size': len(result['pairs']),
               'halting_proved': False, 'completeness_proved': False,
               'counterexample_found': False}
    assert (len(E), len(gs), len(ex.maximal(E)), len(result['pairs'])) == (4517, 10, 935, 2945)
    result['summary'] = summary
    pickle.dump(result, (args.output/'stage1.pkl').open('wb'))
    write_expansion_table(E, gs, tr, args.output/'stage1.in')
    projection_file(args.output/'stage1.projection.txt', table, E)
    (args.output/'reconstruction.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()

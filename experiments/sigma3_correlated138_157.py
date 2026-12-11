#!/usr/bin/env python3
"""Correlate the formal Sigma2 obstruction with the M157 rating mechanism.

Screens exact first expansions for periodicity and the specified projected
Brandt rating. A failed tightness test is only a search filter.
"""
import argparse
import contextlib
from itertools import permutations
import json
from pathlib import Path
import pickle
import subprocess
import time

from full_expansion_counterexample import GENERATORS
from full_expansion_fast_search import monoid, write_input
from full_expansion_sigma1 import Expansion
from sigma3_counterexample_validate import minimize_generators
from sigma2_tightness_search import tightness_failure
from trivial_pairs_corrected import contents


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('proof-search/_archive/research-cache/correlated138-157'))
    parser.add_argument('--engine', type=Path, default=Path('proof-search/_archive/research-cache/bin/sigma2-projected'))
    parser.add_argument('--limit', type=int, default=2000)
    parser.add_argument('--timeout', type=float, default=30)
    args = parser.parse_args(); args.output.mkdir(parents=True, exist_ok=True)
    bundle = pickle.load(open('proof-search/_archive/sigma3-394-verification.pkl', 'rb'))
    A = bundle['monoid157']; index_a = {x:i for i,x in enumerate(A['elements'])}
    left = tuple(GENERATORS.values()); right = A['generators']
    started = time.monotonic()
    for trial, permutation in enumerate(permutations(range(4))):
        gs = tuple(left[a] + tuple(-1 if q < 0 else q+10 for q in right[permutation[a]])
                   for a in range(4))
        raw = monoid(gs, args.limit)
        event = {'trial': trial, 'permutation': permutation}
        if raw is None:
            print(json.dumps({**event, 'over_size_cap': True}), flush=True); continue
        es, T, gi, words, omega = raw; n = len(T)
        folder = args.output/f'case-{trial:02d}-{n}'; folder.mkdir(exist_ok=True)
        write_input(folder/'base.in', raw)
        with (folder/'base.projection.txt').open('w') as stream:
            stream.write(str(n)+'\n'); stream.write(' '.join(map(str, range(n)))+'\n')
            for row in T: stream.write(' '.join(map(str, row))+'\n')
        with (folder/'base.jsonl').open('w') as out, (folder/'base.log').open('w') as err:
            process = subprocess.run([str(args.engine), str(folder/'base.in'),
                                      str(folder/'base.projection.txt'), '1500000',
                                      str(folder/'base-positive.json'), str(args.timeout)],
                                     stdout=out, stderr=err)
        event.update(size=n, oracle_returncode=process.returncode)
        if process.returncode != 0:
            print(json.dumps({**event, 'oracle_inconclusive': True}), flush=True); continue
        events = [json.loads(line) for line in (folder/'base.jsonl').open()]
        assert events[0]['complete']
        Q = set(map(tuple, events[-1]['projected_sigma2_pairs']))
        states, images, _ = contents(T, gi)
        data = {'generators': gs, 'elements': es, 'table': T, 'generator_indices': gi,
                'words': words, 'omega': omega, 'content_states': states,
                'content_images': images, 'sigma2_pairs': Q,
                'permutation157': permutation, 'description': 'Correlated M138 x M157'}
        rows = [0]*n
        for r,s in Q: rows[s] |= 1 << r
        ex = Expansion(T, 30000)
        updates = [(s, (1 << s) | ex.product(ex.product(1 << s, rows[s]), 1 << s))
                   if T[s][s] == s else (s, 1 << s) for s in range(n)]
        try:
            E, generators, transitions = ex.generate(updates)
        except OverflowError:
            pickle.dump(data, (folder/'input.pkl').open('wb'))
            print(json.dumps({**event, 'expansion_cap': True}), flush=True); continue
        generators, transitions = minimize_generators(generators, transitions)
        graph = ex.graph(E)
        data['trivial_sigma3_pairs'] = graph
        pi = [index_a[tuple(-1 if q < 0 else q-10 for q in x[10:])] for x in es]
        target = {13,65,103}
        projected = [i for i,(s,f) in enumerate(E)
                     if pi[s] == 13 and {pi[t] for t in ex.members(f)} == target]
        periodic, exponent = [], 1
        for i,x in enumerate(E):
            power, seen, length = x, {}, 1
            while power not in seen:
                seen[power] = length
                nxt = ex.multiply(power,x)
                if nxt == power:
                    exponent = max(exponent,length); break
                power = nxt; length += 1
            else:
                periodic.append({'index': i, 'period': length-seen[power]})
        failure = tightness_failure(T,Q,graph)
        data['failure'] = failure
        pickle.dump(data, (folder/'input.pkl').open('wb'))
        pickle.dump({'input': data, 'elements': E, 'generators': generators,
                     'transitions': transitions, 'pairs': graph, 'projection157': pi,
                     'periodic_elements': periodic, 'projected_H': projected},
                    (folder/'first.pkl').open('wb'))
        event.update(sigma2_pairs=len(Q), expansion_size=len(E),
                     expansion_generators=len(generators), graph_size=len(graph),
                     tight=failure is None, periodic_elements=len(periodic),
                     projected_H=len(projected), aperiodic_index=exponent if not periodic else None,
                     seconds=time.monotonic()-started)
        (folder/'summary.json').write_text(json.dumps(event,indent=2)+'\n')
        print(json.dumps(event), flush=True)
        Expansion.members.cache_clear(); Expansion.product.cache_clear()


if __name__ == '__main__': main()

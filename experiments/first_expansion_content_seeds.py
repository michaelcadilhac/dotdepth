#!/usr/bin/env python3
"""Attach certified common-source contents to first-round expansion ratings.

The certificate is a positive projected Sigma_2 derivation over M itself.
The soundness lemma supplies the resulting Sigma_3 pointed imprints. This
does not assume completeness of the expansion. Products then supply seeds
for an independent PBPol(AT) saturation.
"""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import pickle

from full_expansion_sigma1 import Expansion
from verify_projected_sigma2_positive import verify


def build(data, certificate):
    table = data['table']
    n = len(table)
    generators = certificate['generators']
    verification = verify(table, generators, list(range(n)), table, certificate)
    states = {(0, 0)}
    pending = deque(states)
    contents = defaultdict(set)
    images = defaultdict(int)
    while pending:
        s, b = pending.popleft()
        contents[s].add(b)
        images[b] |= 1 << s
        for a, g in enumerate(generators):
            nxt = table[s][g], b | (1 << a)
            if nxt not in states:
                states.add(nxt)
                pending.append(nxt)
    ex = Expansion(table, 100000)
    premises = defaultdict(lambda: defaultdict(set))
    for node in certificate['maximal_roots']:
        r, c, values, *_ = certificate['proofs'][node]
        for x in values:
            premises[x][r].add(c)
    updated = []
    choices = {}
    sources = {}
    for x in range(n):
        f = 1 << x
        if table[x][x] != x:
            updated.append((x, f))
            choices[(x, f)] = contents[x]
            continue
        # One witness content per projected premise is sufficient. Including
        # the diagonal representative gives the two outer letters in B_x.
        b = min(contents[x], key=lambda c: (c.bit_count(), c))
        selected = []
        for r, possible in sorted(premises[x].items()):
            c = min(possible, key=lambda c: ((c & ~b).bit_count(), c.bit_count(), c))
            b |= c
            selected.append((r, c))
            f |= 1 << table[table[x][r]][x]
        element = x, f
        updated.append(element)
        sources[element] = {'common_content': b, 'premises': selected}
        # Every member of f is sandwiched by x. Padding B_x with any ordinary
        # word of image x therefore preserves every required upper image.
        choices[element] = {b | c for c in contents[x]}
        assert all(f & ~images[c] == 0 for c in choices[element])
    elements, gs, transitions = ex.generate(updated)
    generator_contents = [choices[g] for g in gs]
    reached = {(0, 0)}
    pending = deque(reached)
    seeds = set()
    while pending:
        i, b = pending.popleft()
        s, f = elements[i]
        assert f & ~images[b] == 0
        seeds.add((s, b, f))
        for a, possible in enumerate(generator_contents):
            j = transitions[i][a]
            for c in possible:
                nxt = j, b | c
                if nxt not in reached:
                    reached.add(nxt)
                    pending.append(nxt)
    return {'input': data, 'elements': elements, 'generators': gs,
            'transitions': transitions, 'pairs': ex.graph(elements),
            'seeds': seeds, 'content_states': states,
            'content_images': dict(images), 'base_certificate': certificate,
            'base_verification': verification, 'update_sources': sources,
            'generator_content_choices': generator_contents,
            'seed_justification': 'Simultaneous-witness soundness of the full-idempotent update; contents of its explicit common sources.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('certificate', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = build(pickle.load(args.input.open('rb')), json.loads(args.certificate.read_text()))
    pickle.dump(result, args.output.open('wb'))
    print(json.dumps({'input_size': len(result['input']['table']),
                      'expansion_size': len(result['elements']),
                      'graph_size': len(result['pairs']),
                      'pointed_seeds': len(result['seeds']),
                      'base_positive_verification': result['base_verification']}))


if __name__ == '__main__':
    main()

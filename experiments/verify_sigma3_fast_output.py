#!/usr/bin/env python3
"""Translate the experimental C++ output and invoke independent checkers.

No C++ search code is imported. Positive proofs and upper closure are checked
separately. Seeded positive proofs require an explicitly supplied certified
seed set and are not accepted by this initial unseeded verifier.
"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import pickle
import sys

from verify_sigma3_derivations import verify as verify_positive
from verify_sigma3_upper_bound import verify as verify_upper


def convert(raw, prior=None):
    mask = lambda values: sum(1 << x for x in set(values))
    skeys = [(s, b, mask(values)) for s, b, values, *_ in raw['S_proofs']]
    ukeys = [(s, b, frozenset((t, mask(values)) for t, values in inner))
             for s, b, inner, *_ in raw['U_proofs']]
    sp = dict(prior['S_proofs']) if prior is not None else {}
    up = dict(prior['U_proofs']) if prior is not None else {}
    seen_s, seen_u = set(), set()
    for key, node in zip(skeys, raw['S_proofs']):
        s, b, values, rule, left, right, e, subset = node
        if rule == 0:
            reason = ('init',)
        elif rule == 1:
            if prior is not None:
                assert key in prior['S_proofs']
                reason = prior['S_proofs'][key]
            else:
                reason = ('certified_seed',)
        elif rule == 2:
            reason = ('mul', skeys[left], skeys[right])
        elif rule == 3:
            reason = ('pbpol', ukeys[left], (e, mask(subset)))
        else:
            raise ValueError(f'Unknown S rule {rule}')
        assert key not in seen_s
        seen_s.add(key)
        sp.setdefault(key, reason)
    for key, node in zip(ukeys, raw['U_proofs']):
        s, b, inner, rule, left, right, premises = node
        if rule == 0:
            reason = ('init',)
        elif rule == 1:
            if prior is not None:
                assert key in prior['U_proofs']
                reason = prior['U_proofs'][key]
            else:
                reason = ('certified_inner_seed',)
        elif rule == 2:
            reason = ('mul', ukeys[left], ukeys[right])
        elif rule == 3:
            assert all(skeys[i][1] == b for i in premises)
            middle = frozenset((skeys[i][0], skeys[i][2]) for i in premises)
            reason = ('nested', ukeys[left], middle)
        else:
            raise ValueError(f'Unknown U rule {rule}')
        assert key not in seen_u
        seen_u.add(key)
        up.setdefault(key, reason)
    S, U = defaultdict(set), defaultdict(set)
    active_s = list(raw['S_active'])
    if raw['found_root'] >= 0:
        active_s.append(raw['found_root'])
    for i in active_s:
        s, b, f = skeys[i]
        S[s, b].add(f)
    for i in raw['U_active']:
        s, b, f = ukeys[i]
        U[s, b].add(f)
    pairs = {(s, t) for (s, b), row in S.items()
             for f in row for t in range(raw['n']) if f >> t & 1}
    return {'pairs': pairs, 'S': dict(S), 'U': dict(U),
            'S_proofs': sp, 'U_proofs': up,
            'stable': raw['complete'], 'subset_exhaustive': raw['subset_exhaustive'],
            'S_size': sum(map(len, S.values())), 'U_size': sum(map(len, U.values())),
            'rounds': raw['rounds'], 'nested_power_steps': raw['nested_power_steps']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('result_json', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--upper-only', action='store_true')
    parser.add_argument('--positive-only', action='store_true')
    parser.add_argument('--prior', type=Path,
                        help='Splice resumed S/U seeds into this preceding proof pickle')
    parser.add_argument('--generator-products', action='store_true',
                        help='Check products with trivial points by induction on original letters')
    args = parser.parse_args()
    if args.upper_only and args.positive_only:
        parser.error('Choose at most one verification scope')
    data = pickle.load(args.input.open('rb'))
    data = data.get('input', data)
    raw = json.loads(args.result_json.read_text())
    assert raw['n'] == len(data['table'])
    prior = pickle.load(args.prior.open('rb')) if args.prior else None
    result = convert(raw, prior)
    sys.setrecursionlimit(30000)
    report = {}
    if not args.upper_only:
        assert not any(reason[0].startswith('certified') for kind in ('S_proofs','U_proofs')
                       for reason in result[kind].values()), \
            'Seeded positive verification needs a separate seed certificate.'
        report['positive'] = verify_positive(data['table'], set(data['content_states']), result)
    if raw['complete'] and raw['subset_exhaustive'] and not args.positive_only:
        assert raw['found_root'] < 0
        report['upper'] = verify_upper(data['table'], data['generator_indices'], result,
                                       use_generators=args.generator_products)
    if raw['found_root'] >= 0:
        assert tuple(raw['found']) in result['pairs']
        report['found_pair'] = raw['found']
    report['complete_and_exhaustive'] = raw['complete'] and raw['subset_exhaustive']
    pickle.dump(result, args.output.with_suffix('.pkl').open('wb'))
    args.output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

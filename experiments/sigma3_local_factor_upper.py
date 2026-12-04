#!/usr/bin/env python3
"""Projected Pi_2 upper bounds from forbidden factors and boundary words.

For x in E, L_k(x) contains exactly its words of length < k-1 and the
longer words whose (k-1)-prefix, (k-1)-suffix and k-factors can occur in
some word evaluating to x.  This language contains the entire x-fiber
and belongs to Pi_2: forbidden fixed factors are Pi_2, and fixed prefix,
suffix and bounded-length conditions belong to Delta_2.  Consequently
P_E(x) is contained in the projected image of L_k(x).

Occurrence tests use reverse reachability in the left/right Cayley
graphs.  This is an upper bound only, not a positive pair oracle.
"""
import argparse
from collections import deque
from itertools import product
import json
from pathlib import Path
import pickle
import time

from full_expansion_sigma1 import Expansion


def ancestors(x, reverse):
    seen = {x}
    queue = deque([x])
    while queue:
        for z in reverse[queue.popleft()]:
            if z not in seen:
                seen.add(z)
                queue.append(z)
    return seen


def factor_image(x, k, table, source, generators, right, reverse_right,
                 reverse_left, reverse_both, word_values):
    """Return image mask plus a finite, independently reproducible recipe."""
    alphabet = len(generators)
    root_generators = [source[g][0] for g in generators]
    can_prefix = ancestors(x, reverse_right)
    can_suffix = ancestors(x, reverse_left)
    can_factor = ancestors(x, reverse_both)
    prefixes = [w for w, z in word_values[k-1] if z in can_prefix]
    suffixes = {w for w, z in word_values[k-1] if z in can_suffix}
    factors = {w for w, z in word_values[k] if z in can_factor}
    # Short accepted words all evaluate to x, hence have the same image.
    short_exists = any(z == x for length in range(k-1)
                       for w, z in word_values[length])
    image = (1 << source[x][0]) if short_exists else 0
    transitions = {}
    for w in factors:
        transitions.setdefault(w[:-1], []).append((w[-1], w[1:]))
    seen = set()
    queue = deque()
    for w in prefixes:
        m = 0
        for a in w:
            m = table[m][root_generators[a]]
        state = (m, w)
        if state not in seen:
            seen.add(state)
            queue.append(state)
    while queue:
        m, tail = queue.popleft()
        if tail in suffixes:
            image |= 1 << m
        for a, next_tail in transitions.get(tail, ()):
            state = (table[m][root_generators[a]], next_tail)
            if state not in seen:
                seen.add(state)
                queue.append(state)
    return image, {'source': x, 'length': k, 'prefixes': len(prefixes),
                   'suffixes': len(suffixes), 'factors': len(factors),
                   'automaton_product_states': len(seen),
                   'short_exists': short_exists,
                   'allowed_prefixes': prefixes,
                   'allowed_suffixes': sorted(suffixes),
                   'allowed_factors': sorted(factors),
                   'short_words': [w for length in range(k-1)
                                   for w, z in word_values[length] if z == x],
                   'image': image}


def refine(data, generator_indices, upper=None, lengths=(2, 3), strong=False):
    started = time.monotonic()
    table = data['input']['table']
    source = data['source_oracle']['elements']
    target = data['elements']
    ex = Expansion(table)
    index = {x: i for i, x in enumerate(source)}
    gens = [source[i] for i in generator_indices]
    right = [[index[ex.multiply(x, g)] for g in gens] for x in source]
    left = [[index[ex.multiply(g, x)] for g in gens] for x in source]
    rev_r, rev_l = [[[] for x in source] for _ in range(2)]
    for x in range(len(source)):
        for y in set(right[x]):
            rev_r[y].append(x)
        for y in set(left[x]):
            rev_l[y].append(x)
    rev_b = [list(set(r) | set(l)) for r, l in zip(rev_r, rev_l)]
    if upper is None:
        base = [0] * len(table)
        for r, s in data['input']['sigma2_pairs']:
            base[s] |= 1 << r
        upper = [base[s] for s, f in source]
    else:
        upper = list(upper)
    maxima = {}
    for s, f in ex.maximal(target):
        maxima.setdefault(s, []).append(f)
    idempotents = [i for i, (s, f) in enumerate(source)
                   if table[s][s] == s and ex.product(f, f) == f]
    powers = {}
    if strong:
        for i, x in enumerate(source):
            p, seen = x, set()
            while ex.multiply(p, p) != p:
                assert p not in seen, ('no idempotent power', i)
                seen.add(p)
                p = ex.multiply(p, x)
            powers[i] = p

    def uncertain():
        bad = []
        for i in (range(len(source)) if strong else idempotents):
            s, f = powers[i] if strong else source[i]
            new = f | ex.product(ex.product(f, upper[i]), f)
            if not any(new & ~g == 0 for g in maxima[s]):
                bad.append(i)
        return bad

    pending = uncertain()
    initial = pending[:]
    values = [[((), 0)]]
    for length in range(1, max(lengths)+1):
        values.append([(w+(a,), right[z][a]) for w, z in values[-1]
                       for a in range(len(gens))])
    records = []
    print(json.dumps({'source': len(source), 'target': len(target),
                      'initial_uncertain': len(pending)}), flush=True)
    for k in lengths:
        for i in pending:
            mask, record = factor_image(i, k, table, source, generator_indices,
                                       right, rev_r, rev_l, rev_b, values)
            removed = upper[i] & ~mask
            upper[i] &= mask
            record['removed'] = ex.members(removed)
            records.append(record)
        pending = uncertain()
        print(json.dumps({'length': k, 'remaining': len(pending),
                          'removed': sum(len(r['removed']) for r in records
                                         if r['length'] == k),
                          'seconds': round(time.monotonic()-started, 3)}), flush=True)
        if not pending:
            break
    return {'input': data, 'generator_indices': generator_indices,
            'upper_rows': upper, 'initial_uncertain': initial,
            'uncertain': pending, 'factor_certificates': records,
            'strong': strong,
            'seconds': time.monotonic()-started}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('table_input', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--prior-upper', type=Path)
    parser.add_argument('--lengths', nargs='+', type=int, default=[2, 3])
    parser.add_argument('--strong', action='store_true')
    args = parser.parse_args()
    assert all(k >= 2 for k in args.lengths)
    data = pickle.load(args.input.open('rb'))
    with args.table_input.open() as stream:
        n, count = map(int, stream.readline().split())
        gs = list(map(int, stream.readline().split()))
    assert n == len(data['source_oracle']['elements']) and len(gs) == count
    prior = pickle.load(args.prior_upper.open('rb')) if args.prior_upper else None
    result = refine(data, gs, prior['upper_rows'] if prior else None,
                    args.lengths, args.strong)
    with args.output.open('wb') as stream:
        pickle.dump(result, stream)
    print(json.dumps({'finished': True, 'remaining': len(result['uncertain']),
                      'seconds': result['seconds']}), flush=True)

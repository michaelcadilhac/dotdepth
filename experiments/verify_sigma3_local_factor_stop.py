#!/usr/bin/env python3
"""Independent DFA check of a local Pi_2 stopping certificate.

No expansion-search or factor-bound implementation is imported. The
base Sigma_2 relation is an explicit prerequisite, checked separately.
Language containment is checked on E x DFA, without ideal computations.
"""
import argparse
from collections import deque
from functools import lru_cache
import json
from pathlib import Path
import pickle
import time


def verify(data, check_first=True, target_bound=False):
    started = time.monotonic()
    inp = data['input']['input']
    table = inp['table']
    source = data['input']['source_oracle']['elements']
    n = len(table)
    index = {x: i for i, x in enumerate(source)}
    generators = [source[i] for i in data['generator_indices']]
    assert source[0] == (0, 1)

    @lru_cache(None)
    def members(mask):
        return tuple(i for i in range(n) if mask >> i & 1)

    @lru_cache(maxsize=200000)
    def set_product(a, b):
        value = 0
        for s in members(a):
            for t in members(b):
                value |= 1 << table[s][t]
        return value

    def multiply(x, y):
        return table[x[0]][y[0]], set_product(x[1], y[1])

    # Check the transformation table, identity and aperiodicity of the input.
    transformations = inp['elements']
    positions = {tuple(t): i for i, t in enumerate(transformations)}
    for s, a in enumerate(transformations):
        assert table[0][s] == table[s][0] == s
        for t, b in enumerate(transformations):
            c = tuple(-1 if u < 0 else b[u] for u in a)
            assert table[s][t] == positions[c], ('input product', s, t)
    max_index = 0
    for s in range(n):
        power, seen, exponent = s, set(), 1
        while table[power][s] != power:
            assert power not in seen, ('input not aperiodic', s)
            seen.add(power)
            power = table[power][s]
            exponent += 1
        max_index = max(max_index, exponent)

    # The source is exactly the first expansion of the supplied base pairs.
    base = [0] * n
    for r, s in inp['sigma2_pairs']:
        base[s] |= 1 << r
    initial_updates = []
    for s in range(n):
        rating = 1 << s
        if table[s][s] == s:
            rating |= set_product(set_product(rating, base[s]), rating)
        initial_updates.append((s, rating))
    if check_first:
        assert all(x in index for x in initial_updates)
        assert all(g in initial_updates for g in generators)
    right = [[index[multiply(x, g)] for g in generators] for x in source]
    reachable, queue = {0}, deque([0])
    while queue:
        for y in right[queue.popleft()]:
            if y not in reachable:
                reachable.add(y)
                queue.append(y)
    assert len(reachable) == len(source)

    upper = [base[s] for s, f in source]
    language_states = 0
    for certificate in data['factor_certificates']:
        x, k = certificate['source'], certificate['length']
        prefixes = set(map(tuple, certificate['allowed_prefixes']))
        suffixes = set(map(tuple, certificate['allowed_suffixes']))
        factors = set(map(tuple, certificate['allowed_factors']))
        short = set(map(tuple, certificate['short_words']))
        assert all(len(w) == k-1 for w in prefixes | suffixes)
        assert all(len(w) == k for w in factors)
        assert all(len(w) < k-1 for w in short)

        def step(q, a):
            if q is None:
                return None
            w = q + (a,)
            if len(w) < k-1:
                return w
            if len(w) == k-1:
                return w if w in prefixes else None
            return w[1:] if w in factors else None

        def accept(q):
            if q is None:
                return False
            return q in (short if len(q) < k-1 else suffixes)

        seen, pending = {(0, ())}, deque([(0, ())])
        image = 0
        while pending:
            s, q = pending.popleft()
            accepted = accept(q)
            assert s != x or accepted, ('fiber not contained', x, s, q)
            if accepted:
                image |= 1 << source[s][0]
            for a, t in enumerate(right[s]):
                state = (t, step(q, a))
                if state not in seen:
                    seen.add(state)
                    pending.append(state)
        assert image == certificate['image'], ('language image', x)
        upper[x] &= image
        language_states += len(seen)
    assert upper == data['upper_rows']

    maximal_rows = {}
    target = data['input']['elements'] if target_bound else source
    for s, f in target:
        row = maximal_rows.setdefault(s, [])
        if any(f & ~g == 0 for g in row):
            continue
        row[:] = [g for g in row if g & ~f != 0]
        row.append(f)
    full_idempotents = 0
    strong = data.get('strong', False)
    for i, (s, f) in enumerate(source):
        if strong:
            power, seen = (s, f), set()
            while multiply(power, power) != power:
                assert power not in seen
                seen.add(power)
                power = multiply(power, (s, f))
            e, g = power
            update = g | set_product(set_product(g, upper[i]), g)
            assert any(update & ~h == 0 for h in maximal_rows[e]), ('strong update', i)
        elif table[s][s] == s and set_product(f, f) == f:
            full_idempotents += 1
            update = f | set_product(set_product(f, upper[i]), f)
            assert any(update & ~g == 0 for g in maximal_rows[s]), ('update', i)
    graph = {(s, t) for s, f in source for t in members(f)}
    target_graph = {(s, t) for s, f in target for t in members(f)}
    # Every old element is below its update. Every updated generator is
    # in down(source), a submonoid. Thus the next downward closure equals
    # down(source), establishing the actual maximal-set stopping test.
    scope = ('all stronger ratings are dominated; downward closure is closed under its own full-idempotent update'
             if strong else 'all ordinary source updates are dominated by the target'
             if target_bound else 'modified algorithm stops after second update'
             if check_first else 'all ordinary updates are dominated by source')
    return {'verified': True, 'scope': scope,
            'input_size': n, 'input_aperiodicity_index': max_index,
            'source_size': len(source), 'generators': len(generators),
            'target_size': len(target),
            'maximal_count': sum(map(len, maximal_rows.values())),
            'source_pair_count': len(graph),
            'target_pair_count': len(target_graph),
            'returned_pair_count': len(target_graph),
            'full_idempotent_updates_checked': full_idempotents,
            'strong_updates_checked': len(source) if strong else 0,
            'local_languages': len(data['factor_certificates']),
            'DFA_product_states_checked': language_states,
            'base_prerequisite': 'supplied exact Sigma_2 relation, separately certified',
            'seconds': time.monotonic()-started}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--arbitrary-source', action='store_true',
                        help='Do not require the source to equal the first expansion')
    parser.add_argument('--target-bound', action='store_true',
                        help='Check domination by the supplied target, not the source')
    args = parser.parse_args()
    data = pickle.load(args.certificate.open('rb'))
    result = verify(data, not args.arbitrary_source, args.target_bound)
    text = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')

#!/usr/bin/env python3
"""Check every stored positive PBPol(AT) derivation independently of the search.

This verifies a LOWER bound only. It checks ordinary products and explicit
downward containment, including the multiplication proofs used to justify
hidden idempotent powers. It does not import sigma3_saturation.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import json
import pickle
import sys


def verify(table, states, result):
    n = len(table)
    assert all(table[0][s] == table[s][0] == s for s in range(n))
    content_images = defaultdict(int)
    for s, b in states:
        content_images[b] |= 1 << s

    @lru_cache(None)
    def members(mask):
        values = []
        while mask:
            bit = mask & -mask
            values.append(bit.bit_length() - 1)
            mask ^= bit
        return tuple(values)

    @lru_cache(maxsize=100000)
    def product(left, right):
        out = 0
        for s in members(left):
            for t in members(right):
                out |= 1 << table[s][t]
        return out

    def included(left, right):
        return left & ~right == 0

    def inner_included(left, right):
        rows = defaultdict(list)
        for s, f in right:
            rows[s].append(f)
        return all(any(included(f, g) for g in rows[s]) for s, f in left)

    @lru_cache(maxsize=2000)
    def inner_product(left, right):
        return frozenset((table[s][t], product(f, g))
                         for s, f in left for t, g in right)

    proofs = {'S': result['S_proofs'], 'U': result['U_proofs']}
    visited = set()
    visiting = set()
    counts = Counter()

    def visit(kind, key):
        node = kind, key
        if node in visited:
            return
        if node in visiting:
            raise ValueError('Cyclic derivation')
        visiting.add(node)
        s, b, f = key
        assert (s, b) in states
        if kind == 'S':
            assert included(f, content_images[b])
        else:
            assert all((t, b) in states and included(g, content_images[b])
                       for t, g in f)
        reason = proofs[kind][key]
        rule = reason[0]
        if rule == 'init':
            assert len(reason) == 1
            valid = (included(f, 1 << s) if kind == 'S' else
                     inner_included(f, {(s, 1 << s)}))
        elif rule == 'mul':
            left, right = reason[1:]
            visit(kind, left)
            visit(kind, right)
            a, c, g = left
            d, e, h = right
            assert s == table[a][d] and b == c | e
            valid = (included(f, product(g, h)) if kind == 'S' else
                     inner_included(f, inner_product(g, h)))
        elif rule == 'pbpol':
            assert kind == 'S'
            parent, (e, g) = reason[1:]
            visit('U', parent)
            r, c, inner = parent
            assert b == c and e == s and table[e][e] == e
            assert product(g, g) == g
            assert inner_included({(e, g)}, inner)
            valid = included(f, product(product(g, (1 << r) | 1), g))
        elif rule == 'nested':
            assert kind == 'U'
            parent, middle = reason[1:]
            visit('U', parent)
            r, c, inner = parent
            assert r == s and c == b and table[s][s] == s
            square = inner_product(inner, inner)
            assert inner_included(inner, square)
            assert inner_included(square, inner)
            for t, g in middle:
                visit('S', (t, b, g))
            raw = inner_product(inner_product(inner, middle), inner)
            valid = inner_included(f, raw)
        else:
            raise ValueError(f'Unknown rule: {rule}')
        if not valid:
            raise ValueError(f'Invalid conclusion for {kind}/{rule}')
        visiting.remove(node)
        visited.add(node)
        counts[f'{kind}/{rule}'] += 1

    for kind in ('S', 'U'):
        for key in proofs[kind]:
            visit(kind, key)
        for (s, b), row in result[kind].items():
            for f in row:
                visit(kind, (s, b, f))
    derived_pairs = {(s, t) for (s, _), row in result['S'].items()
                     for f in row for t in members(f)}
    assert derived_pairs == result['pairs']
    return {
        'verified': True, 'scope': 'positive derivations only',
        'monoid_size': n, 'pairs': len(derived_pairs),
        'derivation_nodes': len(visited), 'rules': dict(sorted(counts.items())),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input_pickle')
    parser.add_argument('saturation_pickle')
    args = parser.parse_args()
    with open(args.input_pickle, 'rb') as stream:
        data = pickle.load(stream)
    data = data.get('input', data)
    with open(args.saturation_pickle, 'rb') as stream:
        result = pickle.load(stream)
    sys.setrecursionlimit(20000)
    print(json.dumps(verify(data['table'], set(data['content_states']), result),
                     indent=2))

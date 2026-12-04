#!/usr/bin/env python3
"""Independently check a finite PBPol(AT) saturation upper certificate.

No search code is imported. Every closure condition is checked, including
idempotent inner subsets hidden by maximal-rating representations. A passed
certificate bounds ALL Sigma_3 pairs from above; leastness is not required.
"""
import argparse
from collections import defaultdict, deque
from functools import lru_cache
import json
import pickle


def verify(table, generators, result, use_generators=False, product_checker=None,
           use_subset_majorants=False):
    n = len(table)
    assert all(table[0][s] == table[s][0] == s for s in range(n))
    states = {(0, 0)}
    pending = deque(states)
    content = defaultdict(int)
    while pending:
        s, b = pending.popleft()
        content[b] |= 1 << s
        for a, g in enumerate(generators):
            nxt = table[s][g], b | (1 << a)
            if nxt not in states:
                states.add(nxt)
                pending.append(nxt)

    @lru_cache(None)
    def members(f):
        values = []
        while f:
            bit = f & -f
            values.append(bit.bit_length() - 1)
            f ^= bit
        return tuple(values)

    @lru_cache(maxsize=100000)
    def product(f, g):
        out = 0
        for s in members(f):
            for t in members(g):
                out |= 1 << table[s][t]
        return out

    def included(f, g):
        return f & ~g == 0

    @lru_cache(maxsize=10000)
    def inner_rows(g):
        rows = defaultdict(list)
        for s, h in g:
            rows[s].append(h)
        return dict(rows)

    def inner_included(f, g):
        rows = inner_rows(g)
        return all(any(included(h, k) for k in rows.get(s, ())) for s, h in f)

    @lru_cache(maxsize=10000)
    def inner_product(f, g):
        # Canonicalize the downset; this is only a representation change.
        rows = defaultdict(set)
        for s, h in f:
            for t, k in g:
                u, rating = table[s][t], product(h, k)
                if any(included(rating, old) for old in rows[u]):
                    continue
                rows[u] = {old for old in rows[u] if not included(old, rating)}
                rows[u].add(rating)
        return frozenset((s, h) for s, row in rows.items() for h in row)

    upper_s, upper_u = result['S'], result['U']
    assert set(upper_s) <= states and set(upper_u) <= states

    def covered_s(s, b, f):
        return any(included(f, g) for g in upper_s.get((s, b), ()))

    def covered_u(s, b, f):
        return any(inner_included(f, g) for g in upper_u.get((s, b), ()))

    points_s = [(s, b, f) for (s, b), row in upper_s.items() for f in row]
    points_u = [(s, b, f) for (s, b), row in upper_u.items() for f in row]
    assert all(included(f, content[b]) for s, b, f in points_s)
    assert all(all((t, b) in states and included(g, content[b]) for t, g in f)
               for s, b, f in points_u)
    for s, b in states:
        assert covered_s(s, b, 1 << s), ('S initialization', s, b)
        assert covered_u(s, b, frozenset({(s, 1 << s)})), ('U initialization', s, b)

    s_products = u_products = 0
    s_letter_products = u_letter_products = 0
    external_product_report = None
    if product_checker is not None:
        # Execute a separately implemented checker on this exact family.
        # A supplied report or an unchecked flag cannot bypass products.
        from verify_sigma3_upper_products import verify_products
        external_product_report = verify_products(table, generators, result, product_checker)
        s_products = external_product_report['S_products']
        u_products = external_product_report['U_products']
        s_letter_products = external_product_report['S_letter_products']
        u_letter_products = external_product_report['U_letter_products']
        product_points_s, product_points_u = (), ()
    elif use_generators:
        # A trivial point (s,B,{s}) is represented by a word in the original
        # letters with exactly content B. Closure under each letter on both
        # sides therefore covers every product with a trivial factor, using
        # downward containment at intermediate steps. Only products of two
        # nontrivial maximal points remain to be checked directly.
        for s, b, f in points_s:
            for a, g in enumerate(generators):
                c = 1 << a
                assert covered_s(table[s][g], b | c, product(f, 1 << g))
                assert covered_s(table[g][s], b | c, product(1 << g, f))
                s_letter_products += 2
        for s, b, f in points_u:
            for a, g in enumerate(generators):
                c, letter = 1 << a, frozenset({(g, 1 << g)})
                assert covered_u(table[s][g], b | c, inner_product(f, letter))
                assert covered_u(table[g][s], b | c, inner_product(letter, f))
                u_letter_products += 2
        product_points_s = [(s, b, f) for s, b, f in points_s if f != 1 << s]
        product_points_u = [(s, b, f) for s, b, f in points_u
                            if f != frozenset({(s, 1 << s)})]
    else:
        product_points_s, product_points_u = points_s, points_u
    for s, b, f in product_points_s:
        for t, c, g in product_points_s:
            assert covered_s(table[s][t], b | c, product(f, g)), ('S product', s, b, t, c)
            s_products += 1
    for s, b, f in product_points_u:
        for t, c, g in product_points_u:
            assert covered_u(table[s][t], b | c, inner_product(f, g)), ('U product', s, b, t, c)
            u_products += 1

    @lru_cache(maxsize=100000)
    def all_subsets_covered(r, b, e, rating):
        # If F=FF lies in K, it also lies in K intersect KK. After pruning,
        # every PBPol conclusion F union FrF is below one tested majorant.
        k = rating
        while k:
            reduced = k & product(k, k)
            if reduced == k:
                break
            k = reduced
        return not k or covered_s(e, b, k | product(product(k, 1 << r), k))

    subsets_checked = nested_checked = majorants_checked = 0
    for r, b, inner in points_u:
        for e, rating in inner:
            if table[e][e] != e:
                continue
            if use_subset_majorants and all_subsets_covered(r, b, e, rating):
                majorants_checked += 1
                continue
            f = rating
            while f:
                if product(f, f) == f:
                    target = product(product(f, (1 << r) | 1), f)
                    assert covered_s(e, b, target), ('PBPol', r, b, e, f)
                    subsets_checked += 1
                f = (f - 1) & rating
        if table[r][r] != r:
            continue
        power = inner
        seen = set()
        while inner_product(power, power) != power:
            assert power not in seen, 'No idempotent power'
            seen.add(power)
            power = inner_product(power, inner)
        # Every idempotent downset below inner lies below this power.
        middle = frozenset((s, f) for s, c, f in points_s if c == b)
        target = inner_product(inner_product(power, middle), power)
        assert covered_u(r, b, target), ('Nested Pol', r, b)
        nested_checked += 1

    pairs = {(s, t) for s, b, f in points_s for t in members(f)}
    assert pairs == result['pairs']
    return {'verified': True, 'scope': 'all Sigma_3 pairs are in this upper bound',
            'monoid_size': n, 'upper_pair_count': len(pairs),
            'content_states': len(states), 'S_ratings': len(points_s),
            'U_ratings': len(points_u), 'S_products': s_products,
            'U_products': u_products, 'generator_product_reduction': use_generators or product_checker is not None,
            'S_letter_products': s_letter_products, 'U_letter_products': u_letter_products,
            'external_product_verification': external_product_report,
            'PBPol_idempotent_subsets': subsets_checked,
            **({'PBPol_inner_points_covered_by_majorant': majorants_checked}
               if use_subset_majorants else {}),
            'nested_idempotent_power_checks': nested_checked}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input_pickle')
    parser.add_argument('upper_pickle')
    args = parser.parse_args()
    with open(args.input_pickle, 'rb') as stream:
        data = pickle.load(stream)
    data = data.get('input', data)
    with open(args.upper_pickle, 'rb') as stream:
        result = pickle.load(stream)
    print(json.dumps(verify(data['table'], data['generator_indices'], result), indent=2))

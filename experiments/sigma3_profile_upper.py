#!/usr/bin/env python3
"""Refine projected Pi_2 upper rows using finite B(Sigma_1) profiles.

Each auxiliary automaton records a scattered-subword test or two bounded
letter counts. Its fibers are Boolean piecewise-testable. A Pi_2 pair
must have witnesses with the same profile, so disjoint reachable profile
sets certify a nonpair. This is only an upper bound, never a pair oracle.
"""
import argparse
from collections import deque
from itertools import combinations, product
import json
import pickle
import time

from full_expansion_sigma1 import Expansion


def refine(data, generator_indices, seconds=120):
    inp = data['input']
    table = inp['table']
    source = data['source_oracle']['elements']
    target = data['elements']
    ex = Expansion(table)
    index = {x: i for i, x in enumerate(source)}
    generators = [source[i] for i in generator_indices]
    transitions = [[index[ex.multiply(x, g)] for g in generators] for x in source]
    alphabet = len(generators)
    base = [0] * len(table)
    for r, s in inp['sigma2_pairs']:
        base[s] |= 1 << r
    upper = [base[s] for s, f in source]
    maximal = ex.maximal(target)
    idempotents = [i for i, (s, f) in enumerate(source)
                   if table[s][s] == s and ex.product(f, f) == f]

    def uncertain():
        result = []
        for i in idempotents:
            s, f = source[i]
            g = f | ex.product(ex.product(f, upper[i]), f)
            if not any(t == s and g & ~h == 0 for t, h in maximal):
                result.append(i)
        return result

    pending = uncertain()
    initial = pending[:]
    print(json.dumps({'source': len(source), 'generators': alphabet,
                      'initial_uncertain_updates': len(pending)}), flush=True)
    profiles = []
    # Try count profiles first, then ordered scattered-subword profiles.
    for a in range(alphabet):
        word = (a, a, a)
        profiles.append(('subword', word))
    profiles.extend(('counts', (a, b)) for a, b in combinations(range(alphabet), 2))
    profiles.extend(('subword', word) for word in product(range(alphabet), repeat=2))
    profiles.extend(('subword', (a, b, a))
                    for a in range(alphabet) for b in range(alphabet) if a != b)
    records = []
    started = time.monotonic()
    for number, (kind, letters) in enumerate(profiles):
        if not pending or time.monotonic() - started > seconds:
            break
        if kind == 'counts':
            states = 9
            a, b = letters
            automaton = [[min(2, q // 3 + (c == a)) * 3
                          + min(2, q % 3 + (c == b))
                          for c in range(alphabet)] for q in range(states)]
        else:
            states = len(letters) + 1
            automaton = [[q + (q < len(letters) and letters[q] == c)
                          for c in range(alphabet)] for q in range(states)]
        reached = bytearray(len(source) * states)
        reached[0] = 1
        queue = deque([0])
        possible = [0] * len(source)
        root_possible = [0] * len(table)
        while queue:
            code = queue.popleft()
            x, q = divmod(code, states)
            possible[x] |= 1 << q
            root_possible[source[x][0]] |= 1 << q
            for a, y in enumerate(transitions[x]):
                nxt = y * states + automaton[q][a]
                if not reached[nxt]:
                    reached[nxt] = 1
                    queue.append(nxt)
        removed = []
        for i in pending:
            for r in ex.members(upper[i]):
                if not possible[i] & root_possible[r]:
                    upper[i] &= ~(1 << r)
                    removed.append((i, r))
        if removed:
            records.append({'kind': kind, 'letters': letters, 'removed': removed})
            pending = uncertain()
            print(json.dumps({'profile': number, 'kind': kind, 'letters': letters,
                              'removed': len(removed), 'uncertain': len(pending)}), flush=True)
    return {'input': data, 'generator_indices': generator_indices,
            'upper_rows': upper, 'initial_uncertain': initial,
            'uncertain': pending, 'profile_certificates': records,
            'profiles_checked': number + 1, 'seconds': time.monotonic() - started}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input')
    parser.add_argument('table_input')
    parser.add_argument('output')
    parser.add_argument('--seconds', type=float, default=120)
    args = parser.parse_args()
    data = pickle.load(open(args.input, 'rb'))
    with open(args.table_input) as stream:
        n, k = map(int, stream.readline().split())
        gs = list(map(int, stream.readline().split()))
    assert n == len(data['source_oracle']['elements']) and len(gs) == k
    result = refine(data, gs, args.seconds)
    pickle.dump(result, open(args.output, 'wb'))
    print(json.dumps({'finished': True, 'remaining': len(result['uncertain']),
                      'profiles_checked': result['profiles_checked'],
                      'seconds': result['seconds']}), flush=True)

#!/usr/bin/env python3
"""Verify positive Sigma_2 pair derivations without running a saturation."""
from collections import Counter, defaultdict, deque
from functools import lru_cache


def verify(table, certificate):
    n = len(table)
    assert certificate['monoid_size'] == n
    generators = certificate['generators']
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
    assert {s for s, b in states} == set(range(n))

    @lru_cache(None)
    def members(f):
        return tuple(s for s in range(n) if f >> s & 1)

    @lru_cache(maxsize=100000)
    def product(f, g):
        out = 0
        for s in members(f):
            for t in members(g):
                out |= 1 << table[s][t]
        return out

    checked = []
    counts = Counter()
    for i, (s, b, values, rule, left, right) in enumerate(certificate['proofs']):
        assert (s, b) in states
        f = sum(1 << t for t in set(values))
        assert f & ~content[b] == 0
        if rule == 0:
            assert left == right == -1 and f == 1 << s
        elif rule == 1:
            assert 0 <= left < i and 0 <= right < i
            u, c, g = checked[left]
            v, d, h = checked[right]
            assert s == table[u][v] and b == c | d
            assert f == product(g, h)
        elif rule == 2:
            assert 0 <= left < i and right == -1
            u, c, g = checked[left]
            assert u == s and c == b and table[s][s] == s
            power = g
            seen = set()
            while product(power, power) != power:
                assert power not in seen, 'No idempotent power'
                seen.add(power)
                power = product(power, g)
            assert f == product(product(power, content[b]), power)
        else:
            raise ValueError('Unknown positive Sigma_2 rule')
        checked.append((s, b, f))
        counts[rule] += 1
    claims = set()
    for s, t, i in certificate['claims']:
        u, b, f = checked[i]
        assert u == s and f >> t & 1
        claims.add((s, t))
    return claims, {'verified': True, 'proof_nodes': len(checked),
                    'claims': sorted(claims), 'rules': dict(sorted(counts.items()))}

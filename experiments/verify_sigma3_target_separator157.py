"""Direct forest/stability upper certificate and positive expansion for M157."""
import argparse
from collections import defaultdict, deque
import gzip
import json
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_projected_sigma2_positive import verify as verify_positive


GENERATORS = (
    (1, 1, -1, 2, 3, 5, 6, 7, 8, 9),
    (-1, 0, -1, -1, 2, -1, 6, 8, 9, -1),
    (5, 6, 7, 8, 9, -1, -1, -1, -1, -1),
    (-1, -1, -1, -1, -1, 0, 1, 2, 3, 4),
)
DFA = (
    (0, 0, 6, 1), (1, 2, 0, 6), (5, 6, 3, 4), (3, 6, 3, 4),
    (5, 6, 3, 4), (5, 5, 5, 5), (6, 6, 6, 6),
)
ACCEPT = {0, 2, 3, 4, 5}


def compose(x, y):
    return tuple(y[t] if t >= 0 else -1 for t in x)


def transforms():
    identity = tuple(range(10))
    elements = [identity]
    index = {identity: 0}
    for x in elements:
        for g in GENERATORS:
            y = compose(x, g)
            if y not in index:
                index[y] = len(elements)
                elements.append(y)
    table = [[index[compose(x, y)] for y in elements] for x in elements]
    assert len(elements) == 157
    return table, [index[g] for g in GENERATORS]


def certify_base(table, gens, ex, proof):
    n = len(table)
    positive = verify_positive(table, gens, list(range(n)), table, proof)
    points = []
    maxima = defaultdict(list)
    for i in proof['maximal_roots']:
        s, b, values = proof['proofs'][i][:3]
        f = sum(1 << t for t in set(values))
        points.append((s, b, f))
        maxima[s, b].append(f)

    def covers(s, b, f):
        return any(f & ~h == 0 for h in maxima[s, b])

    content = defaultdict(int)
    states = [(0, 0)]
    seen = set(states)
    for s, b in states:
        assert covers(s, b, 1 << s)
        content[b] |= 1 << s
        for a, g in enumerate(gens):
            nxt = table[s][g], b | (1 << a)
            if nxt not in seen:
                seen.add(nxt)
                states.append(nxt)

    powers = 0
    for s, b, f in points:
        for t, c, h in points:
            assert covers(table[s][t], b | c, ex.product(f, h))
        if table[s][s] == s:
            power = f
            while ex.product(power, power) != power:
                power = ex.product(power, f)
            assert covers(s, b, ex.product(ex.product(power, content[b]), power))
            powers += 1
    rows = [0] * n
    for s, _, f in points:
        for t in ex.members(f):
            rows[t] |= 1 << s
    return rows, {'positive': positive, 'upper_products': len(points)**2,
                  'upper_idempotent_powers': powers}


def stable_hull(table, rows, ex):
    n = len(table)
    ratings = [1 << x for x in range(n)]
    queue = deque(range(n))
    pending = set(queue)

    def add(x, f):
        if f & ~ratings[x]:
            ratings[x] |= f
            if x not in pending:
                queue.append(x)
                pending.add(x)

    while queue:
        x = queue.popleft()
        pending.remove(x)
        if table[x][x] == x:
            add(x, ex.product(ex.product(ratings[x], rows[x]), ratings[x]))
        for y in range(n):
            add(table[x][y], ex.product(ratings[x], ratings[y]))
            add(table[y][x], ex.product(ratings[y], ratings[x]))
    for x in range(n):
        assert ratings[x] & (1 << x)
        if table[x][x] == x:
            assert ex.product(ex.product(ratings[x], rows[x]), ratings[x]) & ~ratings[x] == 0
        for y in range(n):
            assert ex.product(ratings[x], ratings[y]) & ~ratings[table[x][y]] == 0
    return {(x, t) for x, f in enumerate(ratings) for t in ex.members(f)}


def verify(proof):
    table, gens = transforms()
    n = len(table)
    ex = Expansion(table)
    rows, base = certify_base(table, gens, ex, proof)
    first_generators = []
    for s in range(n):
        f = 1 << s
        if table[s][s] == s:
            f |= ex.product(ex.product(f, rows[s]), f)
        first_generators.append((s, f))
    first, _, _ = ex.generate(first_generators)
    graph = ex.graph(first)
    upper = stable_hull(table, rows, ex)
    assert graph <= upper

    seen = {(0, 0)}
    states = [(0, 0)]
    for x, q in states:
        for a, g in enumerate(gens):
            nxt = table[x][g], DFA[q][a]
            if nxt not in seen:
                seen.add(nxt)
                states.append(nxt)
    accepted = set(range(n)) - {s for s, q in states if q not in ACCEPT}
    rejected = set(range(n)) - {s for s, q in states if q in ACCEPT}
    contexts = []
    for s, t in sorted(upper - graph):
        a, b = next((a, b) for a in range(n) for b in range(n)
                    if table[table[a][s]][b] in accepted
                    and table[table[a][t]][b] in rejected)
        contexts.append([s, t, a, b])
    assert (len(first), len(graph), len(upper), len(contexts)) == (677, 549, 613, 64)
    return {'verified': True, 'method': 'base finite cover, stable hull, explicit separator',
            'base': base, 'first_size': len(first), 'first_graph': len(graph),
            'stable_hull_size': len(upper), 'dfa_product_states': len(states),
            'excluded_by_contexts': len(contexts), 'contexts': contexts}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positive', type=Path)
    args = parser.parse_args()
    with gzip.open(args.positive, 'rt') as source:
        result = verify(json.load(source))
    print(json.dumps(result, indent=2))

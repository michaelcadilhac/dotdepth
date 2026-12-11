#!/usr/bin/env python3
"""Independently check the 211-element Sigma_2 -> Sigma_3 counterexample.

No search modules are imported. The negative certificate is a saturated
UPPER bound on Sigma_2 pointed imprints (Place, Theorem 6.5). Its reversed
elementary pairs all satisfy a product invariant. The positive certificate
is a finite derivation using the sound rules of Theorem 7.11.

Reference: Thomas Place, Separating regular languages with two quantifier
alternations, LMCS 14(4:16), 2018, https://lmcs.episciences.org/4978/pdf.
Sigma_2 and Sigma_3 refer to FO[<], i.e. the Straubing-Therien hierarchy.
"""

import argparse
from collections import Counter, defaultdict, deque
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def compose(left, right):
    """Partial transformations act from left to right; -1 is undefined."""
    return tuple(-1 if state == -1 else right[state] for state in left)


def verify(certificate):
    alphabet = certificate['alphabet']
    generators = [tuple(certificate['generators'][a]) for a in alphabet]
    degree = len(generators[0])
    elements = [tuple(range(degree))]
    indices = {elements[0]: 0}
    words = ['']
    for i, element in enumerate(elements):
        for letter, generator in zip(alphabet, generators):
            product = compose(element, generator)
            if product not in indices:
                indices[product] = len(elements)
                elements.append(product)
                words.append(words[i] + letter)
    n = len(elements)
    require(n == certificate['monoid_size'] == 211, 'Wrong monoid size')
    table = [[indices[compose(x, y)] for y in elements] for x in elements]
    gi = [indices[g] for g in generators]
    omega = [table[x][x] for x in range(n)]
    require(all(table[omega[x]][x] == omega[x] for x in range(n)),
            'The identity x^2 = x^3 fails')
    require(all(all(x < y for x, y in zip(values, values[1:]))
                for values in ([i for i in e if i >= 0] for e in elements)),
            'An element is not an increasing partial injection')

    @lru_cache(None)
    def members(mask):
        result = []
        while mask:
            bit = mask & -mask
            result.append(bit.bit_length() - 1)
            mask ^= bit
        return tuple(result)

    def mask(values):
        result = 0
        for value in values:
            require(isinstance(value, int) and 0 <= value < n, 'Invalid element')
            result |= 1 << value
        return result

    @lru_cache(maxsize=200000)
    def set_product(left, right):
        result = 0
        for x in members(left):
            row = table[x]
            for y in members(right):
                result |= 1 << row[y]
        return result

    def subset(left, right):
        return left & ~right == 0

    def evaluate(word):
        result = 0
        for a in word:
            result = table[result][gi[alphabet.index(a)]]
        return result

    reachable = {(0, 0)}
    pending = deque(reachable)
    content_images = defaultdict(int)
    while pending:
        s, b = pending.popleft()
        content_images[b] |= 1 << s
        for a, g in enumerate(gi):
            state = (table[s][g], b | (1 << a))
            if state not in reachable:
                reachable.add(state)
                pending.append(state)
    print(f'Monoid: {n} elements; x^2 = x^3; {len(reachable)} image/content states.', flush=True)

    # The downward closure of these rows must satisfy ALL upper-bound rules.
    # No assumption of leastness, or correctness of the search, is needed.
    upper = {}
    for s, b, ratings in certificate['sigma2_upper_ratings']:
        require((s, b) in reachable and (s, b) not in upper, 'Invalid upper row')
        upper[s, b] = tuple(mask(f) for f in ratings)
        require(all(subset(f, content_images[b]) for f in upper[s, b]),
                'Upper rating has incompatible content')

    def covered(s, b, f):
        return any(subset(f, g) for g in upper.get((s, b), ()))

    require(all(covered(s, b, 1 << s) for s, b in reachable),
            'Upper certificate omits a trivial pointed imprint')
    maximal = [(s, b, f) for (s, b), row in upper.items() for f in row]
    for s, b, f in maximal:
        for t, c, g in maximal:
            require(covered(table[s][t], b | c, set_product(f, g)),
                    f'Upper certificate not closed under product at {(s,b,t,c)}')

    # If G is an idempotent subset of F, then G = G^k is contained in F^k.
    # Checking F^omega B F^omega therefore covers EVERY idempotent subset,
    # including those hidden by the maximal-rating representation.
    omega_checks = 0
    for e, b, f in maximal:
        if table[e][e] != e:
            continue
        power = f
        seen = set()
        while set_product(power, power) != power:
            require(power not in seen, 'No idempotent power found')
            seen.add(power)
            power = set_product(power, f)
        require(covered(e, b, set_product(set_product(power, content_images[b]), power)),
                f'Upper certificate not closed under Pol(AT) at {(e,b)}')
        omega_checks += 1
    pair_upper = {(s, t) for s, b, f in maximal for t in members(f)}
    require(len(pair_upper) == certificate['reported_sigma2_pairs'], 'Upper pair count changed')
    print(f'Sigma_2 upper bound: {len(maximal)} maximal ratings, {len(pair_upper)} pairs; '
          f'all products and {omega_checks} idempotent-power checks passed.', flush=True)

    high = set(certificate['invariant_high_states'])
    low = set(range(degree)) - high
    require(all(g[r] == -1 or g[r] in low for g in generators for r in low),
            'The complement of H is not invariant')

    def invariant(s, t):
        return all(elements[s][r] not in high or
                   elements[t][r] in (-1, elements[s][r]) for r in high)

    seeds = {(x, x) for x in range(n)}
    # (y,x) is a Sigma_2-pair, equivalently (x,y) is a Pi_2-pair.
    for y, x in pair_upper:
        e = omega[x]
        seeds.add((e, table[table[e][y]][e]))
    require(all(invariant(s, t) for s, t in seeds), 'An elementary seed violates the invariant')
    closure = {(0, 0)}
    pending = deque(closure)
    while pending:
        s, t = pending.popleft()
        for u, v in seeds:
            pair = table[s][u], table[t][v]
            if pair not in closure:
                closure.add(pair)
                pending.append(pair)
    require(len(closure) == certificate['reported_trivial_sigma3_pairs'], 'Closure count changed')
    require(all(invariant(s, t) for s, t in closure), 'A product violates the invariant')
    missing = tuple(evaluate(w) for w in certificate['missing_pair_words'])
    require(missing not in closure and not invariant(*missing), 'Missing pair is not excluded')
    print(f'Negative certificate: {len(seeds)} distinct seeds, {len(closure)} closure pairs; '
          f'{missing} excluded by the invariant.', flush=True)

    # Inner ratings denote downward-closed subsets of N x P(N).
    # Use raw products and explicit containment, not search canonicalization.
    def inner(raw):
        return frozenset((s, mask(f)) for s, f in raw)

    def inner_le(left, right):
        rows = defaultdict(list)
        for s, f in right:
            rows[s].append(f)
        return all(any(subset(f, g) for g in rows[s]) for s, f in left)

    @lru_cache(maxsize=5000)
    def inner_product(left, right):
        return frozenset((table[s][t], set_product(f, g))
                         for s, f in left for t, g in right)

    steps = []
    rule_counts = Counter()
    for i, raw in enumerate(certificate['sigma3_derivation']):
        kind, s, b, rule = (raw[k] for k in ('kind', 'source', 'content', 'rule'))
        require(kind in ('S', 'U') and (s, b) in reachable, f'Bad step {i}')
        rating = mask(raw['rating']) if kind == 'S' else inner(raw['rating'])
        if kind == 'S':
            require(subset(rating, content_images[b]), f'Content mismatch at {i}')
        else:
            require(all((t, b) in reachable and subset(f, content_images[b]) for t, f in rating),
                    f'Inner content mismatch at {i}')
        ids = raw.get('parents', [])
        require(all(isinstance(j, int) and 0 <= j < i for j in ids), f'Forward parent at {i}')
        parents = [steps[j] for j in ids]
        if rule == 'init':
            require(not parents, f'Initial step {i} has parents')
            valid = (subset(rating, 1 << s) if kind == 'S' else
                     inner_le(rating, {(s, 1 << s)}))
        elif rule == 'mul':
            require(len(parents) == 2, f'Product arity at {i}')
            (ka, a, ba, fa), (kb, c, bc, fc) = parents
            require(ka == kb == kind and s == table[a][c] and b == ba | bc,
                    f'Product indices mismatch at {i}')
            valid = (subset(rating, set_product(fa, fc)) if kind == 'S' else
                     inner_le(rating, inner_product(fa, fc)))
        elif rule == 'pbpol':
            require(kind == 'S' and len(parents) == 1, f'PBPol arity at {i}')
            pk, r, pb, parent = parents[0]
            f = mask(raw['idempotent_rating'])
            require(pk == 'U' and pb == b and table[s][s] == s and set_product(f, f) == f,
                    f'PBPol idempotence mismatch at {i}')
            require(inner_le({(s, f)}, parent), f'PBPol premise missing at {i}')
            valid = subset(rating, set_product(set_product(f, (1 << r) | 1), f))
        elif rule == 'nested':
            require(kind == 'U' and len(parents) == 1, f'Nested arity at {i}')
            pk, r, pb, parent = parents[0]
            require(pk == 'U' and r == s and pb == b and table[s][s] == s,
                    f'Nested indices mismatch at {i}')
            square = inner_product(parent, parent)
            require(inner_le(parent, square) and inner_le(square, parent),
                    f'Nested inner idempotence mismatch at {i}')
            middle = []
            for j in raw['middle']:
                require(isinstance(j, int) and 0 <= j < i, f'Forward middle at {i}')
                mk, ms, mb, mf = steps[j]
                require(mk == 'S' and mb == b, f'Nested middle content mismatch at {i}')
                middle.append((ms, mf))
            valid = inner_le(rating, inner_product(inner_product(parent, frozenset(middle)), parent))
        else:
            raise ValueError(f'Unknown rule at {i}: {rule}')
        require(valid, f'Invalid conclusion at step {i}')
        steps.append((kind, s, b, rating))
        rule_counts[f'{kind}/{rule}'] += 1

    final_id = certificate['final_step']
    require(0 <= final_id < len(steps), 'Invalid terminal step')
    kind, s, b, rating = steps[final_id]
    source, target = certificate['derived_pair']
    require(kind == 'S' and s == source and target in members(rating), 'Terminal pair missing')
    left, right = (evaluate(certificate[k]) for k in ('left_context', 'right_context'))
    transported = tuple(table[table[left][x]][right] for x in (source, target))
    require(transported == missing, 'Contexts do not give the missing pair')
    print(f'Positive certificate: all {len(steps)} steps passed; '
          f'{(source,target)} transported to {missing}.', flush=True)
    return {
        'verified': True,
        'monoid_size': n,
        'identity': 'x^2 = x^3',
        'sigma2_pair_upper_bound_size': len(pair_upper),
        'trivial_closure_upper_bound_size': len(closure),
        'sigma2_maximal_ratings': len(maximal),
        'derivation_steps': len(steps),
        'derivation_rule_counts': dict(sorted(rule_counts.items())),
        'missing_pair_indices': missing,
        'missing_pair_words': certificate['missing_pair_words'],
        'missing_pair_transformations': [elements[x] for x in missing],
        'conclusion': 'A genuine Sigma_3 pair is outside the trivial closure from reversed Sigma_2 pairs.',
    }


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', nargs='?', type=Path,
                        default=root / 'proof-search/sigma2-incompleteness-certificate.json')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    data = args.certificate.read_bytes()
    report = verify(json.loads(data))
    report['certificate_sha256'] = hashlib.sha256(data).hexdigest()
    report['elapsed_seconds'] = round(time.monotonic() - start, 3)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

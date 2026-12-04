#!/usr/bin/env python3
"""Execute Algorithm 1, not just the elementary-pair/product computation.

Default: Sigma_1 -> Sigma_2, hence V=Pi_1 in Algorithm 1 itself.
Pi_1-pairs are reversals of Sigma_1-pairs. Sigma_1-pairs are the images
of pairs of finite words ordered by scattered subword. We compute exactly
the projections needed by the algorithm, using a finite reachability graph.

The printed pseudocode updates ALL elements with idempotent first component.
The 'definition' variant instead follows the preceding mathematical definition:
update maximal elements that are idempotent as elements of M x P(M).
These distinctions are intentional and are reported in the output.
"""

from collections import defaultdict, deque
from functools import lru_cache
import argparse
import json
from pathlib import Path
import time

from trivial_pairs_corrected import monoid, contents
from trivial_pairs_incompleteness import GENERATORS
from sigma2_tightness_search import sigma2_pairs


class Expansion:
    def __init__(self, table, cap=20000):
        self.table = table
        self.n = len(table)
        self.cap = cap

    @lru_cache(None)
    def members(self, mask):
        result = []
        while mask:
            bit = mask & -mask
            result.append(bit.bit_length() - 1)
            mask ^= bit
        return tuple(result)

    @lru_cache(maxsize=200000)
    def product(self, f, g):
        result = 0
        for x in self.members(f):
            row = self.table[x]
            for y in self.members(g):
                result |= 1 << row[y]
        return result

    def multiply(self, left, right):
        s, f = left
        t, g = right
        return self.table[s][t], self.product(f, g)

    def generate(self, generators):
        generators = sorted(set(generators))
        # Add generators greedily; close under left and right multiplication
        # whenever one is added. This gives a smaller generating alphabet.
        known = set()
        chosen = []
        for generator in generators:
            if generator in known:
                continue
            chosen.append(generator)
            pending = deque([generator])
            known.add(generator)
            # Old elements can now be followed or preceded by the new letter.
            for x in tuple(known):
                for value in (self.multiply(x, generator), self.multiply(generator, x)):
                    if value not in known:
                        known.add(value)
                        pending.append(value)
            while pending:
                x = pending.popleft()
                for g in chosen:
                    for value in (self.multiply(x, g), self.multiply(g, x)):
                        if value not in known:
                            known.add(value)
                            pending.append(value)
                if len(known) > self.cap:
                    raise OverflowError(f'expansion exceeds {self.cap} elements')
        # Use an existing local identity if there is one, as required by M_i^1.
        identity = None
        for candidate in sorted(x for x in known if x[0] == 0):
            if all(self.multiply(candidate, x) == x == self.multiply(x, candidate)
                   for x in known):
                identity = candidate
                break
        if identity is None:
            identity = (0, 1)
            known.add(identity)
        elements = [identity] + sorted(known - {identity})
        index = {x: i for i, x in enumerate(elements)}
        # The identity is accessible through the empty word.
        chosen = [g for g in chosen if g != identity]
        transitions = [[index[self.multiply(x, g)] for g in chosen] for x in elements]
        return elements, chosen, transitions

    def projected_base_pairs(self, elements, generators, transitions, base):
        """For x in Exp, return {pi_left(y): (x,y) is a base-pair}."""
        rows = [0] * len(elements)
        rows[0] = 1  # The empty word at both ends.
        pending = deque([0])
        queued = {0}
        while pending:
            x = pending.popleft()
            queued.remove(x)
            values = rows[x]
            for i, (m, _) in enumerate(generators):
                matched = self.product(values, 1 << m)
                next_x = transitions[x][i]
                successors = ([(next_x, values | matched)] if base == 'pi1' else
                              [(next_x, matched), (x, matched)])
                for y, additions in successors:
                    new = additions & ~rows[y]
                    if new:
                        rows[y] |= new
                        if y not in queued:
                            queued.add(y)
                            pending.append(y)
        return rows

    @staticmethod
    def maximal(elements):
        rows = defaultdict(list)
        for s, f in elements:
            rows[s].append(f)
        return frozenset((s, f) for s, row in rows.items() for f in row
                         if not any(f != g and f & ~g == 0 for g in row))

    def graph(self, elements):
        return {(s, t) for s, f in elements for t in self.members(f)}

    def run(self, variant='algorithm', base='pi1', rounds=20, oracle=None,
            verbose=False, extra_rounds=0):
        generators = [(s, 1 << s) for s in range(self.n)]
        elements, generators, transitions = self.generate(generators)
        old_maximal = self.maximal(elements)
        history = []
        snapshots = []
        first_halt = None
        for stage in range(rounds + 1):
            graph = self.graph(elements)
            maximum = self.maximal(elements)
            row = {'stage': stage, 'expansion_size': len(elements),
                   'generators': len(generators), 'maximal_size': len(maximum),
                   'graph_size': len(graph)}
            if oracle is not None:
                row['missing_pairs'] = len(oracle - graph)
                row['extra_pairs'] = len(graph - oracle)
            if stage and old_maximal == maximum and first_halt is None:
                first_halt = stage
                row['algorithm_halts'] = True
            history.append(row)
            snapshots.append(elements)
            if verbose:
                print(json.dumps(row), flush=True)
            if first_halt is not None and stage >= first_halt + extra_rounds:
                return {'history': history, 'expansions': snapshots, 'pairs': graph,
                        'halt_stage': first_halt, 'variant': variant, 'base': base}
            old_maximal = maximum
            pair_rows = self.projected_base_pairs(elements, generators, transitions, base)
            new_generators = []
            for x, (s, f) in enumerate(elements):
                if variant == 'definition' and (s, f) not in maximum:
                    continue
                idempotent = self.table[s][s] == s
                if variant in ('definition', 'idempotent'):
                    idempotent = idempotent and self.product(f, f) == f
                updated = f
                if idempotent:
                    updated |= self.product(self.product(f, pair_rows[x]), f)
                new_generators.append((s, updated))
            elements, generators, transitions = self.generate(new_generators)
        raise OverflowError('round limit')


def analyze(generators, variant='algorithm', base='pi1', cap=20000,
            extra_rounds=0, verbose=False, monoid_limit=300):
    data = monoid(tuple(generators), limit=monoid_limit)
    if data is None:
        raise ValueError('Monoid is too large or nonaperiodic')
    elements, table, gi, words, omega = data
    if base == 'pi1':
        states, content_images, _ = contents(table, gi)
        oracle, _, _ = sigma2_pairs(table, states, content_images, cap=30000)
    else:
        singleton_exp = [(i, 1 << i) for i in range(len(table))]
        ex = Expansion(table, cap)
        es, gs, ts = ex.generate(singleton_exp)
        rows = ex.projected_base_pairs(es, gs, ts, base)
        oracle = {(es[x][0], t) for x, f in enumerate(rows) for t in ex.members(f)}
    result = Expansion(table, cap).run(variant, base, oracle=oracle,
                                       verbose=verbose, extra_rounds=extra_rounds)
    result.update({'monoid_size': len(table), 'elements': elements, 'table': table,
                   'generators': generators, 'words': [''.join(chr(97+a) for a in w) for w in words],
                   'oracle_pairs': oracle,
                   'missing': sorted(oracle - result['pairs']),
                   'extra': sorted(result['pairs'] - oracle)})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--variant', choices=['algorithm', 'definition', 'idempotent'], default='algorithm')
    parser.add_argument('--base', choices=['pi1', 'sigma1'], default='pi1')
    parser.add_argument('--cap', type=int, default=20000)
    parser.add_argument('--extra-rounds', type=int, default=0)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    result = analyze(tuple(GENERATORS.values()), args.variant, args.base, args.cap,
                     args.extra_rounds, verbose=True)
    summary = {k: result[k] for k in ['monoid_size', 'variant', 'base', 'history',
                                      'halt_stage', 'missing', 'extra']}
    summary['elapsed_seconds'] = round(time.monotonic() - start, 3)
    print(json.dumps(summary, indent=2))
    if args.output:
        args.output.write_text(json.dumps(result, default=lambda x: sorted(x), indent=2) + '\n')


if __name__ == '__main__':
    main()

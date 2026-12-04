#!/usr/bin/env python3
"""Search broader aperiodic families for omissions by BOTH full procedures.

The printed algorithm is tested first, as it repairs the known formal-only
example. Every printed-algorithm omission is saved, then the formal version
is evaluated using the same independently saturated Sigma_2 relation.
"""

import argparse
from collections import Counter
from itertools import combinations_with_replacement
import json
from pathlib import Path
import pickle
import random
import signal
import time

from full_expansion_sigma1 import Expansion, analyze
from sigma2_tightness_search import increasing_partial


def forest_map(n, rng):
    order = list(range(n))
    rng.shuffle(order)
    result = list(range(n))
    for j, q in enumerate(order):
        result[q] = rng.choice(order[:j + 1])
    return tuple(result)


def ordered_map(n, rng, partial=False):
    if partial:
        return increasing_partial(n, rng, injective=False)
    return tuple(sorted(rng.choices(range(n), k=n)))


def candidates(mode, rng):
    if mode == 'ordered4':
        maps = list(combinations_with_replacement(range(4), 4))
        # Exhaust all pairs, then sample triples.
        for i, a in enumerate(maps):
            for b in maps[i + 1:]:
                yield a, b
        while True:
            yield tuple(rng.sample(maps, 3))
    while True:
        if mode == 'forest':
            n = rng.choice([4, 5, 6, 7, 8])
            yield tuple(forest_map(n, rng) for _ in range(rng.choice([2, 2, 3])))
        elif mode == 'ordered':
            n = rng.choice([5, 6, 7, 8])
            yield tuple(ordered_map(n, rng) for _ in range(rng.choice([2, 3, 4])))
        elif mode == 'cascade':
            n = rng.choice([2, 3, 4])
            controllers = [(0, 1), (0, 0), (1, 1)]
            gs = []
            for _ in range(rng.choice([2, 3, 4])):
                h = rng.choice(controllers)
                local = [ordered_map(n, rng, partial=rng.randrange(3) == 0)
                         for _ in range(2)]
                gs.append(tuple(-1 if local[r][q] < 0 else n * h[r] + local[r][q]
                                for r in range(2) for q in range(n)))
            yield tuple(gs)
        elif mode == 'blocks':
            n = rng.choice([4, 5, 6])
            identity = tuple(range(n))
            gs = []
            for _ in range(rng.choice([2, 3, 4])):
                local = [increasing_partial(n, rng, injective=rng.randrange(4) != 0)
                         for _ in range(2)]
                if rng.randrange(2):
                    local[rng.randrange(2)] = identity
                gs.append(tuple(-1 if local[r][q] < 0 else n * r + local[r][q]
                                for r in range(2) for q in range(n)))
            gs.extend((tuple(range(n, 2*n)) + (-1,) * n,
                       (-1,) * n + tuple(range(n))))
            yield tuple(gs)
        else:
            raise ValueError(mode)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['forest', 'ordered', 'ordered4', 'cascade', 'blocks'], required=True)
    parser.add_argument('--trials', type=int, default=10000)
    parser.add_argument('--seed', type=int, default=391771)
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--seconds-per-trial', type=int, default=10)
    parser.add_argument('--monoid-limit', type=int, default=500)
    parser.add_argument('--cap', type=int, default=20000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    counts = Counter()
    started = last_print = time.monotonic()

    def timed_out(*_):
        raise TimeoutError('trial time cap')
    signal.signal(signal.SIGALRM, timed_out)

    for trial, gs in enumerate(candidates(args.mode, random.Random(args.seed)), 1):
        if trial < args.start:
            continue
        if trial >= args.start + args.trials:
            break
        counts['attempted'] += 1
        signal.alarm(args.seconds_per_trial)
        try:
            r = analyze(gs, variant='algorithm', cap=args.cap, monoid_limit=args.monoid_limit)
            counts['completed_printed'] += 1
            counts['first_round_omissions'] += bool(r['history'][1]['missing_pairs'])
            counts['printed_unsound'] += bool(r['extra'])
            counts['printed_halt_changes_expansion'] += (
                set(r['expansions'][-1]) != set(r['expansions'][-2]))
            if r['missing']:
                signal.alarm(0)
                r['search'] = vars(args) | {'trial': trial, 'counts': dict(counts)}
                pickle.dump(r, args.output.open('wb'))
                print(json.dumps({'PRINTED_OMISSION': True, 'trial': trial,
                                  'size': r['monoid_size'], 'missing': r['missing'],
                                  'history': r['history'], 'generators': gs}), flush=True)
                formal = Expansion(r['table'], args.cap * 4).run(
                    'definition', 'pi1', oracle=r['oracle_pairs'], verbose=True)
                formal['missing'] = sorted(r['oracle_pairs'] - formal['pairs'])
                formal['extra'] = sorted(formal['pairs'] - r['oracle_pairs'])
                r['formal'] = formal
                pickle.dump(r, args.output.open('wb'))
                print(json.dumps({'BOTH_OMIT': bool(formal['missing']),
                                  'formal_missing': formal['missing'],
                                  'common_missing': sorted(set(r['missing']) & set(formal['missing']))}), flush=True)
                return
        except (TimeoutError, OverflowError) as e:
            counts[type(e).__name__] += 1
        except ValueError:
            counts['large_or_nonaperiodic'] += 1
        finally:
            signal.alarm(0)
            # These method caches otherwise retain every old Expansion instance.
            Expansion.members.cache_clear()
            Expansion.product.cache_clear()
        now = time.monotonic()
        if now - last_print >= 20 or trial % 100 == 0:
            row = {'mode': args.mode, 'trial': trial, 'counts': dict(counts),
                   'seconds': round(now-started, 2)}
            print(json.dumps(row), flush=True)
            args.output.with_suffix('.status.json').write_text(json.dumps(row, indent=2) + '\n')
            last_print = now
    print(json.dumps({'finished': True, 'mode': args.mode, 'counts': dict(counts),
                      'seconds': round(time.monotonic()-started, 2)}), flush=True)


if __name__ == '__main__':
    main()

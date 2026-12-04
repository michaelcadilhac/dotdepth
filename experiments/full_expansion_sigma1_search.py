#!/usr/bin/env python3
"""Search for missing Sigma_2 pairs after the full Algorithm 1 terminates."""

import argparse
from collections import Counter
import json
from pathlib import Path
import pickle
import random
import signal
import time

from full_expansion_sigma1 import analyze
from sigma2_tightness_search import candidates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['mutations', 'blocks', 'random'], default='mutations')
    parser.add_argument('--trials', type=int, default=1000)
    parser.add_argument('--seconds-per-trial', type=int, default=10)
    parser.add_argument('--seed', type=int, default=113071)
    parser.add_argument('--cap', type=int, default=10000)
    parser.add_argument('--variant', choices=['algorithm', 'definition', 'idempotent'], default='algorithm')
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--base-pickle', type=Path)
    parser.add_argument('--output', type=Path, default=Path('/tmp/dotdepth-full-sigma1-found.pkl'))
    args = parser.parse_args()
    counts = Counter()
    start = time.monotonic()
    last_print = start
    base = None
    if args.base_pickle:
        with args.base_pickle.open('rb') as f:
            base = pickle.load(f)['generators']

    def timeout(signum, frame):
        raise TimeoutError('trial time cap')

    signal.signal(signal.SIGALRM, timeout)
    for trial, gs in enumerate(candidates(random.Random(args.seed), args.mode, base), 1):
        if trial < args.start:
            continue
        if trial >= args.start + args.trials:
            break
        counts['attempted'] += 1
        signal.alarm(args.seconds_per_trial)
        try:
            r = analyze(gs, variant=args.variant, cap=args.cap)
        except (TimeoutError, OverflowError) as e:
            counts[type(e).__name__] += 1
        except ValueError:
            counts['large_or_nonaperiodic'] += 1
        else:
            counts['completed'] += 1
            counts['one_round_misses'] += bool(r['history'][1]['missing_pairs'])
            if r['extra']:
                counts['extra_pairs'] += 1
                if counts['extra_pairs'] == 1:
                    extra_path = args.output.with_name(args.output.stem + '-extra.pkl')
                    r['search_trial'] = trial
                    with extra_path.open('wb') as f:
                        pickle.dump(r, f)
                    print(json.dumps({'EXTRA_CANDIDATE': True, 'trial': trial,
                                      'size': r['monoid_size'], 'extra': r['extra'],
                                      'path': str(extra_path)}), flush=True)
            if r['missing']:
                r['search'] = vars(args) | {'trial': trial, 'counts': dict(counts)}
                with args.output.open('wb') as f:
                    pickle.dump(r, f)
                print(json.dumps({'FOUND': True, 'trial': trial, 'size': r['monoid_size'],
                                  'missing': r['missing'], 'extra': r['extra'],
                                  'history': r['history'], 'generators': gs}), flush=True)
                return
        finally:
            signal.alarm(0)
        now = time.monotonic()
        if trial % 50 == 0 or now - last_print > 15:
            print(json.dumps({'trial': trial, 'seconds': round(now-start, 1),
                              'counts': dict(counts)}), flush=True)
            last_print = now
    print(json.dumps({'finished': True, 'counts': dict(counts),
                      'seconds': round(time.monotonic()-start, 1)}), flush=True)


if __name__ == '__main__':
    main()

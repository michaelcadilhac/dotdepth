#!/usr/bin/env python3
"""Drive the checked C++ engine on larger aperiodic monoid families."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import pickle
import random
import subprocess
import time

from full_expansion_both_search import candidates as broad_candidates
from full_expansion_counterexample import GENERATORS as G138
from sigma2_tightness_search import increasing_partial


def monoid(generators, limit=1000):
    """Build products using BFS representatives and the right Cayley graph."""
    degree = len(generators[0])
    identity = tuple(range(degree))
    elements = [identity]
    index = {identity: 0}
    parent, edge, words, right = [-1], [-1], [()], []
    for i, x in enumerate(elements):
        row = []
        for a, g in enumerate(generators):
            y = tuple(-1 if q < 0 else g[q] for q in x)
            if y not in index:
                index[y] = len(elements)
                elements.append(y)
                parent.append(i)
                edge.append(a)
                words.append(words[i] + (a,))
                if len(elements) > limit:
                    return None
            row.append(index[y])
        right.append(row)
    n = len(elements)
    table = []
    for x in range(n):
        row = [x] * n
        for y in range(1, n):
            row[y] = right[row[parent[y]]][edge[y]]
        table.append(row)
    omega = []
    for x in range(n):
        power = x
        seen = set()
        while power not in seen:
            seen.add(power)
            nxt = table[power][x]
            if nxt == power:
                break
            power = nxt
        else:
            return None
        omega.append(power)
    return elements, table, [index[g] for g in generators], words, omega


def write_input(path, data):
    _, table, gi, _, _ = data
    with path.open('w') as f:
        f.write(f'{len(table)} {len(gi)}\n')
        f.write(' '.join(map(str, gi)) + '\n')
        for row in table:
            f.write(' '.join(map(str, row)) + '\n')


def candidates(mode, rng):
    if mode in ['forest', 'ordered', 'ordered4', 'cascade', 'blocks']:
        yield from broad_candidates(mode, rng)
    base = tuple(G138.values())
    if mode == 'lift':
        core, rest = (5, 6, 7, 9), (0, 1, 2, 3, 4, 8)
        subsets = [tuple(sorted(core + s)) for k in range(7) for s in combinations(rest, k)]
        while True:
            if subsets:
                selected = subsets.pop(0)
            else:
                selected = tuple(sorted(rng.sample(range(10), rng.randrange(1, 10))))
            count = len(selected)
            h = [-1] * 10
            for i, q in enumerate(selected):
                h[q] = 10 + i
            yield tuple(tuple(g) + tuple(range(10, 10+count)) for g in base) + (
                tuple(h) + (-1,) * count, (-1,) * 10 + selected)
    elif mode == 'inverse':
        while True:
            n = rng.choice([5, 6, 7, 8])
            gs = []
            for _ in range(rng.choice([2, 2, 3])):
                g = increasing_partial(n, rng, injective=True)
                inv = [-1] * n
                for q, t in enumerate(g):
                    if t >= 0:
                        inv[t] = q
                gs.extend((g, tuple(inv)))
            yield tuple(gs)
    elif mode == 'focused':
        yield base
        while True:
            gs = [list(g) for g in base]
            for _ in range(rng.choice([2, 2, 3, 4, 5])):
                a = rng.randrange(2)
                q = rng.randrange(10)
                g = gs[a]
                left = max([-1] + [v for v in g[:q] if v >= 0]) + 1
                right = min([10] + [v for v in g[q+1:] if v >= 0])
                left, right = max(left, q//5*5), min(right, q//5*5+5)
                g[q] = rng.choice([-1] + list(range(left, right)))
            if rng.randrange(6) == 0:
                local = increasing_partial(5, rng, injective=rng.randrange(3) != 0)
                gs.append(list(local) + list(range(5, 10)))
            yield tuple(map(tuple, gs))
    else:
        raise ValueError(mode)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', required=True,
                        choices=['forest', 'ordered', 'ordered4', 'cascade', 'blocks', 'lift', 'inverse', 'focused'])
    parser.add_argument('--trials', type=int, default=10000)
    parser.add_argument('--seed', type=int, default=751893)
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--monoid-limit', type=int, default=1000)
    parser.add_argument('--seconds-per-trial', type=int, default=15)
    parser.add_argument('--cap', type=int, default=100000)
    parser.add_argument('--engine', type=Path, default=Path('/tmp/dotdepth-full-expansion-fast'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    input_path = args.output.with_suffix('.input.txt')
    counts = Counter()
    started = last_print = time.monotonic()
    seen = set()
    for trial, gs in enumerate(candidates(args.mode, random.Random(args.seed)), 1):
        if trial < args.start:
            continue
        if trial >= args.start + args.trials:
            break
        counts['attempted'] += 1
        if gs in seen:
            counts['duplicate_generators'] += 1
            continue
        seen.add(gs)
        data = monoid(gs, args.monoid_limit)
        if data is None:
            counts['large_or_nonaperiodic'] += 1
            continue
        counts['aperiodic_inputs'] += 1
        write_input(input_path, data)
        try:
            proc = subprocess.run([str(args.engine), str(input_path), str(args.cap)],
                                  text=True, capture_output=True, timeout=args.seconds_per_trial)
        except subprocess.TimeoutExpired:
            counts['timeout'] += 1
        else:
            if proc.returncode:
                counts['engine_cap_or_error'] += 1
                if 'cap' not in proc.stderr:
                    print(json.dumps({'ENGINE_ERROR': proc.stderr, 'trial': trial}), flush=True)
                    args.output.with_suffix('.error.txt').write_text(proc.stdout + '\n' + proc.stderr)
            else:
                counts['completed'] += 1
                events = [json.loads(line) for line in proc.stdout.splitlines()]
                result = next(x for x in events if x.get('variant') == 'algorithm' and 'missing' in x)
                counts['printed_unsound'] += bool(result['extra'])
                history = [x for x in events if x.get('variant') == 'algorithm' and 'stage' in x]
                counts['first_round_omissions'] += bool(history[1]['missing_pairs'])
                deep = len(history) > 2 and history[2]['missing_pairs'] > 0
                counts['second_round_omissions'] += deep
                if result['missing'] or deep:
                    e, t, gi, words, omega = data
                    saved = {'generators': gs, 'elements': e, 'table': t, 'generator_indices': gi,
                             'words': words, 'omega': omega, 'engine_events': events,
                             'trial': trial, 'search': vars(args), 'counts': dict(counts)}
                    path = args.output if result['missing'] else args.output.with_name(args.output.stem+'-deep.pkl')
                    pickle.dump(saved, path.open('wb'))
                    print(json.dumps({'CANDIDATE': bool(result['missing']), 'deep': deep,
                                      'size': len(t), 'trial': trial, 'history': history,
                                      'missing': result['missing'], 'path': str(path)}), flush=True)
                    if result['missing']:
                        formal = next(x for x in events if x.get('variant') == 'definition' and 'missing' in x)
                        print(json.dumps({'BOTH_OMIT': bool(formal['missing']), 'formal_missing': formal['missing']}), flush=True)
                        return
        now = time.monotonic()
        if now-last_print > 20 or trial % 100 == 0:
            row = {'mode': args.mode, 'trial': trial, 'counts': dict(counts),
                   'seconds': round(now-started, 2)}
            print(json.dumps(row), flush=True)
            args.output.with_suffix('.status.json').write_text(json.dumps(row, indent=2)+'\n')
            last_print = now
    print(json.dumps({'finished': True, 'mode': args.mode, 'counts': dict(counts),
                      'seconds': round(time.monotonic()-started, 2)}), flush=True)


if __name__ == '__main__':
    main()

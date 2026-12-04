"""Exhaustive finite check for sigma4-predecessor-cost-obstruction.md."""
import argparse
import json
import time
from itertools import product
from pathlib import Path


def words(n):
    return [''.join(s) for s in product('ab', repeat=n)]


def overlap(u, v):
    # Independent choice of one longest overlap by direct factor membership.
    for d in range(min(len(u), len(v)), -1, -1):
        for i in range(len(u)-d+1):
            h = u[i:i+d]
            j = v.find(h)
            if j >= 0:
                return d, 'L' + u[:i] + v[j:] + 'R'
    raise AssertionError


def transfers(x, y, q):
    # A state at source i is the bitset of all successful current target
    # positions for one order/adjacency pattern ending at i.  Subsumption by
    # an existing smaller bitset is sound for detecting a failed pattern.
    masks = {}
    for k, a in enumerate(x):
        key = (a, k == 0, k == len(x)-1)
        masks[key] = masks.get(key, 0) | (1 << k)
    allow = [masks.get((a, k == 0, k == len(y)-1), 0) for k, a in enumerate(y)]
    if not all(allow):
        return False
    states = [{a} for a in allow]
    for _ in range(1, q):
        new = [set() for __ in y]
        # For a nonadjacent next pick, only the earliest possible target
        # matters.  Largest such earliest index gives the smallest set.
        floor = 0
        for k in range(1, len(y)):
            if k >= 2:
                for m in states[k-2]:
                    floor = max(floor, (m & -m) << 2)
            trial = {(m << 1) & allow[k] for m in states[k-1]}
            if floor:
                trial.add((-floor) & allow[k])
            if 0 in trial:
                return False
            new[k] = trial
        states = new
    return True


def impossible(x, m):
    # Every long candidate in T must trace a path between the two boundary
    # windows.  Short candidates would have to be a factor containing L,R
    # but not Z, impossible on this grammar.
    succ = {}
    starts = []
    ends = set()
    for i in range(len(x)-m):
        word = x[i:i+m+1]
        if 'Z' in word:
            continue
        a, b = word[:-1], word[1:]
        succ.setdefault(a, set()).add(b)
        if a[0] == 'L':
            starts.append(a)
        if b[-1] == 'R':
            ends.add(b)
    reached = set()
    while starts:
        a = starts.pop()
        if a in ends:
            return False
        if a not in reached:
            reached.add(a)
            starts.extend(succ.get(a, ()))
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-length', type=int, default=7)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    t = time.monotonic()
    count = 0
    hist = {}
    start = 0
    prior = 0
    if args.resume:
        record = json.loads(args.output.read_text())
        start = record['completed_max_length']+1
        count = record['pairs']
        hist = {int(k): v for k, v in record['by_overlap'].items()}
        prior = record['seconds']
        assert count == sum(hist.values()) == (2**start-1)**2
    for radius in range(start, args.max_length+1):
        for a in range(radius+1):
            for b in range(radius+1):
                if max(a, b) != radius:
                    continue
                vs = words(b)
                for u in words(a):
                    for v in vs:
                        d, y = overlap(u, v)
                        x = 'L' + u + 'Z' + v + 'R'
                        if not transfers(x, y, d+1) or not impossible(x, d+1):
                            raise AssertionError((x, y, d))
                        hist[d] = hist.get(d, 0) + 1
                        count += 1
        assert count == (2**(radius+1)-1)**2
        report = dict(completed_max_length=radius, requested_max_length=args.max_length,
                      pairs=count, by_overlap=hist, seconds=round(time.monotonic()-t+prior, 2))
        print(json.dumps(report), flush=True)
        if args.output:
            tmp = args.output.with_suffix('.partial')
            tmp.write_text(json.dumps(report, indent=2)+'\n')
            tmp.replace(args.output)


if __name__ == '__main__':
    main()

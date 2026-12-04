#!/usr/bin/env python3
"""The all-element, fully-idempotent expansion with input Pi_2.

At every round, compute exact Sigma_2 pairs of the current expansion,
reverse them, and project their second endpoints to the input monoid.
The C++ oracle uses the independently checked Pol(AT) saturation.
This driver does not assume completeness of the resulting Sigma_3 graph.
"""
import argparse
from collections import deque
import json
from pathlib import Path
import pickle
import subprocess
import time

from full_expansion_sigma1 import Expansion


def multiplication_table(elements, generators, transitions):
    """An exact table computed from BFS words and the right Cayley graph."""
    n = len(elements)
    parent = [-2] * n
    edge = [-1] * n
    parent[0] = -1
    order = [0]
    for x in order:
        for a, y in enumerate(transitions[x]):
            if parent[y] == -2:
                parent[y], edge[y] = x, a
                order.append(y)
    if len(order) != n:
        raise ValueError('Unreachable expansion element')
    rows = []
    for x in range(n):
        row = [x] * n
        for y in order[1:]:
            row[y] = transitions[row[parent[y]]][edge[y]]
        rows.append(row)
    index = {x:i for i,x in enumerate(elements)}
    return rows, [index[g] for g in generators]


def write_expansion_table(elements, generators, transitions, input_path):
    # Stream the table: retaining n*n Python references can dominate memory
    # when the expansion has several thousand elements.
    n = len(elements)
    parent = [-2] * n
    edge = [-1] * n
    parent[0] = -1
    order = [0]
    for x in order:
        for a, y in enumerate(transitions[x]):
            if parent[y] == -2:
                parent[y], edge[y] = x, a
                order.append(y)
    if len(order) != n:
        raise ValueError('Unreachable expansion element')
    index = {x:i for i,x in enumerate(elements)}
    gi = [index[g] for g in generators]
    with input_path.open('w') as out:
        out.write(f'{n} {len(gi)}\n')
        out.write(' '.join(map(str,gi))+'\n')
        for x in range(n):
            row = [x] * n
            for y in order[1:]:
                row[y] = transitions[row[parent[y]]][edge[y]]
            out.write(' '.join(map(str,row))+'\n')


def sigma2_oracle(elements, generators, transitions, engine, input_path, timeout):
    write_expansion_table(elements, generators, transitions, input_path)
    proc = subprocess.run([str(engine),str(input_path),'100000','oracle','1500000'],
                          text=True,capture_output=True,timeout=timeout)
    if proc.returncode:
        raise RuntimeError(proc.stderr.strip())
    events = [json.loads(line) for line in proc.stdout.splitlines()]
    pairs = events[-1]['sigma2_pairs']
    rows = [0] * len(elements)
    for y,x in pairs:
        rows[x] |= 1 << elements[y][0]
    return rows, events[0]


def projected_sigma2_oracle(table, elements, generators, transitions,
                           engine, input_path, timeout):
    """Compute just the exact pair projection used by the update.

    Pol(AT) uses the input monoid as root and the expansion as rating
    monoid. A finite union of source fibers is Sigma_2-separable from a
    target fiber iff every source fiber is separable from it. Thus this
    computes exactly the same rows as projecting full expansion pairs.
    """
    write_expansion_table(elements, generators, transitions, input_path)
    projection_path = input_path.with_suffix('.projection.txt')
    with projection_path.open('w') as out:
        out.write(str(len(table))+'\n')
        out.write(' '.join(str(s) for s, f in elements)+'\n')
        for row in table:
            out.write(' '.join(map(str, row))+'\n')
    proc = subprocess.run([str(engine), str(input_path), str(projection_path), '1500000'],
                          text=True, capture_output=True, timeout=timeout)
    if proc.returncode:
        raise RuntimeError(f'Projected oracle exited {proc.returncode}: {proc.stderr[-1500:]}')
    events = [json.loads(line) for line in proc.stdout.splitlines()]
    rows = [0] * len(elements)
    for r, x in events[-1]['projected_sigma2_pairs']:
        rows[x] |= 1 << r
    # Preserve the finite upper certificate for independent closure checks.
    input_path.with_suffix('.projected.jsonl').write_text(proc.stdout)
    return rows, events[0]


def run(data, engine, output, cap=100000, timeout=120, projected_engine=None):
    table = data['table']
    ex = Expansion(table,cap)
    elements,generators,transitions = ex.generate([(s,1<<s) for s in range(len(table))])
    previous = None
    history,snapshots = [],[]
    start = time.monotonic()
    for stage in range(30):
        maximum = ex.maximal(elements)
        graph = ex.graph(elements)
        halt = maximum == previous
        event = {'stage':stage,'expansion_size':len(elements),
                 'generators':len(generators),'maximal_size':len(maximum),
                 'graph_size':len(graph),'halts':halt,'seconds':round(time.monotonic()-start,3)}
        print(json.dumps(event),flush=True)
        history.append(event)
        snapshots.append(elements)
        result = {'input':data,'history':history,'expansions':snapshots,
                  'pairs':graph,'halted':halt,'variant':'all fully idempotent elements',
                  'base':'Pi_2','target':'Sigma_3'}
        pickle.dump(result,output.open('wb'))
        if halt: return result
        previous = maximum
        if projected_engine is None:
            rows,stats = sigma2_oracle(elements,generators,transitions,engine,
                                      output.with_suffix('.input.txt'),timeout)
        else:
            rows,stats = projected_sigma2_oracle(table,elements,generators,transitions,
                                                projected_engine,
                                                output.with_suffix('.input.txt'),timeout)
        event['sigma2_oracle'] = stats
        print(json.dumps({'stage':stage,'base_oracle':stats}),flush=True)
        updated = []
        for i,(s,f) in enumerate(elements):
            new = f
            if table[s][s] == s and ex.product(f,f) == f:
                new |= ex.product(ex.product(f,rows[i]),f)
            updated.append((s,new))
        elements,generators,transitions = ex.generate(updated)
    raise OverflowError('Round cap')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--engine',type=Path,default=Path('/tmp/dotdepth-full-expansion-sigma2-oracle'))
    p.add_argument('--projected-engine',type=Path)
    p.add_argument('--cap',type=int,default=100000)
    p.add_argument('--timeout',type=float,default=120)
    args=p.parse_args()
    data=pickle.load(args.input.open('rb'))
    run(data,args.engine,args.output,args.cap,args.timeout,args.projected_engine)


if __name__=='__main__':main()

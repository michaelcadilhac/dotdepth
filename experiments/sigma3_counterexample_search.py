#!/usr/bin/env python3
"""Focused screening for the all-element, fully-idempotent Pi_2 expansion.

Exact Sigma_2 pairs first give a cheap tightness screen. Saved candidates
still require a complete modified expansion and a positive Sigma_3 witness;
a screening failure alone is deliberately not labelled a counterexample.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import pickle
import random
import subprocess
import time

from full_expansion_fast_search import monoid, write_input
from sigma2_tightness_search import tightness_failure, trivial_from_sigma2
from trivial_pairs_corrected import contents


def mutations(base, rng):
    yield base
    changes = [(a,q,v) for a,g in enumerate(base) for q,old in enumerate(g)
               for v in range(-1,len(g)) if old != v]
    rng.shuffle(changes)
    for a,q,v in changes:
        gs = [list(g) for g in base]
        gs[a][q] = v
        yield tuple(map(tuple,gs))
    while True:
        gs = [list(g) for g in base]
        for _ in range(rng.choice([2,2,3,4])):
            a,q,v = rng.choice(changes)
            gs[a][q] = v
        yield tuple(map(tuple,gs))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--engine',default='/tmp/dotdepth-full-expansion-sigma2-active')
    p.add_argument('--trials',type=int,default=1000)
    p.add_argument('--limit',type=int,default=350)
    p.add_argument('--timeout',type=float,default=3)
    p.add_argument('--seed',type=int,default=930421)
    args=p.parse_args()
    base=pickle.load(args.input.open('rb'))
    if 'input' in base:base=base['input']
    base=tuple(map(tuple,base['generators']))
    args.output.mkdir(exist_ok=True)
    input_path=args.output/'oracle-input.txt'
    counts=Counter();seen=set();started=last=time.monotonic()
    for trial,gs in enumerate(mutations(base,random.Random(args.seed))):
        if trial>=args.trials:break
        counts['attempted']+=1
        if gs in seen:
            counts['duplicate_generators']+=1
            continue
        seen.add(gs)
        raw=monoid(gs,args.limit)
        if raw is None:
            counts['large_or_nonaperiodic']+=1
            continue
        counts['aperiodic_inputs']+=1
        write_input(input_path,raw)
        try:
            proc=subprocess.run([args.engine,str(input_path),'100000','oracle','250000'],
                                capture_output=True,text=True,timeout=args.timeout)
        except subprocess.TimeoutExpired:
            counts['oracle_timeout']+=1
            continue
        if proc.returncode:
            counts['oracle_error_or_cap']+=1
            continue
        counts['sigma2_completed']+=1
        events=[json.loads(line) for line in proc.stdout.splitlines()]
        pairs=set(map(tuple,events[-1]['sigma2_pairs']))
        e,T,gi,words,omega=raw
        trivial=trivial_from_sigma2(T,gi,omega,pairs)
        failure=tightness_failure(T,pairs,trivial)
        if failure:
            counts['nontight_candidates']+=1
            states,B,_=contents(T,gi)
            data={'generators':gs,'elements':e,'table':T,'generator_indices':gi,
                  'words':words,'omega':omega,'content_states':states,'content_images':B,
                  'sigma2_pairs':pairs,'trivial_sigma3_pairs':trivial,'failure':failure,
                  'screen_trial':trial,'oracle_stats':events[0]}
            path=args.output/f'candidate-{trial:05d}-{len(T)}.pkl'
            pickle.dump(data,path.open('wb'))
            print(json.dumps({'candidate':str(path),'input_size':len(T),
                              'sigma2_pairs':len(pairs),'trivial_sigma3_pairs':len(trivial),
                              'failure':failure}),flush=True)
        else:counts['tight_inputs']+=1
        now=time.monotonic()
        if now-last>20 or trial%50==0:
            status={'trial':trial,'counts':dict(counts),'seconds':round(now-started,3)}
            print(json.dumps(status),flush=True)
            (args.output/'status.json').write_text(json.dumps(status,indent=2)+'\n')
            last=now
    status={'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-started,3)}
    print(json.dumps(status),flush=True)
    (args.output/'status.json').write_text(json.dumps(status,indent=2)+'\n')


if __name__=='__main__':main()

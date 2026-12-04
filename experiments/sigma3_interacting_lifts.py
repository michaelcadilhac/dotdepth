#!/usr/bin/env python3
"""Correlate the actions on the two copies of the 211-element lift.

This combines the iterative example's first-copy action with nontrivial
second-copy actions characteristic of the final-nontight 157 example.
Saved candidates are screening results, not incompleteness claims.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import pickle
import random
import subprocess
import time

from full_expansion_fast_search import monoid,write_input
from sigma2_tightness_search import increasing_partial,trivial_from_sigma2,tightness_failure
from trivial_pairs_corrected import contents


BASE=((-1,0,-1,3,4,5),(1,-1,2,-1,-1,4),(3,4,5,-1,-1,-1),(-1,-1,-1,0,1,2))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--trials',type=int,default=300)
    p.add_argument('--limit',type=int,default=600)
    p.add_argument('--timeout',type=float,default=5)
    p.add_argument('--seed',type=int,default=584103)
    p.add_argument('--engine',default='/tmp/dotdepth-agent-sigma2-skipinitial')
    args=p.parse_args();args.output.mkdir(exist_ok=True)
    rng=random.Random(args.seed);counts=Counter();seen=set();start=last=time.monotonic()
    for trial in range(args.trials):
        counts['attempted']+=1
        gs=[tuple(g)+tuple(range(6,12)) for g in BASE]+[tuple(range(6,12))+(-1,)*6,(-1,)*6+tuple(range(6))]
        for _ in range(1 if trial<200 else rng.choice([1,2])):
            a=rng.randrange(4)
            h=increasing_partial(6,rng,injective=rng.randrange(3)!=0)
            gs[a]=tuple(gs[a][:6])+tuple(-1 if x<0 else 6+x for x in h)
        gs=tuple(gs)
        if gs in seen:
            counts['duplicate_generators']+=1;continue
        seen.add(gs);raw=monoid(gs,args.limit)
        if raw is None:
            counts['large_or_nonaperiodic']+=1;continue
        counts['aperiodic_inputs']+=1
        e,T,gi,words,omega=raw;inp=args.output/'oracle.in';write_input(inp,raw)
        try:
            proc=subprocess.run([args.engine,str(inp),'100000','oracle','1500000'],capture_output=True,text=True,timeout=args.timeout)
        except subprocess.TimeoutExpired:
            counts['oracle_timeout']+=1;continue
        if proc.returncode:
            counts['oracle_cap_or_error']+=1;continue
        counts['sigma2_completed']+=1
        events=[json.loads(x) for x in proc.stdout.splitlines()]
        Q=set(map(tuple,events[-1]['sigma2_pairs']));R=trivial_from_sigma2(T,gi,omega,Q)
        failure=tightness_failure(T,Q,R)
        if failure:
            counts['nontight_candidates']+=1
            states,B,_=contents(T,gi)
            d={'generators':gs,'elements':e,'table':T,'generator_indices':gi,'words':words,'omega':omega,
               'content_states':states,'content_images':B,'sigma2_pairs':Q,'trivial_sigma3_pairs':R,'failure':failure,
               'screen_trial':trial,'oracle_stats':events[0]}
            path=args.output/f'candidate-{trial:05d}-{len(T)}.pkl';pickle.dump(d,path.open('wb'))
            print(json.dumps({'candidate':str(path),'input_size':len(T),'sigma2':len(Q),'trivial':len(R),'failure':failure}),flush=True)
        else:counts['tight_inputs']+=1
        now=time.monotonic()
        if now-last>20 or trial%20==0:
            print(json.dumps({'trial':trial,'counts':dict(counts),'seconds':round(now-start,3)}),flush=True);last=now
    status={'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-start,3)}
    print(json.dumps(status),flush=True)
    (args.output/'status.json').write_text(json.dumps(status,indent=2)+'\n')


if __name__=='__main__':main()

#!/usr/bin/env python3
"""Couple a few letters of orthogonal copies of M211 and M157.

Unshared letters annihilate the other block. Shared letters act on both.
This combines the two structural mechanisms with a smaller alphabet than
the uncoupled orthogonal sum and far fewer states than a full product.
"""
import argparse
from collections import Counter
from itertools import combinations,permutations
import json
from pathlib import Path
import pickle
import random
import subprocess
import time

from full_expansion_fast_search import monoid,write_input
from sigma2_tightness_search import trivial_from_sigma2,tightness_failure
from trivial_pairs_corrected import contents


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--trials',type=int,default=60)
    p.add_argument('--limit',type=int,default=1000)
    p.add_argument('--timeout',type=float,default=8)
    p.add_argument('--seed',type=int,default=978624)
    p.add_argument('--shared',type=int,choices=[1,2,3,4])
    p.add_argument('--engine',default='/tmp/dotdepth-agent-sigma2-skipinitial-clang')
    args=p.parse_args();args.output.mkdir(exist_ok=True)
    A=pickle.load(open('/tmp/dotdepth-sigma2-minimal.pkl','rb'))['generators']
    B=pickle.load(open('/tmp/dotdepth-sigma3-genuine-lift.pkl','rb'))['generators']
    na,nb=len(A[0]),len(B[0]);rng=random.Random(args.seed)
    initial=[(),((0,0),),((0,0),(1,1)),((0,0),(1,1),(2,2)),((0,0),(1,1),(4,2)),((4,2),(5,3))]
    rest=[tuple(zip(bs,aa)) for r in [2,3] for bs in combinations(range(6),r) for aa in permutations(range(4),r)]
    rng.shuffle(rest);choices=initial+[x for x in rest if x not in initial]
    if args.shared is not None:
        choices=[tuple(zip(bs,aa)) for bs in combinations(range(6),args.shared)
                 for aa in permutations(range(4),args.shared)]
        rng.shuffle(choices)
    counts=Counter();start=last=time.monotonic()
    for trial,matching in enumerate(choices[:args.trials]):
        counts['attempted']+=1;match=dict(matching);used=set(match.values());gs=[]
        for i,g in enumerate(B):
            h=A[match[i]] if i in match else (-1,)*na
            gs.append(tuple(g)+tuple(-1 if x<0 else nb+x for x in h))
        for j,h in enumerate(A):
            if j not in used:gs.append((-1,)*nb+tuple(-1 if x<0 else nb+x for x in h))
        raw=monoid(gs,args.limit)
        if raw is None:counts['too_large']+=1;continue
        e,T,gi,words,omega=raw;counts['aperiodic_inputs']+=1;inp=args.output/'oracle.in';write_input(inp,raw)
        try:proc=subprocess.run([args.engine,str(inp),'100000','oracle','1500000'],capture_output=True,text=True,timeout=args.timeout)
        except subprocess.TimeoutExpired:counts['oracle_timeout']+=1;continue
        if proc.returncode:counts['oracle_error']+=1;continue
        counts['sigma2_completed']+=1;events=[json.loads(l) for l in proc.stdout.splitlines()]
        Q=set(map(tuple,events[-1]['sigma2_pairs']));R=trivial_from_sigma2(T,gi,omega,Q);failure=tightness_failure(T,Q,R)
        if failure:
            counts['nontight_candidates']+=1;states,Bimages,_=contents(T,gi)
            d={'generators':gs,'elements':e,'table':T,'generator_indices':gi,'words':words,'omega':omega,
               'content_states':states,'content_images':Bimages,'sigma2_pairs':Q,'trivial_sigma3_pairs':R,
               'failure':failure,'matching':matching,'screen_trial':trial,'oracle_stats':events[0]}
            path=args.output/f'candidate-{trial:05d}-{len(T)}.pkl';pickle.dump(d,path.open('wb'))
            print(json.dumps({'candidate':str(path),'input_size':len(T),'generators':len(gs),'matching':matching,
                              'sigma2':len(Q),'trivial':len(R),'failure':failure}),flush=True)
        else:counts['tight_inputs']+=1
        now=time.monotonic()
        if trial%10==0 or now-last>20:
            print(json.dumps({'trial':trial,'counts':dict(counts),'seconds':round(now-start,3)}),flush=True);last=now
    result={'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-start,3)}
    print(json.dumps(result),flush=True);(args.output/'status.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()

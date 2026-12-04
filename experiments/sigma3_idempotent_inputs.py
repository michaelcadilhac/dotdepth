#!/usr/bin/env python3
"""Screen idempotent-generated aperiodic monoids for the Pi_2 expansion.

The random family uses powers of order-preserving full or partial maps.
The envelope family embeds known aperiodic examples using idempotent maps
between two copies, so the original alphabet markers may all be updated.
"""
import argparse
from collections import Counter
import json
from itertools import combinations_with_replacement
from pathlib import Path
import pickle
import random
import subprocess
import time

from full_expansion_fast_search import monoid,write_input
from sigma2_tightness_search import increasing_partial,trivial_from_sigma2,tightness_failure
from trivial_pairs_corrected import contents
from sigma3_interacting_lifts import BASE


def power(g):
    out=g
    while True:
        nex=tuple(-1 if x<0 else g[x] for x in out)
        if nex==out:return out
        out=nex


def envelope(gs):
    n=len(gs[0])
    return tuple(tuple(-1 if x<0 else n+x for x in g)+tuple(range(n,2*n)) for g in gs)+(tuple(range(n))*2,)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--trials',type=int,default=600)
    p.add_argument('--limit',type=int,default=600)
    p.add_argument('--timeout',type=float,default=5)
    p.add_argument('--seed',type=int,default=820389)
    p.add_argument('--engine',default='/tmp/dotdepth-agent-sigma2-skipinitial')
    p.add_argument('--family',choices=['random','high_rank','envelope'],default='random')
    args=p.parse_args();args.output.mkdir(exist_ok=True)
    rng=random.Random(args.seed);counts=Counter();seen=set();start=last=time.monotonic()
    if args.family=='envelope':
        seeds=[BASE]
        for name in ['dotdepth-sigma2-minimal.pkl','dotdepth-sigma3-genuine-lift.pkl']:
            seeds.append(pickle.load(open('/tmp/'+name,'rb'))['generators'])
        choices=[envelope(gs) for gs in seeds]
    elif args.family=='high_rank':
        pools={}
        for n in range(4,9):
            pools[n]=[g for g in combinations_with_replacement(range(n),n)
                      if n-3<=len(set(g))<n and all(g[g[x]]==g[x] for x in range(n))]
        choices=[]
        for _ in range(args.trials):
            n=rng.choice([4,5,6,7,8]);k=rng.choice([3,4,4,5,6]);gs=[]
            for a in range(k):
                g=rng.choice(pools[n])
                if rng.randrange(2):
                    g=tuple(-1 if g[x]!=x and rng.randrange(3)==0 else g[x] for x in range(n))
                gs.append(g)
            choices.append(tuple(dict.fromkeys(gs)))
    else:
        choices=[]
        for _ in range(args.trials):
            n=rng.choice([4,5,6,7,8]);k=rng.choice([3,4,4,5,6]);gs=[]
            for a in range(k):
                if rng.randrange(2):g=tuple(sorted(rng.randrange(n) for _ in range(n)))
                else:g=increasing_partial(n,rng,injective=False)
                gs.append(power(g))
            choices.append(tuple(dict.fromkeys(gs)))
    for trial,gs in enumerate(choices[:args.trials]):
        counts['attempted']+=1
        if gs in seen:counts['duplicate_generators']+=1;continue
        seen.add(gs);raw=monoid(gs,args.limit)
        if raw is None:counts['large_or_nonaperiodic']+=1;continue
        e,T,gi,words,omega=raw
        assert all(T[g][g]==g for g in gi)
        counts['aperiodic_inputs']+=1;inp=args.output/'oracle.in';write_input(inp,raw)
        try:proc=subprocess.run([args.engine,str(inp),'100000','oracle','1500000'],capture_output=True,text=True,timeout=args.timeout)
        except subprocess.TimeoutExpired:counts['oracle_timeout']+=1;continue
        if proc.returncode:counts['oracle_cap_or_error']+=1;continue
        counts['sigma2_completed']+=1;events=[json.loads(l) for l in proc.stdout.splitlines()]
        Q=set(map(tuple,events[-1]['sigma2_pairs']));R=trivial_from_sigma2(T,gi,omega,Q);failure=tightness_failure(T,Q,R)
        if failure:
            counts['nontight_candidates']+=1;states,B,_=contents(T,gi)
            d={'generators':gs,'elements':e,'table':T,'generator_indices':gi,'words':words,'omega':omega,
               'content_states':states,'content_images':B,'sigma2_pairs':Q,'trivial_sigma3_pairs':R,
               'failure':failure,'screen_trial':trial,'oracle_stats':events[0],'family':args.family}
            path=args.output/f'candidate-{trial:05d}-{len(T)}.pkl';pickle.dump(d,path.open('wb'))
            print(json.dumps({'candidate':str(path),'input_size':len(T),'sigma2':len(Q),'trivial':len(R),'failure':failure}),flush=True)
        else:counts['tight_inputs']+=1
        now=time.monotonic()
        if trial%50==0 or now-last>20:
            print(json.dumps({'trial':trial,'size':len(T),'counts':dict(counts),'seconds':round(now-start,3)}),flush=True);last=now
    result={'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-start,3)}
    print(json.dumps(result),flush=True);(args.output/'status.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()

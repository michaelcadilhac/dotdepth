#!/usr/bin/env python3
"""Use small submonoids of the terminal E677 rating expansion as inputs."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import pickle
import random
import subprocess
import time

from full_expansion_fast_search import write_input
from sigma2_tightness_search import trivial_from_sigma2,tightness_failure
from trivial_pairs_corrected import contents


def submonoid(T,gs,limit):
    elements=[0];index={0:0};words=[()]
    for x in elements:
        for a,g in enumerate(gs):
            y=T[x][g]
            if y not in index:
                index[y]=len(elements);elements.append(y);words.append(words[index[x]]+(a,))
                if len(elements)>limit:return None
    table=[[index[T[x][y]] for y in elements] for x in elements]
    omega=[]
    for x in range(len(elements)):
        s=x;seen=set()
        while s not in seen:
            seen.add(s);z=table[s][x]
            if z==s:break
            s=z
        else:return None
        omega.append(s)
    return elements,table,[index[g] for g in gs],words,omega


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--trials',type=int,default=100)
    p.add_argument('--limit',type=int,default=500)
    p.add_argument('--timeout',type=float,default=4)
    p.add_argument('--seed',type=int,default=846231)
    p.add_argument('--engine',default='/tmp/dotdepth-agent-sigma2-skipinitial')
    args=p.parse_args();args.output.mkdir(exist_ok=True)
    parent=pickle.load(open('/tmp/dotdepth-full-sigma3-157.pkl','rb'));E=parent['expansions'][-1]
    with open('/tmp/dotdepth-full-sigma3-157.input.txt') as f:
        n,k=map(int,f.readline().split());generators=list(map(int,f.readline().split()));T=[list(map(int,l.split())) for l in f]
    rng=random.Random(args.seed)
    choices=[g for r in [3,4,5] for g in combinations(generators,r)]
    extra=[i for i,(s,F) in enumerate(E) if F.bit_count()>1]
    for _ in range(max(0,args.trials-len(choices))):
        choices.append(tuple(rng.sample(generators,rng.choice([2,3])))+tuple(rng.sample(extra,rng.choice([1,1,2]))))
    counts=Counter();seen=set();started=time.monotonic()
    for trial,gs in enumerate(choices[:args.trials]):
        counts['attempted']+=1;raw=submonoid(T,gs,args.limit)
        if raw is None:counts['large_or_nonaperiodic']+=1;continue
        e,t,gi,words,omega=raw;fingerprint=tuple(sorted(e))
        if fingerprint in seen:counts['duplicate_submonoids']+=1;continue
        seen.add(fingerprint);counts['aperiodic_inputs']+=1
        inp=args.output/'oracle.in';write_input(inp,raw)
        try:proc=subprocess.run([args.engine,str(inp),'100000','oracle','1500000'],capture_output=True,text=True,timeout=args.timeout)
        except subprocess.TimeoutExpired:counts['oracle_timeout']+=1;continue
        if proc.returncode:counts['oracle_cap_or_error']+=1;continue
        counts['sigma2_completed']+=1;events=[json.loads(l) for l in proc.stdout.splitlines()]
        Q=set(map(tuple,events[-1]['sigma2_pairs']));R=trivial_from_sigma2(t,gi,omega,Q);failure=tightness_failure(t,Q,R)
        if failure:
            counts['nontight_candidates']+=1;states,B,_=contents(t,gi)
            d={'generators':gs,'elements':[E[i] for i in e],'parent_indices':e,'table':t,'generator_indices':gi,
               'words':words,'omega':omega,'content_states':states,'content_images':B,
               'sigma2_pairs':Q,'trivial_sigma3_pairs':R,'failure':failure,'parent':'terminal E677',
               'screen_trial':trial,'oracle_stats':events[0]}
            path=args.output/f'candidate-{trial:05d}-{len(t)}.pkl';pickle.dump(d,path.open('wb'))
            print(json.dumps({'candidate':str(path),'size':len(t),'sigma2':len(Q),'trivial':len(R),'failure':failure}),flush=True)
        else:counts['tight_inputs']+=1
        if trial%10==0:print(json.dumps({'trial':trial,'counts':dict(counts),'seconds':round(time.monotonic()-started,3)}),flush=True)
    result={'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-started,3)}
    print(json.dumps(result),flush=True);(args.output/'status.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()

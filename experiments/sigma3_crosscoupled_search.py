#!/usr/bin/env python3
"""Perturb block sums using cross-block transitions.

The unperturbed inputs retain two quotient projections. Cross-block arrows
remove that immediate completeness certificate while preserving much of
the two mechanisms: genuine iteration and final nontightness.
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


def changes(base, split, rng, mode, undefined_only=False):
    degree=len(base[0])
    if mode=='return_bridge':
        # Use a genuine two-letter return path between the blocks.  Two
        # unrelated arrows can still leave the block-truncation quotient
        # intact when no generator reaches the endpoint of the first one.
        bridges=[(a,q,v,b) for q in range(split) for v in range(split,degree)
                 for a in range(len(base)) if not undefined_only or base[a][q]<0
                 for b in range(len(base))
                 if a!=b and (not undefined_only or base[b][v]<0)]
        rng.shuffle(bridges)
        for a,q,v,b in bridges:
            gs=list(map(list,base));gs[a][q]=v;gs[b][v]=q
            yield tuple(map(tuple,gs)),((a,q,v),(b,v,q))
        return
    choices=[(a,q,v) for a,g in enumerate(base) for q in range(degree) if not undefined_only or g[q]<0
             for v in (range(split,degree) if q<split else range(split))]
    rng.shuffle(choices)
    if mode=='bidirectional':
        forward=[c for c in choices if c[1]<split]
        backward=[c for c in choices if c[1]>=split]
        while True:
            edits=(rng.choice(forward),rng.choice(backward))
            gs=list(map(list,base))
            for a,q,v in edits:gs[a][q]=v
            yield tuple(map(tuple,gs)),edits
    for change in choices:
        gs=list(map(list,base));a,q,v=change;gs[a][q]=v
        yield tuple(map(tuple,gs)),(change,)
    while True:
        edits=tuple(rng.sample(choices,rng.choice([2,2,3])))
        gs=list(map(list,base))
        for a,q,v in edits:gs[a][q]=v
        yield tuple(map(tuple,gs)),edits


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--trials',type=int,default=300)
    p.add_argument('--limit',type=int,default=800)
    p.add_argument('--timeout',type=float,default=10)
    p.add_argument('--split',type=int,default=12)
    p.add_argument('--seed',type=int,default=538821)
    p.add_argument('--mode',choices=['single','bidirectional','return_bridge'],default='single')
    p.add_argument('--undefined-only',action='store_true')
    p.add_argument('--candidate-limit',type=int,default=0)
    p.add_argument('--engine',default='/tmp/dotdepth-agent-sigma2-skipinitial-mapcache')
    args=p.parse_args();args.output.mkdir(exist_ok=True)
    original=pickle.load(args.input.open('rb'));base=tuple(map(tuple,original['generators']))
    counts=Counter();started=last=time.monotonic();seen=set()
    for trial,(gs,edits) in enumerate(changes(base,args.split,random.Random(args.seed),args.mode,args.undefined_only)):
        if trial>=args.trials:break
        if args.candidate_limit and counts['nontight_candidates']>=args.candidate_limit:break
        counts['attempted']+=1
        if gs in seen:counts['duplicate']+=1;continue
        seen.add(gs);raw=monoid(gs,args.limit)
        if raw is None:counts['large_or_nonaperiodic']+=1;continue
        counts['aperiodic_inputs']+=1;e,T,gi,words,omega=raw
        inp=args.output/'oracle.in';write_input(inp,raw)
        try:
            proc=subprocess.run([args.engine,str(inp),'100000','oracle','1500000'],
                                capture_output=True,text=True,timeout=args.timeout)
        except subprocess.TimeoutExpired:counts['oracle_timeout']+=1;continue
        if proc.returncode:
            counts['oracle_error']+=1
            (args.output/f'error-{trial:05d}.in').write_bytes(inp.read_bytes())
            (args.output/f'error-{trial:05d}.txt').write_text(proc.stdout+'\n'+proc.stderr)
            print(json.dumps({'oracle_error':proc.returncode,'trial':trial,'size':len(T)}),flush=True)
            continue
        events=[json.loads(line) for line in proc.stdout.splitlines()]
        Q=set(map(tuple,events[-1]['sigma2_pairs']));counts['sigma2_completed']+=1
        R=trivial_from_sigma2(T,gi,omega,Q);failure=tightness_failure(T,Q,R)
        if failure:
            counts['nontight_candidates']+=1;states,B,_=contents(T,gi)
            d={'generators':gs,'elements':e,'table':T,'generator_indices':gi,
               'words':words,'omega':omega,'content_states':states,'content_images':B,
               'sigma2_pairs':Q,'trivial_sigma3_pairs':R,'failure':failure,
               'cross_edits':edits,'parent_input':str(args.input),
               'screen_trial':trial,'oracle_stats':events[0]}
            path=args.output/f'candidate-{trial:05d}-{len(T)}.pkl'
            pickle.dump(d,path.open('wb'))
            print(json.dumps({'candidate':str(path),'size':len(T),'sigma2':len(Q),
                              'trivial':len(R),'edits':edits,'failure':failure}),flush=True)
        else:counts['tight_inputs']+=1
        now=time.monotonic()
        if now-last>20 or trial%20==0:
            status={'trial':trial,'counts':dict(counts),'seconds':round(now-started,3)}
            print(json.dumps(status),flush=True)
            (args.output/'status.json').write_text(json.dumps(status,indent=2)+'\n');last=now
    status={'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-started,3)}
    print(json.dumps(status),flush=True)
    (args.output/'status.json').write_text(json.dumps(status,indent=2)+'\n')


if __name__=='__main__':main()

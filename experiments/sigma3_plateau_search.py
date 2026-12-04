#!/usr/bin/env python3
"""Continue maximal-set stopping plateaus to seek a sound missing pair.

Every extra iteration remains sound. If a graph grows after the specified
stopping point, it certifies incompleteness without a second Sigma_3 oracle.
"""
import argparse
import json
from pathlib import Path
import pickle
import time

from full_expansion_sigma1 import Expansion
from full_expansion_sigma3 import sigma2_oracle


def extend(data,engine,path,rounds=3,timeout=20):
    E=data['expansions'][-1]
    before=set(E)
    old=set(data['expansions'][-2])
    if before==old:return {'plateau':False,'exact_expansion_fixed_point':True}
    ex=Expansion(data['input']['table'],cap=50000)
    table=ex.table;target=data['pairs']
    E,gs,ts=ex.generate(E)
    history=[]
    for stage in range(rounds):
        rows,stats=sigma2_oracle(E,gs,ts,engine,path.with_suffix('.input.txt'),timeout)
        updated=[]
        for i,(s,f) in enumerate(E):
            new=f
            if table[s][s]==s and ex.product(f,f)==f:
                new|=ex.product(ex.product(f,rows[i]),f)
            updated.append((s,new))
        old=set(E);E,gs,ts=ex.generate(updated)
        graph=ex.graph(E)
        event={'extra_round':stage+1,'expansion_size':len(E),'graph_size':len(graph),
               'new_pairs':sorted(graph-target),'exact_expansion_fixed_point':old==set(E),
               'oracle_stats':stats}
        history.append(event)
        data['post_halt_expansions']=data.get('post_halt_expansions',[])+[E]
        data['post_halt_history']=history
        pickle.dump(data,path.open('wb'))
        if graph-target:return {'plateau':True,'counterexample':True,'history':history}
        if old==set(E):break
    return {'plateau':True,'counterexample':False,'history':history}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path)
    p.add_argument('--engine',type=Path,default=Path('/tmp/dotdepth-full-expansion-sigma2-active'))
    p.add_argument('--timeout',type=float,default=20)
    args=p.parse_args()
    for path in sorted(args.directory.glob('*-expansion.pkl')):
        data=pickle.load(path.open('rb'))
        if not data.get('halted'):continue
        started=time.monotonic()
        try:result=extend(data,args.engine,path.with_name(path.stem+'-continued.pkl'),timeout=args.timeout)
        except Exception as exc:result={'incomplete':True,'exception':type(exc).__name__,'detail':str(exc)[:150]}
        result['path']=str(path);result['seconds']=round(time.monotonic()-started,3)
        print(json.dumps(result),flush=True)
        Expansion.members.cache_clear();Expansion.product.cache_clear()
        if result.get('counterexample'):break


if __name__=='__main__':main()

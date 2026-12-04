#!/usr/bin/env python3
"""Certify a graph using one sound lower-bound update of an exact stage.

If this lower graph is Pi_2-tight, the actual next expansion contains every
Sigma_3 pair. No negative conclusion is drawn from an unfinished oracle.
"""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import pickle
import subprocess
import time

from full_expansion_sigma1 import Expansion
from sigma2_tightness_search import tightness_failure


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--timeout',type=float,default=25)
    p.add_argument('--trials',type=int,default=10)
    p.add_argument('--min-size',type=int,default=1)
    p.add_argument('--max-size',type=int,default=2000)
    args=p.parse_args();args.output.mkdir(exist_ok=True)
    paths=sorted(args.directory.glob('candidate-*-expansion.pkl'),key=lambda x:int(x.name.split('-')[2]))
    counts=Counter();start=time.monotonic()
    for path in paths:
        source=pickle.load(path.open('rb'));d=source['input'];E=source['expansions'][-1];n=len(E)
        if source['halted'] or source.get('all_sigma3_pairs_present'):continue
        if not args.min_size<=len(d['table'])<=args.max_size:continue
        if counts['attempted']>=args.trials:break
        table_path=path.with_suffix('.input.txt')
        if not table_path.exists():continue
        if int(table_path.open().readline().split()[0])!=n:continue
        counts['attempted']+=1;before=time.monotonic()
        snapshot=args.output/(path.stem+'.bin');env=os.environ.copy();env['DOTDEPTH_ORACLE_SNAPSHOT']=str(snapshot)
        event={'source':str(path),'input_size':len(d['table']),'expansion_size':n}
        try:
            proc=subprocess.run(['/tmp/dotdepth-agent-sigma2-snapshot',str(table_path),'100000','oracle','1500000'],env=env,
                                text=True,capture_output=True,timeout=args.timeout)
            event['oracle_completed']=proc.returncode==0
            event['oracle_returncode']=proc.returncode
            if proc.returncode==0:
                pairs=json.loads(proc.stdout.splitlines()[-1])['sigma2_pairs']
                rows=[0]*n
                for s,t in pairs:rows[t]|=1<<E[s][0]
                event['partial_sigma2_pairs']=len(pairs)
        except subprocess.TimeoutExpired: event['oracle_completed']=False
        if not event['oracle_completed']:
            if not snapshot.exists():
                counts['no_snapshot']+=1;event.update(result='inconclusive_no_snapshot',counts=dict(counts));print(json.dumps(event),flush=True);continue
            raw=snapshot.read_bytes();stride=((n+63)//64)*8
            assert len(raw)==n*stride
            rows=[0]*n;pc=0
            for s in range(n):
                mask=int.from_bytes(raw[s*stride:(s+1)*stride],'little');pc+=mask.bit_count();value=1<<E[s][0]
                while mask:
                    bit=mask&-mask;t=bit.bit_length()-1;mask^=bit;rows[t]|=value
            event['partial_sigma2_pairs']=pc
        ex=Expansion(d['table'],12000);updated=[]
        for i,(s,F) in enumerate(E):
            if ex.table[s][s]==s and ex.product(F,F)==F:F|=ex.product(ex.product(F,rows[i]),F)
            updated.append((s,F))
        try:EE,gs,ts=ex.generate(updated)
        except OverflowError:
            counts['expansion_cap']+=1;event['result']='inconclusive_expansion_cap'
        else:
            R=ex.graph(EE);assert source['pairs']<=R
            tight=tightness_failure(d['table'],d['sigma2_pairs'],R) is None
            event.update(lower_expansion_size=len(EE),old_graph_size=len(source['pairs']),lower_graph_size=len(R),tight=tight)
            event['result']='proved_complete_by_tight_lower_graph' if tight else 'sound_lower_graph_only'
            counts[event['result']]+=1
            pickle.dump({'input':d,'source':source,'rows':rows,'elements':EE,'pairs':R,'tight':tight},
                        (args.output/(path.stem+'-lower.pkl')).open('wb'))
        event.update(seconds=round(time.monotonic()-before,3),counts=dict(counts));print(json.dumps(event),flush=True)
        Expansion.members.cache_clear();Expansion.product.cache_clear()
    print(json.dumps({'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-start,3)}),flush=True)


if __name__=='__main__':main()

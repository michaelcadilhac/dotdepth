#!/usr/bin/env python3
"""Read a sound partial Sigma_2 relation snapshot for an expansion.

These are lower bounds only. An unfinished base oracle never certifies a
negative claim or a maximal-set stopping step of the specified algorithm.
"""
import argparse
import json
from pathlib import Path
import pickle

from full_expansion_sigma1 import Expansion
from sigma3_counterexample_validate import nonidempotent_diagnostic


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('expansion',type=Path)
    p.add_argument('snapshot',type=Path)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--products',action='store_true')
    args=p.parse_args()
    d=pickle.load(args.expansion.open('rb'));E=d['expansions'][-1];n=len(E)
    ex=Expansion(d['input']['table']);old=d['pairs'];rows=[0]*n
    data=args.snapshot.read_bytes();stride=((n+63)//64)*8
    assert len(data)==n*stride,(len(data),n*stride)
    sigma2_count=0
    for s in range(n):
        mask=int.from_bytes(data[s*stride:(s+1)*stride],'little')
        sigma2_count+=mask.bit_count();value=1<<E[s][0]
        while mask:
            bit=mask&-mask;x=bit.bit_length()-1;mask^=bit
            rows[x]|=value
    updated=[];direct=set()
    for i,(s,F) in enumerate(E):
        out=F
        if ex.table[s][s]==s and ex.product(F,F)==F:
            out|=ex.product(ex.product(F,rows[i]),F)
            direct|={(s,t) for t in ex.members(out)}-old
        updated.append((s,out))
    missing,witnesses,uncovered=nonidempotent_diagnostic(ex.table,E,rows,old,E)
    result={'input_size':len(ex.table),'expansion_size':n,'partial_sigma2_pairs':sigma2_count,
            'new_direct_update_pairs':sorted(direct),'new_strong_sandwich_pairs':sorted(missing),
            'strong_ratings_not_dominated':len(uncovered)}
    if args.products:
        EE,gs,ts=ex.generate(updated);new=ex.graph(EE)-old
        result.update(partial_next_expansion_size=len(EE),new_after_products=sorted(new))
    pickle.dump({'expansion':d,'rows':rows,'summary':result,'strong_witnesses':witnesses,
                 'uncovered_ratings':uncovered},args.output.open('wb'))
    words=d['input'].get('words')
    if words:
        def show(pair):
            return [''.join(chr(97+a) for a in words[x]) for x in pair]
        result['first_direct_as_words']=list(map(show,sorted(direct)[:10]))
        result['first_strong_as_words']=list(map(show,sorted(missing)[:10]))
    print(json.dumps(result),flush=True)


if __name__=='__main__':main()

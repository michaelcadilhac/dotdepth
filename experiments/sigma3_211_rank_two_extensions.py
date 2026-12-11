"""Look for loss of an inherited M211 positive pair under a non-guarded extension."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import argparse
import json
import pickle
import random
import subprocess

from full_expansion_fast_search import monoid, write_input
from verify_sigma3_guarded_ideal import first_graph
from sigma3_joint_base_filter import joint_defects


def candidates():
    empty = [-1]*12
    first = empty.copy();first[0]=2
    yield tuple(first)
    proposals=[]
    # Distinct internal indices must both survive. Mix an arrow which is
    # absent in M211 with one already represented there.
    for i,k in combinations(range(6),2):
        for j in range(6):
            for l in range(6):
                if j==l:continue
                g=empty.copy();g[i]=j;g[k]=l;proposals.append(tuple(g))
    random.Random(738517).shuffle(proposals)
    yield from proposals


def source_extensions():
    proposals=[]
    for layer in (range(3,6), range(0,3), range(6,9), range(9,12)):
        for i in range(12):
            if i in layer:continue
            for j in range(12):
                g=[-1]*12
                for x in layer:g[x]=x
                g[i]=j;proposals.append(tuple(g))
    random.Random(992743).shuffle(proposals)
    yield from proposals


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=('rank-two','source'),default='rank-two')
    parser.add_argument('--cases',type=int,default=30)
    args=parser.parse_args()
    bundle=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())
    old=bundle['monoid211']; original=tuple(old['generators']);old_elements=set(old['elements'])
    output=Path(f'proof-search/_archive/research-cache/211-{args.mode}-extensions');output.mkdir(exist_ok=True)
    seen=set()
    for trial,g in enumerate(candidates() if args.mode=='rank-two' else source_extensions()):
        if g in old_elements:continue
        generators=original+(g,)
        raw=monoid(generators,650)
        if raw is None:continue
        elements,table,indices,words,omega=raw
        key=frozenset(elements)
        if key in seen:continue
        seen.add(key)
        n=len(table);folder=proof-search/_archive/f'trial{trial}-{n}';folder.mkdir(exist_ok=True)
        write_input(folder/'base.in',raw)
        with (folder/'base.projection.txt').open('w') as stream:
            print(n,file=stream);print(*range(n),file=stream)
            for row in table:print(*row,file=stream)
        with (folder/'base.jsonl').open('w') as out, (folder/'base.log').open('w') as err:
            proc=subprocess.run(['proof-search/_archive/research-cache/bin/sigma2-projected',
                    folder/'base.in',folder/'base.projection.txt','1500000',
                    folder/'base-positive.json','75'],stdout=out,stderr=err)
        if proc.returncode:
            print(folder,proc.returncode,flush=True)
            continue
        oracle=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])
        graph,_=first_graph(table,oracle)
        index={v:i for i,v in enumerate(elements)}
        old_bound={(index[old['elements'][s]],index[old['elements'][t]]) for s,t in bundle['sigma3_211']}
        defects,checks=joint_defects(table,graph,oracle['maximal_pointed_ratings'])
        data=dict(generators=generators,elements=elements,table=table,generator_indices=indices,words=words,omega=omega)
        pickle.dump({'input':data,'pairs':graph},(folder/'first.pkl').open('wb'))
        report=dict(size=n,first_pairs=len(graph),known_omitted_at_first=sorted(old_bound-graph),
                    new_generator=g,joint_tests=checks,joint_defects=[[e,t,*w] for (e,t),w in sorted(defects.items())])
        (folder/'screen.json').write_text(json.dumps(report,indent=2)+'\n')
        print(folder,len(graph),len(old_bound-graph),len(defects),flush=True)
        if len(seen)>=args.cases:break


if __name__=='__main__':main()

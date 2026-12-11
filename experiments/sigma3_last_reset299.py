"""Refine M299 by tracking which of two letters occurred last."""
import argparse
import json
from pathlib import Path
import pickle
import subprocess

from full_expansion_fast_search import monoid,write_input
from verify_sigma3_guarded_ideal import first_graph
from sigma3_joint_base_filter import joint_defects


def base(folder,generators):
    raw=monoid(generators,1400)
    if raw is None:raise ValueError('input size')
    es,t,indices,words,omega=raw
    folder.mkdir(parents=True,exist_ok=True)
    write_input(folder/'base.in',raw)
    with (folder/'base.projection.txt').open('w') as stream:
        print(len(t),file=stream);print(*range(len(t)),file=stream)
        for row in t:print(*row,file=stream)
    with (folder/'base.jsonl').open('w') as out,(folder/'base.log').open('w') as err:
        proc=subprocess.run(['proof-search/_archive/research-cache/bin/sigma2-projected',
            folder/'base.in',folder/'base.projection.txt','1500000',folder/'base-positive.json','180'],
            stdout=out,stderr=err)
        if proc.returncode:raise ValueError(('base oracle',folder,proc.returncode))
    q=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])
    first,_=first_graph(t,q)
    data=dict(generators=generators,elements=es,table=t,generator_indices=indices,words=words,omega=omega)
    pickle.dump({'input':data,'pairs':first},(folder/'first.pkl').open('wb'))
    return data,first,q


def main():
    old_folder=Path('proof-search/_archive/research-cache/211-source-extensions/trial16-299')
    d=pickle.loads((old_folder/'first.pkl').read_bytes())['input']
    full=pickle.loads((old_folder/'second-lower-graph.pkl').read_bytes())
    original=tuple(d['generators']);idx={v:i for i,v in enumerate(d['elements'])}
    for l,r in [(4,5),(2,3),(0,1),(3,1),(4,6),(0,6),(1,6),(2,6),(3,6),(5,6)]:
        path=Path(f'proof-search/_archive/research-cache/299-last-reset/letters{l}{r}')
        free=tuple(g for i,g in enumerate(original) if i not in (l,r))
        b,old,oq=base(path/'free',free)
        remaining,_=joint_defects(b['table'],old,oq['maximal_pointed_ratings'])
        tags=tuple(g+((12,12) if i==l else (13,13) if i==r else (12,13)) for i,g in enumerate(original))
        a,first,q=base(path/'tagged',tags)
        tagged={v:i for i,v in enumerate(a['elements'])};T=d['table'];lookup=[idx[v] for v in b['elements']]
        p={(lookup[s],lookup[t]) for s,t in old}
        target={(tagged[d['elements'][s]+(12,13)],tagged[d['elements'][t]+(12,13)]) for s,t in p}
        for letter,tag in [(l,(12,12)),(r,(13,13))]:
            g=d['generator_indices'][letter]
            left={(T[s][g],T[t][g]) for s,t in full}
            projected={(T[s][u],T[t][v]) for s,t in left for u,v in p}
            target.update((tagged[d['elements'][s]+tag],tagged[d['elements'][t]+tag]) for s,t in projected)
        assert remaining or first<=target
        missing=target-first
        report={'size':len(a['table']),'first':len(first),'marker_positive':len(target),
                'known_missing_from_first':len(missing),'free_size':len(b['table']),
                'free_graph_size':len(old),'free_joint_defects':len(remaining)}
        (path/'screen.json').write_text(json.dumps(report,indent=2)+'\n')
        pickle.dump(target,(path/'target.pkl').open('wb'))
        print(path.name,report,flush=True)


if __name__=='__main__':main()

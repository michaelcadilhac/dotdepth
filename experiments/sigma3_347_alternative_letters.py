"""Combine the M211 and M347 letter actions inside a single input monoid."""
from pathlib import Path
import json
import pickle
import subprocess

from full_expansion_fast_search import monoid, write_input
from verify_sigma3_guarded_ideal import first_graph
from sigma3_joint_base_filter import joint_defects


def run():
    old=pickle.loads(Path('proof-search/_archive/research-cache/fast-sigma3-targets/347.pkl').read_bytes())['input']
    old_pairs=pickle.loads(Path('proof-search/_archive/research-cache/fast-sigma3-targets/347-verified-upper.pkl').read_bytes())['pairs']
    bundle=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())
    other=bundle['monoid211']
    original=tuple(old['generators'])
    for name,start,stop,values in [
            ('M211',6,12,range(6,12)),('upper-row0-id',6,9,range(6,9)),
            ('upper-row1-id',9,12,range(9,12)),('upper-empty',6,12,[-1]*6),
            ('lower-id',0,6,range(6)),('lower-empty',0,6,[-1]*6)]:
        extra=list(original[0]);extra[start:stop]=values
        generators=original+(tuple(extra),)
        raw=monoid(generators,1200)
        if raw is None:
            continue
        elements,table,indices,words,omega=raw
        n=len(table); folder=Path(f'proof-search/_archive/research-cache/347-alternative-letters/{name}-{n}')
        folder.mkdir(parents=True,exist_ok=True)
        write_input(folder/'base.in',raw)
        with (folder/'base.projection.txt').open('w') as stream:
            print(n,file=stream);print(*range(n),file=stream)
            for row in table:print(*row,file=stream)
        with (folder/'base.jsonl').open('w') as out, (folder/'base.log').open('w') as err:
            proc=subprocess.run(['proof-search/_archive/research-cache/bin/sigma2-projected',
                    folder/'base.in',folder/'base.projection.txt','1500000',
                    folder/'base-positive.json','180'],stdout=out,stderr=err)
        if proc.returncode:
            print(folder,proc.returncode,flush=True)
            continue
        oracle=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])
        graph,_=first_graph(table,oracle)
        index={v:i for i,v in enumerate(elements)}
        old_bound={(index[old['elements'][s]],index[old['elements'][t]]) for s,t in old_pairs}
        if name=='M211':
            assert list(other['generators'])==[tuple(extra),*original[1:]]
            old_bound.update((index[other['elements'][s]],index[other['elements'][t]]) for s,t in bundle['sigma3_211'])
        defects,checks=joint_defects(table,graph,oracle['maximal_pointed_ratings'])
        data=dict(generators=generators,elements=elements,table=table,generator_indices=indices,words=words,omega=omega)
        pickle.dump({'input':data,'pairs':graph},(folder/'first.pkl').open('wb'))
        report=dict(size=n,first_pairs=len(graph),known_omitted_at_first=sorted(old_bound-graph),
                    joint_tests=checks,joint_defects=[[e,t,*w] for (e,t),w in sorted(defects.items())])
        (folder/'screen.json').write_text(json.dumps(report,indent=2)+'\n')
        print(folder,len(graph),len(old_bound-graph),len(defects),flush=True)


if __name__=='__main__':
    run()

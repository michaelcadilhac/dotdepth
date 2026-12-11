"""Combine the M299 obstruction with high-rank first-rating choices."""
import argparse
import json
from pathlib import Path
import pickle
import subprocess

from full_expansion_sigma1 import Expansion
from full_expansion_sigma3 import multiplication_table,write_expansion_table
from sigma3_211_first_embedding import expansion
from verify_sigma3_guarded_ideal import first_graph


def prepare(mask):
    data=pickle.loads(Path('proof-search/_archive/research-cache/211-source-extensions/trial16-299/first.pkl').read_bytes())['input']
    old=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())['monoid211']
    idx={v:i for i,v in enumerate(data['elements'])};emb=[idx[v] for v in old['elements']];inverse={v:i for i,v in enumerate(emb)}
    ex,_,_,gs,_=expansion(old,old['sigma2_pairs'])
    old_g=[(emb[s],sum(1<<emb[t] for t in ex.members(f))) for s,f in gs]
    high=idx[(-1,)*6+(6,7,8)+(-1,)*3];h=data['generator_indices'][-1]
    generators=old_g[:6]+[old_g[6+i] for i in range(2) if mask>>i&1]+[(high,1<<high|1<<h)]
    ne=Expansion(data['table'],3000);items,_,_=ne.generate(generators)
    # Right transitions must use the chosen original generators, including
    # those generated redundantly as unpointed elements.
    pos={x:i for i,x in enumerate(items)}
    transitions=[[pos[ne.multiply(x,y)] for y in generators] for x in items]
    table,indices=multiplication_table(items,generators,transitions)
    assert all(items[v]==ne.multiply(items[s],items[t]) for s,row in enumerate(table) for t,v in enumerate(row))
    for x in range(len(table)):
        y=x
        for _ in range(len(table)):
            if table[y][x]==y:break
            y=table[y][x]
        else:raise ValueError(('periodic input',x))
    folder=Path(f'proof-search/_archive/research-cache/299-high-rank-ratings/mask{mask}-{len(table)}')
    folder.mkdir(exist_ok=True,parents=True)
    write_expansion_table(items,generators,transitions,folder/'base.in')
    pi=[inverse[s] for s,f in items]
    with (folder/'base.projection.txt').open('w') as stream:
        print(len(table),file=stream);print(*range(len(table)),file=stream)
        for row in table:print(*row,file=stream)
    save={'table':table,'generator_indices':indices,'elements':items,'projection211':pi,'old211':old}
    pickle.dump(save,(folder/'input.pkl').open('wb'))
    with (folder/'base.jsonl').open('w') as out,(folder/'base.log').open('w') as err:
        proc=subprocess.run(['proof-search/_archive/research-cache/bin/sigma2-projected',folder/'base.in',
                folder/'base.projection.txt','1500000',folder/'base-positive.json','180'],stdout=out,stderr=err)
        if proc.returncode:
            print(folder,proc.returncode,flush=True);return
    oracle=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])
    graph,_=first_graph(table,oracle);projected={(pi[s],pi[t]) for s,t in graph}
    truth=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())['sigma3_211']
    meta={'size':len(table),'first_graph':len(graph),'projected_first':len(projected),
          'missing_true_projections':sorted(truth-projected)}
    (folder/'first-summary.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(folder,len(graph),len(projected),len(truth-projected),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('masks',type=int,nargs='+')
    for mask in parser.parse_args().masks:prepare(mask)

"""Audit transfer of all inherited M211 graph pairs despite a failed E1 homomorphism."""
import json
from pathlib import Path
import pickle
from sigma3_211_first_embedding import expansion
from full_expansion_sigma1 import Expansion
from sigma3_single_letter_upper import products, upper
from sigma3_joint_base_filter import joint_defects


def main():
    folder=Path('proof-search/_archive/research-cache/211-source-extensions/trial16-299')
    base=json.loads((folder/'no-first-hom-verification.json').read_text())
    assert base['verified']
    d=pickle.loads((folder/'first-full.pkl').read_bytes());new=d['elements'];data=d['input']
    old_bundle=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())
    old=old_bundle['monoid211'];old_pairs=old_bundle['sigma3_211']
    ex,_,es,gs,ts=expansion(old,old['sigma2_pairs'])
    new_ex=Expansion(data['table'])
    idx={v:i for i,v in enumerate(data['elements'])};emb=[idx[v] for v in old['elements']]
    images=[(s,sum(1<<t for t in values)) for s,values in base['forced_generator_images']]
    for (s,f),(r,g) in zip(gs,images,strict=True):
        assert r==emb[s] and (r,g) in new and all(g>>emb[t]&1 for t in ex.members(f))
    reached=[(0,new[0])];seen=set(reached)
    for x,y in reached:
        for i,z in enumerate(images):
            u=ts[x][i],new_ex.multiply(y,z)
            if u not in seen:
                reached.append(u);seen.add(u)
    bad=[(x,y) for x,y in reached if ex.multiply(es[x],es[x])==es[x] and new_ex.multiply(y,y)!=y]
    roots={es[x][0] for x,y in bad}
    assert len(roots)==1
    zero=next(iter(roots))
    assert all(row[zero]==zero for row in old['table']) and set(old['table'][zero])=={zero}
    old_first=ex.graph(es)
    assert all(s!=zero for s,t in old_pairs-old_first)
    inherited={(emb[s],emb[t]) for s,t in old_pairs}
    first=d['pairs']
    lower=first|inherited
    while True:
        add=products(lower,lower,data['table'])-lower
        if not add:break
        lower|=add
    points=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])['maximal_pointed_ratings']
    q={(r,e) for r,b,members in points for e in members}
    bound,sizes=upper(data['table'],data['generator_indices'][-1],inherited,{p for p in q if p[::-1] in q})
    assert lower<=bound
    escapes,checks=joint_defects(data['table'],lower,points,bound)
    pickle.dump(lower,(folder/'second-lower-graph.pkl').open('wb'))
    report={'verified':True,'old_first_size':len(es),'new_first_size':len(new),'paired_states':len(seen),
            'nonidempotent_lifts':len(bad),'only_bad_root':zero,'inherited_pairs_omitted_at_first':len(inherited-first),
            'second_lower_pairs':len(lower),'marker_upper_sizes':sizes,
            'joint_tests':checks,'remaining_defects':[[e,t,*w] for (e,t),w in sorted(escapes.items())]}
    (folder/'relational-transfer-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report,flush=True)


if __name__=='__main__':main()

"""Audit exact last-reset refinement graphs for the M299 obstruction."""
import json
from pathlib import Path
import pickle
from sigma3_211_first_embedding import expansion
from verify_sigma3_joint_base import check_first
from sigma3_joint_base_filter import joint_defects


def load(path):
    return pickle.loads(path.read_bytes())


def main():
    source=Path('proof-search/_archive/research-cache/211-source-extensions/trial16-299')
    origin=load(source/'first.pkl');old=origin['input'];old_graph=load(source/'second-lower-graph.pkl')
    bound=json.loads((source/'relational-transfer-verification.json').read_text())
    assert bound['verified'] and bound['remaining_defects']==[] and len(old_graph)==bound['second_lower_pairs']
    forced=json.loads((source/'no-first-hom-verification.json').read_text())['forced_generator_images']
    old_index={v:i for i,v in enumerate(old['elements'])}
    binary=Path('proof-search/_archive/research-cache/bin/verify-projected-upper')
    for folder in sorted(Path('proof-search/_archive/research-cache/299-last-reset').glob('letters*')):
        l,r=map(int,folder.name[-2:])
        a=load(folder/'tagged/first.pkl')['input'];free=load(folder/'free/first.pkl')['input']
        ft,free_graph,free_q,free_base=check_first(folder/'free',binary)
        bad,_=joint_defects(ft,free_graph,free_q)
        assert not bad
        assert tuple(g for i,g in enumerate(old['generators']) if i not in (l,r))==free['generators']
        t,first,q,base=check_first(folder/'tagged',binary)
        assert a['generators']==tuple(g+((12,12) if i==l else (13,13) if i==r else (12,13)) for i,g in enumerate(old['generators']))
        phi=[old_index[v[:12]] for v in a['elements']]
        tag=[v[12:] for v in a['elements']]
        assert all(phi[u]==old['table'][phi[s]][phi[t]] for s,row in enumerate(a['table']) for t,u in enumerate(row))
        assert {(phi[s],phi[t]) for s,t in first}==origin['pairs']
        ex,_,new,_,_=expansion(a,{(s,t) for s,b,values in q for t in values})
        assert ex.graph(new)==first
        choices={(s,frozenset(v)):[] for s,v in forced}
        for i,(s,f) in enumerate(new):
            members=ex.members(f)
            assert all(tag[v]==tag[s] for v in members)
            key=phi[s],frozenset(phi[v] for v in members)
            if key in choices:choices[key].append(i)
        assert all(choices.values())
        # Free pairs are already available at the identity tag.
        free_indices=[old_index[v] for v in free['elements']]
        fp={(free_indices[s],free_indices[t]) for s,t in free_graph}
        idx={v:i for i,v in enumerate(a['elements'])}
        target={(idx[old['elements'][s]+(12,13)],idx[old['elements'][t]+(12,13)]) for s,t in fp}
        assert target<=first
        for letter,final_tag in [(l,(12,12)),(r,(13,13))]:
            g=old['generator_indices'][letter];T=old['table']
            left={(T[s][g],T[t][g]) for s,t in old_graph}
            pairs={(T[s][u],T[t][v]) for s,t in left for u,v in fp}
            target.update((idx[old['elements'][s]+final_tag],idx[old['elements'][t]+final_tag]) for s,t in pairs)
        assert first<=target and target==load(folder/'target.pkl')
        report={'size':len(t),'first':len(first),'exact':len(target),'second_round_pair_gain':len(target-first),
                'first_expansion_size':len(new),'old_forced_generator_lift_counts':[len(v) for v in choices.values()],
                'free_pairs':len(free_graph),'first_base':base,'free_base':free_base}
        (folder/'last-reset-verification.json').write_text(json.dumps(report,indent=2)+'\n')
        print(folder.name,len(first),len(target),flush=True)


if __name__=='__main__':main()

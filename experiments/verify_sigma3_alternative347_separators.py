"""Check inherited six-state separators for escaped first-graph terms."""
from collections import defaultdict
import json
from pathlib import Path
import pickle
from verify_sigma3_target_separator347 import step
from verify_sigma3_joint_base import check_first
from sigma3_joint_base_filter import joint_defects


def verify(folder):
    table,graph,points,base=check_first(folder,Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
    data=pickle.loads((folder/'first.pkl').read_bytes())['input']
    escapes,_=joint_defects(table,graph,points)
    found={}
    # Inverse image of the proven old Sigma3 language under letter substitutions.
    for extra in (-1,0,1,2,3,4,5):
        for layer in range(4):
            reached=[(0,layer)];seen=set(reached)
            for s,q in reached:
                for a,g in enumerate(data['generator_indices']):
                    old_a=a if a<6 else extra
                    nxt=(table[s][g],step(q,old_a) if old_a>=0 else q)
                    if nxt not in seen:
                        seen.add(nxt);reached.append(nxt)
            states=defaultdict(set)
            for s,q in reached:states[s].add(q)
            for e,t in escapes:
                if 5 not in states[e] and states[t]=={5}:
                    found.setdefault((e,t),(extra,layer))
    return {'size':len(table),'first_pairs':len(graph),'base':base,'joint_defects':len(escapes),
            'separated':[[e,t,*w] for (e,t),w in sorted(found.items())],
            'unresolved':sorted(set(escapes)-set(found))}


if __name__=='__main__':
    for saved in sorted(Path('proof-search/_archive/research-cache/347-alternative-letters').glob('*/first.pkl')):
        folder=saved.parent
        r=verify(folder)
        (folder/'joint-separators-verification.json').write_text(json.dumps(r,indent=2)+'\n')
        print(folder,r['joint_defects'],len(r['unresolved']),flush=True)

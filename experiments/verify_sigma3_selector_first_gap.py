"""Verify first-graph exclusions via an explicit separator and relaxed elementary steps."""
import json
from pathlib import Path
import pickle
from sigma3_late_selector347 import OUT


def reach(start,edges):
    seen={start}
    pending=[start]
    for s in pending:
        for t in edges[s]:
            if t not in seen:
                seen.add(t)
                pending.append(t)
    return seen


def marker(state,a):
    # Last p is absent, open with monitor state 0/1/dead, closed good/bad, or malformed.
    if a==6:  # p
        return 1
    if state in (1,2,3):
        if a<6:
            return 2 if (state,a)==(1,0) else 1 if (state,a)==(2,1) else 3
        if a==9:  # o
            return 4 if state==1 else 5
        return 6
    return state


def check(folder):
    data=pickle.loads((folder/'input.pkl').read_bytes())
    table,gs,ids,elements=data['table'],data['generators'],data['generator_indices'],data['elements']
    n=len(elements)
    degree=len(gs[0])
    edges=[{g[s] for g in gs if g[s]>=0} for s in range(degree)]
    reverse=[{s for s in range(degree) if t in edges[s]} for t in range(degree)]
    classes=[reach(i,edges)&reach(i,reverse) for i in range(3)]
    before,after=classes[1:]
    corridor=reach(1,edges)&reach(2,reverse)
    transit=corridor-before-after
    assert transit and not before&after
    # Match the explicit Sigma_2 separator against ALL words admitting the indicated paths.
    accepted={0,1,2,3,5}
    reached=[]
    for start in [0,1]:
        pairs=[(start,0)]
        seen_pairs=set(pairs)
        for q,status in pairs:
            for a,g in enumerate(gs):
                if g[q]>=0:
                    nxt=g[q],marker(status,a)
                    if nxt not in seen_pairs:
                        seen_pairs.add(nxt)
                        pairs.append(nxt)
        reached.append(seen_pairs)
    assert all(status in accepted for q,status in reached[0] if q in classes[0])
    assert all(status not in accepted for q,status in reached[1] if q in transit)
    # A true base Pi2 comparison must share the h-occurrence bit in some two fibers.
    possible_masks=[0]*n
    work=[(0,False)]
    seen=set(work)
    for s,flag in work:
        possible_masks[s] |= 1<<flag
        for a,g in enumerate(ids):
            z=table[s][g],flag or a==8
            if z not in seen:
                seen.add(z)
                work.append(z)
    keeps=[any(z[p] in classes[0] for p in classes[0]) for z in elements]
    crosses=[any(z[p] in after for p in before) for z in elements]
    assert not any(a and b for a,b in zip(keeps,crosses,strict=True))
    tested=0
    source_ids=[s for s in range(n) if table[s][s]==s and keeps[s]]
    for s in source_ids:
        for r in range(n):
            if possible_masks[s]&possible_masks[r]:
                tested+=1
                assert not crosses[table[table[s][r]][s]]
    x,y=data['witness']['X'],data['witness']['Y']
    assert elements[x][0]==0 and elements[y][1]==2
    report=dict(size=n,pair=[x,y],scc_sizes=list(map(len,classes)),transit_states=sorted(transit),
                separator_products=[len(pairs) for pairs in reached],
                eligible_scalar_idempotents=len(source_ids),relaxed_sandwiches_checked=tested,
                diagonal_crossings=0,relaxed_sandwich_crossings=0,verified_first_graph_omission=True)
    (folder/'first-gap-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


if __name__=='__main__':
    print(json.dumps([check(OUT),check(OUT/'conditional')]))

"""Finite two-path bounds used by the selector second-graph exclusion proof."""
from collections import defaultdict
import json
from pathlib import Path
import pickle
import numpy as np
from sigma3_late_selector347 import BASE,OUT as OLD_OUT
from sigma3_three_round_selector347 import OUT as NEW_OUT
from verify_sigma3_selector_first_gap import reach


def monitor(status,letter,alphabet,first):
    p,q,h,o=map(alphabet.index,'pqho')
    trigger=q if first else p
    if letter==trigger and (not first or status==0):
        return 1
    if status not in (1,2,3):
        return status
    if letter<p:
        ch=alphabet[letter]
        if 'u' in alphabet:
            if ch not in 'uv':return status
            aa,bb='u','v'
        else:
            aa,bb='a','b'
        return 2 if (status,ch)==(1,aa) else 1 if (status,ch)==(2,bb) else 3
    if letter==o:return 4 if status==1 else 5
    return 6


def monitor_states(gens,alphabet,starts,ends,first):
    states=[(s,0) for s in starts]
    seen=set(states)
    for s,k in states:
        for a,g in enumerate(gens):
            if g[s]>=0:
                target=g[s],monitor(k,a,alphabet,first)
                if target not in seen:
                    states.append(target)
                    seen.add(target)
    return {k for s,k in states if s in ends},len(states)


def check(folder):
    data=pickle.loads((folder/'input.pkl').read_bytes())
    original=pickle.loads(BASE.read_bytes())['input']
    alpha,gs,ids=data['original_alphabet'],data['generators'],data['generator_indices']
    p,q,h,o=map(alpha.index,'pqho')
    table=np.asarray(data['table'],dtype=np.int16)
    values=np.asarray(data['elements'],dtype=np.int16)
    n,degree=values.shape
    # Paths and the two independently expressible Sigma_2 separators.
    moves=[{g[i] for g in gs if g[i]>=0} for i in range(degree)]
    reverse=[{i for i in range(degree) if j in moves[i]} for j in range(degree)]
    c0,c1,c2=[reach(i,moves)&reach(i,reverse) for i in range(3)]
    corridor=reach(1,moves)&reach(2,reverse)
    transit=corridor-c1-c2
    tail=reach(gs[q][4],moves)&transit
    front=transit-tail
    a,st0=monitor_states(gs,alpha,[0],c0,False)
    b,st1=monitor_states(gs,alpha,[1],transit,False)
    c,st2=monitor_states(gs,alpha,c0,{0},True)
    d,st3=monitor_states(gs,alpha,front,{2},True)
    assert a<={0,1,2,3,5} and b=={4}
    assert c<={0,5} and d=={4}
    # Possible gate-content masks and projection of the auxiliary gate-free monoid.
    masks=[0]*n
    states=[(0,0)]
    visited=set(states)
    for s,k in states:
        masks[s]|=1<<k
        for a,g in enumerate(ids):
            target=int(table[s,g]),k|(1<<(a-p) if a>=p else 0)
            if target not in visited:
                states.append(target)
                visited.add(target)
    with_h=sum(1<<k for k in range(16) if k&4)
    has_h=[bool(k&with_h) for k in masks]
    lacks_h=[bool(k&(~with_h)) for k in masks]
    oldg=original['generator_indices']
    pure={0:0}
    queue=[0]
    for s in queue:
        for a,g in enumerate(ids[:p]):
            pos=int(table[s,g])
            z=original['table'][pure[s]][oldg[a] if a<6 else 28]
            if pos not in pure:
                pure[pos]=z
                queue.append(pos)
            assert pure[pos]==z
    assert {i for i,k in enumerate(masks) if k&1}==set(pure)
    assert all(masks[i]==1 for i in pure)
    assert min(len({v for v in values[i] if v>=0}) for i in pure)>max(
        len({v for v in g if v>=0}) for g in gs[p:])
    pi=defaultdict(set)
    for r,s in original['sigma2_pairs']:pi[s].add(r)
    # Check that every gate-bearing path starting in the final q workspace and
    # ending in it is impossible; an h-free word cannot reach it from the pre-side.
    for i,mp in enumerate(values):
        if i not in pure:
            assert all(mp[s] not in tail for s in tail)
        if lacks_h[i]:
            assert all(mp[s] not in c2|tail for s in c1)
    # Scalar E0 sandwiches, and the relation recording possible alternative state
    # actions of each first generator. Correlation may be dropped within one
    # rating since distinct members may be selected for our two paths.
    stays0=[any(mp[j] in c0 for j in c0) for mp in values]
    crosses=[any(mp[j] in c2 for j in c1) for mp in values]
    assert not any(a and b for a,b in zip(stays0,crosses,strict=True))
    def relation(images):
        return tuple(frozenset(v for v in set(images[:,i].tolist()) if v>=0)
                     for i in range(degree))
    typed={(relation(values[[g]]),a==h) for a,g in enumerate(ids)}
    loose=0
    joint=0
    for e in range(n):
        if table[e,e]!=e:continue
        if stays0[e]:
            possible=[r for r in range(n) if (has_h[e] and has_h[r]) or (lacks_h[e] and lacks_h[r])]
            targets=set(table[table[e,possible],e].tolist())
            assert not any(crosses[v] for v in targets)
            loose+=len(possible)
        if not any(values[e,i]>=0 for i in c1):continue
        if e in pure:
            allowed=[r for r in pure if pure[r] in pi[pure[e]]]
        else:
            allowed=[r for r in range(n) if masks[e]&masks[r]]
        targets=sorted(set(table[table[e,allowed],e].tolist())|{e})
        typed.add((relation(values[targets]),has_h[e]))
        joint+=len(allowed)
    # Joint A/B path compatibility, regardless of scalar root.
    plain={moves for moves,_ in typed}
    square=[(i,j) for i in sorted(c1) for j in sorted(corridor)]
    adj={}
    for s,t in square:
        dest=set()
        for row in plain:
            for i in row[s]&c1:
                for j in row[t]&corridor:
                    dest.add((i,j))
        adj[s,t]=dest
    reached=[(i,j) for i in sorted(c1) for j in sorted(c1)]
    seen=set(reached)
    for pt in reached:
        for z in adj[pt]-seen:
            reached.append(z)
            seen.add(z)
    assert not any(j in c2 for _,j in reached)
    # A jointly iterable first rating on C1,C2 has no generator spelling with a
    # letter that forces h. Test a marked edge for lying on any closed walk.
    side=[(i,j) for i in sorted(c1) for j in sorted(c2)]
    index={z:i for i,z in enumerate(side)}
    edges=[set() for _ in side]
    marked=set()
    for pos,(s,t) in enumerate(side):
        for row,flag in typed:
            for i in row[s]&c1:
                for j in row[t]&c2:
                    dest=index[i,j]
                    edges[pos].add(dest)
                    if flag:marked.add((pos,dest))
    assert all(i not in reach(j,edges) for i,j in marked)
    x,y=data['witness']['X'],data['witness']['Y']
    assert values[x,0]==0 and values[y,1]==2
    report=dict(size=n,pair=[x,y],scc_sizes=list(map(len,[c0,c1,c2])),
                suffix_workspace=sorted(tail),prefix_suffix_products=[st0,st1,st2,st3],
                pure_size=len(pure),relaxed_first_scalar_sandwiches=loose,
                first_rating_approximation_sandwiches=joint,first_path_relation_types=len(plain),
                first_marked_relation_types=len(typed),joint_starts=len(c1)**2,
                first_joint_reachable=len(reached),first_joint_post_endpoints=0,
                joint_cycle_states=len(side),marked_edges=len(marked),marked_edges_on_cycle=0,
                verified_second_graph_omission=True)
    (folder/'second-gap-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


if __name__=='__main__':
    print(json.dumps([check(OLD_OUT/'conditional'),check(NEW_OUT)]))

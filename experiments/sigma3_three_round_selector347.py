"""Generate the twelve-letter selector with a guarded M347 core and a third-round repair."""
from collections import defaultdict
import json
from pathlib import Path
import pickle
from full_expansion_fast_search import monoid
from sigma3_late_selector347 import BASE

OUT=Path('proof-search/_archive/research-cache/347-three-round-selector')
ALPHABET='abcdefuvpqho'


def core_test(original,src,strict_bridge=False):
    states=[(2,0)]
    index={states[0]:0}
    rows,accept=[],[]
    for x,y in states:
        accept.append(x==2 if src==1 else y==2 if src==2 or strict_bridge else (y==2 or x==4))
        row=[]
        for g in original:
            nxt=g[x] if x>=0 else -1,g[y] if y>=0 else -1
            if nxt not in index:
                index[nxt]=len(states)
                states.append(nxt)
            row.append(index[nxt])
        rows.append(row)
    partition=list(map(int,accept))
    while True:
        types,new={},[]
        for s,row in enumerate(rows):
            key=accept[s],tuple(partition[t] for t in row)
            if key not in types:
                types[key]=len(types)
            new.append(types[key])
        if new==partition:
            break
        partition=new
    empty=partition[index[-1,-1]]
    reps=[partition.index(s) for s in range(len(types))]
    return [[partition[t] for t in rows[s]]+[empty,empty] for s in reps],[accept[s] for s in reps]


def build(original,strict_bridge=False):
    actions=[{} for _ in ALPHABET]
    pos=5
    for kind in range(3):
        for src in range(5):
            if kind==2:
                if src==4:
                    continue
                rows,ok=core_test(original,src,strict_bridge) if src else ([[0]*8],[True])
            else:
                if src>2 and (kind!=1 or src!=4):
                    continue
                rows=[[0]*6+[1,2],[1]*6+[2,0],[2]*8]
                ok=[True,False,False]
            actions[8+kind][src]=pos
            for j,(row,valid) in enumerate(zip(rows,ok,strict=True)):
                for a,t in enumerate(row):
                    actions[a][pos+j]=pos+t
                if kind==2:
                    end={0:0,1:1,2:2,3:4}[src] if valid else -1
                elif valid:
                    end=[3,2][kind] if src==[1,4][kind] else -1
                else:
                    end=src if src<3 else -1
                if end>=0:
                    actions[11][pos+j]=end
            pos+=len(rows)
    return [tuple(g.get(q,-1) for q in range(pos)) for g in actions]


def main():
    old=pickle.loads(BASE.read_bytes())
    original=old['input']
    old_table=original['table']
    gs=build(original['generators'])
    elements,table,ids,words,omega=monoid(gs,limit=6000)
    def prod(*xs):
        i=0
        for g in xs:
            i=table[i][g]
        return i
    u,v,p,q,h,o=ids[6:]
    for letter in (u,v,p,q,h,o):
        assert table[letter][letter]!=letter
    # a..f-only words give a copy of M347, independently identified by paired evaluation.
    part={0:0};pending=[0]
    for s in pending:
        for i in range(6):
            z=table[s][ids[i]]
            oldz=old_table[part[s]][original['generator_indices'][i]]
            if z not in part:
                part[z]=oldz
                pending.append(z)
            assert part[z]==oldz
    assert len(part)==len(set(part.values()))==347
    # The entire non-old part is an ideal: testing every left/right generator product suffices.
    outside=set(range(len(table)))-set(part)
    assert set(ids[6:])<=outside
    assert all(table[s][g] in outside and table[g][s] in outside for s in outside for g in ids)
    # All gate-free words have an M347 projection; u,v act there as the old zero.
    pure={0:0};que=[0]
    for s in que:
        for a,g in enumerate(ids[:8]):
            target=table[s][g]
            old_target=old_table[pure[s]][original['generator_indices'][a] if a<6 else 28]
            if target not in pure:
                pure[target]=old_target
                que.append(target)
            assert pure[target]==old_target
    pure_rank=min(len({q for q in elements[s] if q>=0}) for s in pure)
    gate_rank=max(len({q for q in g if q>=0}) for g in gs[8:])
    assert pure_rank>gate_rank
    A={i for i,g in enumerate(original['elements']) if g[2]==2}
    C={i for i,g in enumerate(original['elements']) if g[0]==2 or g[2]==4}
    B={i for i,g in enumerate(original['elements']) if g[0]==2}
    assert not(A&C) and B=={160} and 166 in C
    def hits(F,S):
        return [s for s in S if F>>s&1]
    assert not any(hits(F,A) and hits(F,C) for _,F in old['expansions'][1])
    jr,jF=old['source'][98]
    assert old['source'][98] in old['expansions'][2]
    assert jr==28 and {i for i in range(347) if jF>>i&1}=={28,151,160}
    assert old['projected_pi2_rows'][98]>>166&1
    old_ids={old_id:new_id for new_id,old_id in part.items()}
    cores={z:prod(h,old_ids[z],o) for z in {28,151,160,166}}
    L=omega[prod(u,v)]
    R=prod(L,u,L)
    ar,al,br,bl=prod(p,R,o),prod(p,L,o),prod(q,R,o),prod(q,L,o)
    x=prod(ar,cores[28],br)
    f_left=prod(ar,cores[151],br)
    g_right=prod(ar,cores[160],br)
    first_y=prod(al,cores[160],bl)
    third_y=prod(al,cores[166],bl)
    full={prod(ar,cores[z],br) for z in (28,151,160)}
    assert full=={x,f_left,g_right}
    assert {table[s][t] for s in full for t in full}==full and table[x][x]==x
    assert first_y==third_y==prod(f_left,third_y,g_right)
    def edges(s):
        return {q:r for q,r in enumerate(elements[s]) if r>=0}
    assert edges(x)=={0:0} and edges(third_y)=={1:2}
    assert edges(f_left)=={0:0,1:1} and edges(g_right)=={0:0,2:2}
    terms=dict(X=x,Y=third_y,f_left=f_left,g_right=g_right,old_source=98,old_middle=166,
               core_values=cores,V_E2=[x,sorted(full)])
    OUT.mkdir(exist_ok=True,parents=True)
    data=dict(generators=gs,elements=elements,table=table,generator_indices=ids,words=words,omega=omega,
              witness=terms,original_alphabet=ALPHABET)
    (OUT/'input.pkl').write_bytes(pickle.dumps(data))
    result=dict(size=len(table),degree=len(gs[0]),table_entries=len(table)**2,old_guarded_elements=len(part),
                gate_free_elements=len(pure),pure_rank_min=pure_rank,gate_rank_max=gate_rank,terms=terms,
                targeted_E3_member=True)
    (OUT/'third-lower-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()

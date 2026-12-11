"""Generate an outer target consuming both alternatives of the late M347 rating."""
import json
from pathlib import Path
import pickle
from full_expansion_fast_search import monoid

BASE = Path('proof-search/_archive/sigma3-347-invariant-data.pkl')
OUT = Path('proof-search/_archive/research-cache/347-late-selector')


def predicate(old_generators, kind):
    states = [(2,0)]
    index = {states[0]:0}
    transitions,accepting = [],[]
    for x,y in states:
        A,B = x==2,y==2
        assert not (A and B)
        accepting.append(A if kind==1 else B)
        row=[]
        for g in old_generators:
            target = g[x] if x>=0 else -1,g[y] if y>=0 else -1
            if target not in index:
                index[target]=len(states)
                states.append(target)
            row.append(index[target])
        transitions.append(row)
    partition = list(map(int,accepting))
    while True:
        types,new = {},[]
        for s,row in enumerate(transitions):
            key = accepting[s],tuple(partition[t] for t in row)
            if key not in types:
                types[key]=len(types)
            new.append(types[key])
        if new==partition:
            break
        partition = new
    reps = [partition.index(i) for i in range(len(set(partition)))]
    return [[partition[t] for t in transitions[i]] for i in reps],[accepting[i] for i in reps]


def build(old_generators, conditional_bridge=False):
    actions = [{} for _ in range(10)]
    start = 5
    for kind in range(3):
        for src in range(5):
            if kind==2:
                if src==4:
                    continue
                rows,ok = (predicate(old_generators,min(src,2)) if src in (1,2) or (conditional_bridge and src==3)
                               else ([[0]*6],[True]))
            else:
                if src>2 and (kind!=1 or src!=4):
                    continue
                rows = [[1,2,2,2,2,2],[2,0,2,2,2,2],[2]*6]
                ok = [True,False,False]
            actions[6+kind][src]=start
            for q,(row,valid) in enumerate(zip(rows,ok,strict=True)):
                for a,r in enumerate(row):
                    actions[a][start+q]=start+r
                if kind==2:
                    end = {0:0,1:1,2:2,3:4}[src] if valid else -1
                elif valid:
                    end = [3,2][kind] if src==[1,4][kind] else -1
                else:
                    end = src if src<3 else -1
                if end>=0:
                    actions[9][start+q]=end
            start += len(rows)
    return [tuple(g.get(s,-1) for s in range(start)) for g in actions]


def main(conditional_bridge=False):
    old = pickle.loads(BASE.read_bytes())
    original = old['input']
    old_elements = original['elements']
    A = {i for i,v in enumerate(old_elements) if v[2]==2}
    B = {i for i,v in enumerate(old_elements) if v[0]==2}
    assert not A&B and B=={160}
    def hits(F,ids):
        return sorted(i for i in ids if F>>i&1)
    def both(E):
        return [i for i,(s,F) in enumerate(E) if hits(F,A) and hits(F,B)]
    assert both(old['expansions'][1])==[]
    both_terminal=both(old['source'])
    assert both_terminal==[98,192,277,444,493,495]
    for i in both_terminal:
        s,F=old['source'][i]
        assert s==28 and hits(F,A)==[151] and hits(F,B)==[160]
        assert hits(old['projected_pi2_rows'][i],A)==[151] and not hits(old['projected_pi2_rows'][i],B)
    gs=build(original['generators'],conditional_bridge)
    elements,table,ids,words,omega=monoid(gs,limit=3100)
    a,b,c,d,e,f,p,q,h,o=ids
    def prod(*xs):
        y=0
        for x in xs:
            y=table[y][x]
        return y
    L=omega[prod(a,b)]
    R=prod(L,a,L)
    ar,al,br,bl=prod(p,R,o),prod(p,L,o),prod(q,R,o),prod(q,L,o)
    loop=tuple(s if s<3 else -1 for s in range(len(gs[0])))
    assert elements[ar]==elements[br]==loop
    def restricted(edges):
        arrows=dict(edges)
        return tuple(arrows.get(s,-1) for s in range(len(gs[0])))
    assert elements[al]==restricted([(1,3)]) and elements[bl]==restricted([(4,2)])
    core=[]
    for old_value,edges in [(28,[(0,0)]+([] if conditional_bridge else [(3,4)])),
                            (151,[(0,0),(1,1)]+([] if conditional_bridge else [(3,4)])),
                            (160,[(0,0),(2,2),(3,4)])]:
        # Every old word with this value has these two predicate outcomes.
        cval=prod(h,*(ids[j] for j in original['words'][old_value]),o)
        assert elements[cval]==restricted(edges)
        core.append(cval)
    k,k1,k2=core
    v=prod(ar,k,br)
    left,right=omega[prod(ar,k1,br)],omega[prod(ar,k2,br)]
    U=prod(al,k2 if conditional_bridge else k,bl)
    x,y=omega[v],prod(left,U,right)
    assert (len(elements),x,y,left,right)==((3078,147,2122,53,1857) if conditional_bridge else (2684,594,870,366,1717))
    assert elements[x]==restricted([(0,0)]) and elements[y]==restricted([(1,2)])
    # Bind external macro possibilities for all words, not just stored shortest witnesses.
    free=[0]
    seen={0}
    for s in free:
        for i in ids[:6]:
            t=table[s][i]
            if t not in seen:
                seen.add(t)
                free.append(t)
    macros=[sorted({prod(entry,v,o) for v in free}) for entry in [p,q,h]]
    assert list(map(len,macros))==[2,2,3]
    assert set(macros[2])==set(core)
    nongate_rank_min = min(len({q for q in elements[s] if q>=0}) for s in free)
    gate_rank_max = max(len({q for q in action if q>=0}) for action in gs[6:])
    assert nongate_rank_min > gate_rank_max
    # Synchronized pure-letter evaluation certifies the projection to old M347.
    sync = [(0,0)]
    visited_sync = set(sync)
    projection = {}
    for new_id,old_id in sync:
        assert projection.setdefault(new_id,old_id)==old_id
        for ng,og in zip(ids[:6],original['generator_indices'],strict=True):
            z=table[new_id][ng],original['table'][old_id][og]
            if z not in visited_sync:
                visited_sync.add(z)
                sync.append(z)
    assert len(set(projection.values()))==347
    scalar_stabs = [[s for s in range(len(table)) if table[s][s]==s and
                     (table[s][y]==y if before else table[y][s]==y)] for before in (True,False)]
    assert scalar_stabs==[sorted({0,ar,left}),sorted({0,ar,right})]
    terms=dict(X=x,Y=y,f_left=left,g_right=right,U=U,V=v,core=core)
    content=[(0,0)]
    seen_content=set(content)
    for s,mask in content:
        for i,g in enumerate(ids):
            z=table[s][g],mask|1<<i
            if z not in seen_content:
                seen_content.add(z)
                content.append(z)
    h_flags={j:sorted({bool(mask & (1<<8)) for s,mask in content if s==j})
             for j in [0,ar,left,right,x]}
    assert h_flags=={0:[False],ar:[False],left:[True],right:[True],x:[True]}
    folder = OUT/'conditional' if conditional_bridge else OUT
    folder.mkdir(exist_ok=True,parents=True)
    data=dict(generators=gs,elements=elements,table=table,generator_indices=ids,words=words,omega=omega,
              witness=terms,original_alphabet='abcdefpqho')
    (folder/'input.pkl').write_bytes(pickle.dumps(data))
    result=dict(size=len(elements),degree=len(gs[0]),table_entries=len(elements)**2,content_states=len(content),
                terms=terms,entry_macro_values=macros,old_first_ratings_meeting_AB=0,
                nongate_rank_min=nongate_rank_min,gate_rank_max=gate_rank_max,gate_free_projection_size=len(projection),
                scalar_stabilizers=scalar_stabs,core_gate_flags=h_flags,
                old_terminal_ratings_meeting_AB=both_terminal,old_terminal_B_row_hits_for_each=[])
    (folder/'design-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
    main(True)

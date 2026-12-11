"""Generate and validate the eight-letter M1419 nested-gate input."""
from collections import deque
import json
from pathlib import Path
import pickle
from full_expansion_fast_search import monoid
from sigma3_trace_controls211 import OLD, trim, witness

OUT = Path('proof-search/_archive/research-cache/211-nested-gate')


def build(original):
    inner = trim(original,[])
    copies = [[2,5,8,11],list(range(12)),[2,5,8,11]]
    states = [(0,i) for i in range(12)]
    states += [(layer,i) for layer,group in enumerate(copies,1) for i in group]
    location = {s:i for i,s in enumerate(states)}
    generators = []
    for a in range(8):
        row = []
        for layer,i in states:
            target = None
            if a<6:
                q = original[a][i] if layer==0 else inner[a][i]
                if layer==0 and a==0:
                    q = -1
                target = layer,q
            elif a==6 and layer==0 and 3<=i<=5:
                target = i-2,5
            elif a==7 and layer and i==5:
                target = 0,layer+2
            elif a==7 and layer==2 and i==4:
                target = 0,3
            row.append(location.get(target,-1))
        generators.append(tuple(row))
    return states,generators


def main():
    old = pickle.loads(OLD.read_bytes())['input']
    states,gs = build(old['generators'])
    elements,table,ids,words,omega = monoid(gs,limit=1500)
    def p(*seq):
        x=0
        for a in seq:
            x=table[x][a]
        return x
    a,b,c,d,e,f,entry,exit_gate = ids
    inner = witness(table,[a,b,c,d,e,f],omega)
    K,S = p(entry,inner['X'],exit_gate),p(entry,inner['Y'],exit_gate)
    h,h1 = p(c,K,e),p(c,S,e)
    P = omega[p(d,h,b,f)]
    P1 = p(P,d,h1,b,f,P)
    Q,C,C1 = omega[p(e,b,c,d,f)],p(d,b,h,f),p(d,b,h1,f)
    middle = p(Q,d,Q,b,Q,c,Q)
    U = p(P,Q,b,Q)
    V,G = p(P,C,C,P,middle),p(P1,C1,C1,P,middle)
    X,Y = omega[V],p(omega[V],U,omega[G])
    assert (len(elements),K,S,X,Y,U,V,omega[G]) == (1419,43,137,570,75,75,570,679)
    # Deleting both gates gives no route from outer state 4 to outer state 3.
    accessible = {4}
    while extra := {g[q] for g in gs[:6] for q in accessible if g[q]>=0} - accessible:
        accessible |= extra
    assert 3 not in accessible
    gate_free = [0]
    gate_free_seen = {0}
    for v in gate_free:
        for g in ids[:6]:
            target = table[v][g]
            if target not in gate_free_seen:
                gate_free_seen.add(target)
                gate_free.append(target)
    macro_values = {p(entry,v,exit_gate) for v in gate_free}
    assert macro_values == {K,S,elements.index(tuple([-1]*len(states)))}
    assert all(omega[i] == table[omega[i]][i] for i in range(len(table)))
    pending = deque([(0,0)])
    content = {(0,0)}
    while pending:
        i,mask = pending.popleft()
        for a,g in enumerate(ids):
            z = table[i][g],mask|1<<a
            if z not in content:
                content.add(z)
                pending.append(z)
    terms = dict(inner=inner,K=K,Kprime=S,X=X,Y=Y,U=U,V=V,g=omega[G])
    OUT.mkdir(exist_ok=True,parents=True)
    data = dict(generators=gs,elements=elements,table=table,generator_indices=ids,words=words,
                omega=omega,witness=terms,states=states,original_alphabet='abcdefio')
    (OUT/'input.pkl').write_bytes(pickle.dumps(data))
    result = dict(size=len(elements),degree=len(states),live_edges=sum(q>=0 for g in gs for q in g),
                  terms=terms,table_entries=len(elements)**2,content_states=len(content),
                  gate_free_reachable_from_4=sorted(accessible),gate_macro_values=sorted(macro_values))
    (OUT/'design-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

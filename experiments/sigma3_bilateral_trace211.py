"""Build the nine-letter bilateral witness and check its only possible stabilizers."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import pickle

from full_expansion_fast_search import monoid

BASE = Path('proof-search/_archive/research-cache/211-rank-two-extensions/old-211-stages.pkl')
OUT = Path('proof-search/_archive/research-cache/211-bilateral-trace')
LETTERS = 'abcdefzkj'
DUAL = [6, 1, 3, 2, 5, 4, 0, 8, 7]
POSITIONS = [2,14,24,25,26,41,53,63,64,65,80,92,102,103,104,119,131,141,142,143]
# Each listed position is x*12+y for a pair of original M211 states.
GENERATORS = [
    (-1, 0, -1, -1, -1, 5, 6, 7, 8, 9, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1),
    (1, -1, -1, 2, 4, -1, -1, -1, 6, -1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19),
    (5, 6, 7, 8, 9, -1, -1, -1, -1, -1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19),
    (-1, -1, -1, -1, -1, 0, 1, 2, 3, 4, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19),
    (10, 11, 12, 13, 14, 15, 16, 17, 18, 19, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1),
    (-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    (-1, -1, 3, -1, -1, 5, 6, 7, 8, 9, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1),
    (1, -1, -1, 3, 4, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 15, 16, 17, 18, 19),
    (-1, 1, -1, 2, 4, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 15, 16, 17, 18, 19),
]
OLD_GENERATORS = [(1,24),(2,2),(3,4),(4,3),(5,6),(6,5),(24,1),(2,18),(18,2)]


def witness(product, omega, dual, generators, shared_b_in_q=True):
    a,b,c,d,e,f,z,k,j = generators
    A, B = omega(product(e,c,f)), omega(product(e,d,f))
    L = product(d,A,a,B,c)
    R = product(d,A,c,A,a,B,d,B,c)
    H, H1 = product(c,omega(R),e), product(c,omega(R),L,omega(R),e)
    D, C, C1 = product(d,H,k,f), product(d,k,H,f), product(d,k,H1,f)
    P = omega(product(D,dual(D)))
    B0 = product(e,b,c,d,f) if shared_b_in_q else product(e,c,d,f)
    Q = omega(product(B0,dual(B0)))
    P1 = product(P,d,H1,k,f,dual(D),P)
    U = product(P,Q,b,Q,P)
    mid = product(Q,d,Q,b,Q,c,Q)
    V = product(P,C,C,P,mid,P,dual(C),dual(C),P)
    G = product(P1,C1,C1,P,mid,P,dual(C),dual(C),P)
    X, f_left, g_right = omega(V), omega(dual(G)), omega(G)
    return dict(X=X, Y=product(f_left,U,g_right), f_left=f_left, g_right=g_right, U=U, V=V)


def main():
    old = pickle.loads(BASE.read_bytes())
    original, graph = old['input'], old['pairs']
    assert len(graph) == 731
    old_table = original['table']
    elements, table, gen_ids, words, omega = monoid(GENERATORS)
    size = len(elements)
    index = {x:i for i,x in enumerate(elements)}
    flip = [POSITIONS.index((s%12)*12+s//12) for s in POSITIONS]

    def dual(i):
        result = [-1]*len(flip)
        for q,r in enumerate(elements[i]):
            if r >= 0:
                assert result[flip[r]] == -1
                result[flip[r]] = flip[q]
        return index[tuple(result)]

    def product(*xs):
        s = 0
        for x in xs:
            s = table[s][x]
        return s

    assert all(dual(g) == gen_ids[DUAL[a]] for a,g in enumerate(gen_ids))
    assert all(omega[s] == table[omega[s]][s] for s in range(size))
    terms = witness(product, omega.__getitem__, dual, gen_ids)
    x,y,f,g = (terms[n] for n in ('X','Y','f_left','g_right'))
    assert (size,x,y,f,g) == (431,313,64,222,212)
    assert table[f][y] == table[y][g] == y
    assert table[x][y] != y and table[y][x] != y
    # Synchronized free-word image into M211 x M211^op x M431.
    fibers = defaultdict(set)
    triples = [(0,0,0)]
    visited = set(triples)
    for a,b,s in triples:
        fibers[s].add((a,b))
        for (c,d),letter in zip(OLD_GENERATORS,gen_ids,strict=True):
            target = old_table[a][c],old_table[d][b],table[s][letter]
            if target not in visited:
                visited.add(target)
                triples.append(target)
    possible = [s for s in range(size) if table[s][s] == s and
                any((a,c) in graph and (b,d) in graph
                    for a,b in fibers[x] for c,d in fibers[s])]
    left = [s for s in possible if table[s][y] == y]
    right = [s for s in possible if table[y][s] == y]
    assert (len(triples),left,right) == (2559,[f],[g])
    content_states = [(0,0)]
    seen = set(content_states)
    for s,mask in content_states:
        for i,a in enumerate(gen_ids):
            target = table[s][a],mask|(1<<i)
            if target not in seen:
                seen.add(target)
                content_states.append(target)
    # Files in this folder are an input and witness, never an expansion checkpoint.
    OUT.mkdir(parents=True,exist_ok=True)
    data = dict(generators=GENERATORS, elements=elements, table=table, generator_indices=gen_ids,
                words=words, omega=omega, original_alphabet=LETTERS, witness=terms)
    inp = OUT / 'input.pkl'
    inp.write_bytes(pickle.dumps(data))
    result = dict(size=size, degree=len(POSITIONS), alphabet=LETTERS, live_edges=sum(q>=0 for gen in GENERATORS for q in gen),
                  terms=terms, input_table_entries=size**2, content_states=len(content_states),
                  source_preimages=sorted(fibers[x]), synchronized_states=len(triples),
                  upper_idempotent_comparisons=possible, left_stabilizers=left,right_stabilizers=right,
                  input_sha256=hashlib.sha256(inp.read_bytes()).hexdigest(),
                  old_bundle_sha256=hashlib.sha256(BASE.read_bytes()).hexdigest())
    (OUT / 'design-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

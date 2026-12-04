"""Verify the bilateral cap-2 refinements without computing any new pair oracle."""
from collections import defaultdict
import hashlib
import json
import pickle
from full_expansion_fast_search import monoid
from sigma3_bilateral_trace211 import BASE, DUAL, GENERATORS, LETTERS, OLD_GENERATORS, OUT, witness


def make_generators(global_tag):
    generators = []
    for a,g in enumerate(GENERATORS):
        decorated = []
        for s,q in enumerate(g):
            upper_removed = global_tag and a == 1 and s >= 10
            inc = int(a == 1 and s == 4)
            for tag in range(3):
                decorated.append(-1 if q < 0 or upper_removed else 3*q+min(2,tag+inc))
        if global_tag:
            decorated.extend(60+min(2,tag+(a==1)) for tag in range(3))
        generators.append(tuple(decorated))
    return generators


def test(global_tag):
    old = pickle.loads(BASE.read_bytes())
    original,graph = old['input'],old['pairs']
    old_table = original['table']
    gs = make_generators(global_tag)
    elements,table,ids,words,omega = monoid(gs)
    size = len(elements)

    def paired_product(*seq):
        x,y = 0,0
        for a,b in seq:
            x,y = table[x][a],table[b][y]
        return x,y

    def paired_omega(z):
        return omega[z[0]],omega[z[1]]

    terms = witness(paired_product, paired_omega, lambda z:z[::-1],
                    [(a,ids[DUAL[i]]) for i,a in enumerate(ids)], shared_b_in_q=not global_tag)
    terms = {label:t[0] for label,t in terms.items()}
    x,y,f,g,u,v = (terms[n] for n in ('X','Y','f_left','g_right','U','V'))
    assert (size,x,y,f,g,u,v) == ((816,248,421,615,607,66,255) if global_tag else (527,359,65,241,230,65,360))
    assert table[f][y] == table[y][g] == y and table[x][y] != y and table[y][x] != y
    assert (elements[x][27]%3,elements[y][24]%3,elements[u][24]%3,elements[v][27]%3)==(2,0,0,1)
    assert v != table[v][v] and omega[v]==x
    if global_tag:
        assert [elements[i][60]-60 for i in (x,y,f,g,u,v)]==[2,2,2,2,1,1]
    fibers = defaultdict(set)
    triples = [(0,0,0)]
    visited = set(triples)
    for a,b,s in triples:
        fibers[s].add((a,b))
        for (c,d),letter in zip(OLD_GENERATORS,ids,strict=True):
            target = old_table[a][c],old_table[d][b],table[s][letter]
            if target not in visited:
                visited.add(target)
                triples.append(target)
    possible = [s for s in range(size) if table[s][s] == s and
                (not global_tag or elements[s][60]==62) and
                any((a,c) in graph and (b,d) in graph
                    for a,b in fibers[x] for c,d in fibers[s])]
    left = [s for s in possible if table[s][y] == y]
    right = [s for s in possible if table[y][s] == y]
    assert left == [f] and right == [g]
    folder = OUT / f'counter-{size}'
    folder.mkdir(exist_ok=True,parents=True)
    data = dict(generators=gs,elements=elements,table=table,generator_indices=ids,words=words,
                omega=omega,witness=terms,original_alphabet=LETTERS)
    inp = folder/'input.pkl'
    inp.write_bytes(pickle.dumps(data))
    result = dict(size=size, degree=len(gs[0]), terms=terms, global_b_cap=2 if global_tag else None,
                  local_b_cap=2,local_source_target=[2,0],synchronized_states=len(triples),
                  upper_left=left,upper_right=right,source_preimages=len(fibers[x]),
                  input_sha256=hashlib.sha256(inp.read_bytes()).hexdigest())
    (folder/'design-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__ == '__main__':
    print(json.dumps([test(False),test(True)],indent=2))

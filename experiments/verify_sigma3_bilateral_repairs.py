"""Check the first-expansion ratings used in the three bilateral target repairs."""
from collections import defaultdict
import json
import pickle
from sigma3_bilateral_trace211 import BASE, DUAL, OLD_GENERATORS, OUT


def check(n,old):
    folder = OUT if n == 431 else OUT / f'counter-{n}'
    data = pickle.loads((folder/'input.pkl').read_bytes())
    table, elements, gs = data['table'],data['elements'],data['generator_indices']
    terms,omega = data['witness'],data['omega']
    assert all(table[g][g] != g for g in gs)

    def paired(mul,one):
        def product(*seq):
            x,y = one,one
            for a,b in seq:
                x,y = mul(x,a),mul(b,y)
            return x,y
        return product

    pm = paired(lambda x,y:table[x][y],0)
    gs_dual = [(g,gs[DUAL[i]]) for i,g in enumerate(gs)]
    a,b,c,d,e,f,z,k,j = gs_dual
    A = tuple(omega[q] for q in pm(e,c,f))
    B = tuple(omega[q] for q in pm(e,d,f))
    L = pm(d,A,a,B,c)
    R = pm(d,A,c,A,a,B,d,B,c)
    assert R[0]==R[1] and table[R[0]][R[0]]==R[0]
    root = R[0]

    old_table = old['table']
    sigma2 = set(map(tuple,old['sigma2_pairs']))
    fibers = defaultdict(set)
    triples = [(0,0,0)]
    visited = set(triples)
    for x,y,s in triples:
        fibers[s].add((x,y))
        for (u,v),letter in zip(OLD_GENERATORS,gs,strict=True):
            target = old_table[x][u],old_table[v][y],table[s][letter]
            if target not in visited:
                visited.add(target)
                triples.append(target)
    upper = {table[table[root][i]][root] for i in range(len(table)) if
             (n!=816 or elements[i][60]==60) and
             any((c0,a0) in sigma2 and (d0,b0) in sigma2
                 for a0,b0 in fibers[root] for c0,d0 in fibers[i])}
    # L <=Σ₂ R and their reversals give the two individual idempotent update members.
    lower = {root,*(table[table[root][i]][root] for i in L)}
    # The first update at a diagonal idempotent is itself idempotent.
    # Directly deriving the zero target by products is also valid in the Π₂ row.
    while extra := {table[x][y] for x in lower for y in lower} - lower:
        lower |= extra
    assert upper == lower
    q = root,frozenset(lower)

    def emul(left,right):
        x,F = left
        y,G = right
        return table[x][y],frozenset(table[a][b] for a in F for b in G)

    one = 0,frozenset({0})
    m = paired(emul,one)

    def stable(value):
        history = set()
        power = value
        while power not in history:
            history.add(power)
            nxt = m(power,value)
            if nxt == power:
                return power
            power = nxt
        raise AssertionError('The indicated term does not stabilize')

    diagonals = [(g,frozenset({g})) for g in gs]
    a,b,c,d,e,f,z,k,j = [(g,diagonals[DUAL[i]]) for i,g in enumerate(diagonals)]
    H = m(c,(q,q),e)
    D,C = m(d,H,k,f),m(d,k,H,f)
    P = stable(m(D,D[::-1]))
    B0 = m(e,c,d,f) if n==816 else m(e,b,c,d,f)
    Q = stable(m(B0,B0[::-1]))
    U = m(P,Q,b,Q,P)[0]
    middle = m(Q,d,Q,b,Q,c,Q)
    V = m(P,C,C,P,middle,P,C[::-1],C[::-1],P)[0]
    power = emul(V,V)
    assert emul(power,V) == power == emul(power,power)
    f,g = terms['f_left'],terms['g_right']
    assert power[0]==terms['X'] and {f,g}<=power[1]
    assert U[0]==terms['U'] and table[table[f][U[0]]][g]==terms['Y']
    assert table[f][f]==f and table[g][g]==g
    return dict(size=n,inner_update=[root,sorted(lower)],U=[U[0],sorted(U[1])],
                V=[V[0],sorted(V[1])],V_squared=[power[0],sorted(power[1])],
                V_squared_equals_V_cubed=True,stabilizers=[f,g],changed_middle=terms['Y'],
                true_pair_in_ordinary_round_two=[power[0],terms['Y']])


if __name__ == '__main__':
    old = pickle.loads(BASE.read_bytes())['input']
    reports = [check(n,old) for n in (431,527,816)]
    (OUT/'ordinary-repairs.json').write_text(json.dumps(reports,indent=2)+'\n')
    print(json.dumps(reports))

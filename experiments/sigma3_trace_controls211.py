"""Generate and evaluate six-letter controls for the bilateral witness experiment."""
import json
from pathlib import Path
import pickle
from full_expansion_fast_search import monoid

OUT = Path('proof-search/_archive/research-cache/211-bilateral-trace')
OLD = Path('proof-search/_archive/research-cache/211-rank-two-extensions/old-211-stages.pkl')
CAPPED = Path('proof-search/_archive/research-cache/211-capped-counter/cap4-411/input.pkl')


def trim(original, filters):
    # The surviving 5-to-5 and 5-to-4 witness runs never read a on the upper shelf.
    gs = list(original)
    gs[0] = tuple(q if s < 6 else -1 for s,q in enumerate(gs[0]))
    previous = sorted({p for p,a,states in filters})
    tags = [-1,*previous]
    reject = {(p,a,s) for p,a,states in filters for s in states}
    return [tuple(-1 if q < 0 or (p,a,s) in reject else
                  len(tags)*q + (tags.index(a) if a in previous else 0)
                  for s,q in enumerate(g) for p in tags) for a,g in enumerate(gs)]


def disjoint(first, second):
    degree = len(first[0])
    return [tuple(g)+tuple(-1 if s<0 else degree+s for s in h)
            for g,h in zip(first,second,strict=True)]


def witness(table, generators, omega):
    def m(*seq):
        v = 0
        for g in seq:
            v = table[v][g]
        return v
    a,b,c,d,e,f = generators
    A,B = omega[m(e,c,f)],omega[m(e,d,f)]
    L,R = m(d,A,a,B,c),m(d,A,c,A,a,B,d,B,c)
    K = omega[R]
    h,h1 = m(c,K,e),m(c,K,L,K,e)
    P = omega[m(d,h,b,f)]
    P1 = m(P,d,h1,b,f,P)
    Q = omega[m(e,b,c,d,f)]
    U = m(P,Q,b,Q)
    T = m(Q,d,Q,b,Q,c,Q)
    C,C1 = m(d,b,h,f),m(d,b,h1,f)
    V,G = m(P,C,C,P,T),m(P1,C1,C1,P,T)
    X,g = omega[V],omega[G]
    return dict(X=X,Y=m(X,U,g),f_left=X,g_right=g,U=U,V=V)


def main():
    old = pickle.loads(OLD.read_bytes())['input']['generators']
    capped = pickle.loads(CAPPED.read_bytes())['generators']
    pruned = trim(old,[])
    aa = (0,0,(3,4,5))
    da = (3,0,(1,))
    families = {187:pruned,395:disjoint(old,pruned),779:disjoint(capped,pruned),
                297:trim(old,[aa]),468:trim(old,[aa,da])}
    expected = {187:(137,32),395:(351,192),779:(613,676),297:(268,114),468:(323,115)}
    summaries = []
    OUT.mkdir(exist_ok=True,parents=True)
    for n,gs in families.items():
        elements,table,ids,words,omega = monoid(gs)
        assert len(elements)==n
        t = witness(table,ids,omega)
        assert (t['X'],t['Y'])==expected[n]
        record = dict(size=n,degree=len(gs[0]),terms=t)
        summaries.append(record)
        path = OUT / f'control-{n}.pkl'
        path.write_bytes(pickle.dumps(dict(generators=gs,elements=elements,table=table,
                                         generator_indices=ids,words=words,omega=omega,witness=t)))
    (OUT/'control-verification.json').write_text(json.dumps(summaries,indent=2)+'\n')
    print(json.dumps(summaries))


if __name__ == '__main__':
    main()

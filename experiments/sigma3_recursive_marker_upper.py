"""Generate a Sigma3 pair upper by first/last cuts on every subalphabet."""
from collections import defaultdict
from sigma3_single_letter_upper import products


def recursive_upper(table,generators,points,initial=None):
    q=defaultdict(set)
    for s,b,values in points:
        q[b].update((s,t) for t in values)
    refined={};all_pairs={};counts={}
    for b in sorted(q,key=lambda x:(x.bit_count(),x)):
        cur={p for p in q[b] if p[::-1] in q[b]}
        if initial is not None:
            cur.intersection_update(initial[b])
        proper=set()
        c=b
        while c:
            c=(c-1)&b
            proper.update(refined.get(c,()))
        old={}
        for i,g in enumerate(generators):
            if b>>i&1:
                a=all_pairs[b^(1<<i)]
                pr=products(a,{(g,g)},table);su=products({(g,g)},a,table)
                old[i]=(pr,su,products(pr,a,table))
        while True:
            start=len(cur)
            for pr,su,base in old.values():
                inside=proper|cur
                cur.intersection_update(base|products(products(pr,inside,table),su,table))
            if len(cur)==start:break
        refined[b]=cur
        all_pairs[b]=proper|cur
        counts[b]=len(cur)
    return all_pairs[(1<<len(generators))-1],refined,counts

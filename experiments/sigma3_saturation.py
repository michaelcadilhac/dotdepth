"""Pointed-imprint saturation for Sigma_3 = PBPol(AT).

Implements Theorem 7.11 of Thomas Place, Separating regular languages
with two quantifier alternations (LMCS 2018), using maximal ratings.
A Found exception is a sound witness even when a size bound is reached.
A completed result reports whether every required subset was considered.

The nested rule uses idempotent powers of ALL maximal inner ratings with
idempotent outer coordinate. This accounts for smaller idempotents hidden
by antichain pruning: if F <= E and F^2 = F, then F <= E^omega.
Power witnesses are recorded using ordinary multiplication steps, so the
existing independent derivation checker needs no additional trusted rule.
"""
from collections import defaultdict
from functools import lru_cache


class Found(Exception):pass

def sigma3(T,states,allowed,cap=15000,roundcap=30,subset_cap=18,seeds=(),cache_size=None):
 n=len(T)
 # Bounding these memoized operations changes only recomputation and memory
 # use.  Large inner-product keys otherwise persist through every round.
 @lru_cache(maxsize=cache_size)
 def el(E):return tuple(i for i in range(n) if E>>i&1)
 @lru_cache(maxsize=cache_size)
 def ps(E,F):
    out=0
    for s in el(E):
        for t in el(F):out|=1<<T[s][t]
    return out
 def canon(E):
    rows=defaultdict(set)
    for s,F in E:
        if any(F|G==G for G in rows[s]):continue
        rows[s]={G for G in rows[s] if F|G!=F};rows[s].add(F)
    return frozenset((s,F) for s,row in rows.items() for F in row)
 @lru_cache(maxsize=cache_size)
 def pm(E,F):return canon((T[s][t],ps(G,H)) for s,G in E for t,H in F)
 @lru_cache(maxsize=cache_size)
 def le(E,F):return all(any(s==t and G|H==H for t,H in F) for s,G in E)
 S=defaultdict(set);U=defaultdict(set);sw={};uw={};sver=0;uver=0
 max_rating_size=0;subset_exhaustive=True;stable=False
 nested_power_steps=0
 def adds(s,b,F,reason):
    nonlocal sver
    if any(F|G==G for G in S[s,b]):return False
    for t in el(F):
        if (s,t) not in allowed:raise Found((s,t),(s,b,F),reason,dict(S),dict(U),sw,uw)
    S[s,b]={G for G in S[s,b] if F|G!=F};S[s,b].add(F);sver+=1;sw[s,b,F]=reason
    return True
 def addu(r,b,E,reason):
    nonlocal uver
    if any(le(E,F) for F in U[r,b]):return False
    U[r,b]={F for F in U[r,b] if not le(F,E)};U[r,b].add(E);uver+=1
    # A hidden power may already have an explicit multiplication proof.
    # Preserve it: overwriting with a nested proof could create a cycle.
    uw.setdefault((r,b,E),reason)
    return True
 def inner_omega(r,b,E):
    nonlocal nested_power_steps
    power=E
    seen=set()
    while pm(power,power)!=power:
        if power in seen:raise ValueError('No idempotent inner power')
        seen.add(power)
        following=pm(power,E)
        key=(r,b,following)
        if key not in uw:
            uw[key]=('mul',(r,b,power),(r,b,E))
            nested_power_steps+=1
        power=following
    return power
 for s,b in states:
    adds(s,b,1<<s,('init',));addu(s,b,frozenset({(s,1<<s)}),('init',))
 # Optional externally certified pointed imprints, e.g. common-source
 # ratings from a sound expansion. They accelerate the lower search;
 # their certificates must be checked separately from this saturation.
 for s,b,F in seeds:
    adds(s,b,F,('certified_seed',))
 for rnd in range(roundcap):
    versions=sver,uver
    sl=[(s,b,F) for (s,b),row in S.items() for F in row];i=0
    while i<len(sl):
        s,b,F=sl[i];i+=1
        if F not in S[s,b]:continue
        # Every trivial point is initially present. Process each mixed
        # product from its nontrivial endpoint, including endpoints later
        # in the worklist. Trivial/trivial products are already initial.
        for t,c,G in ([] if F==1<<s else sl[:]):
            if G not in S[t,c]:continue
            for x,y,H,left,right in [(T[s][t],b|c,ps(F,G),(s,b,F),(t,c,G)),(T[t][s],b|c,ps(G,F),(t,c,G),(s,b,F))]:
                if adds(x,y,H,('mul',left,right)):sl.append((x,y,H))
        if len(sl)>cap*4:raise OverflowError('S')
    ul=[(r,b,E) for (r,b),row in U.items() for E in row];i=0
    while i<len(ul):
        r,b,E=ul[i];i+=1
        if E not in U[r,b]:continue
        for e,G in E:
            max_rating_size=max(max_rating_size,G.bit_count())
            if T[e][e]!=e:continue
            F=G
            while F:
                if ps(F,F)==F:adds(e,b,ps(ps(F,(1<<r)|1),F),('pbpol',(r,b,E),(e,F)))
                if G.bit_count()>subset_cap:
                    subset_exhaustive=False
                    break
                F=(F-1)&G
        if T[r][r]==r:
            power=inner_omega(r,b,E)
            SB=canon((s,F) for (s,c),row in S.items() if c==b for F in row)
            F=pm(pm(power,SB),power)
            if addu(r,b,F,('nested',(r,b,power),SB)):ul.append((r,b,F))
        for t,c,F in ([] if E==frozenset({(r,1<<r)}) else ul[:]):
            if F not in U[t,c]:continue
            for x,y,G,left,right in [(T[r][t],b|c,pm(E,F),(r,b,E),(t,c,F)),(T[t][r],b|c,pm(F,E),(t,c,F),(r,b,E))]:
                if addu(x,y,G,('mul',left,right)):ul.append((x,y,G))
        if len(ul)>cap*4:raise OverflowError('U')
    if versions==(sver,uver):
        stable=True
        break
 return {
     'pairs': {(s,t) for (s,b),row in S.items() for F in row for t in el(F)},
     'S': dict(S), 'U': dict(U), 'S_proofs': sw, 'U_proofs': uw,
     'S_size':sum(map(len,S.values())), 'U_size':sum(map(len,U.values())),
     'rounds':rnd+1, 'stable':stable, 'subset_exhaustive':subset_exhaustive,
     'max_rating_size':max_rating_size, 'nested_power_steps':nested_power_steps,
     'nested_power_rule':True,
 }

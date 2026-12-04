"""Screen a proposed Sigma3 graph using the joint Pol(AT) image of U.

Every PBPol inner rating is bounded by the graph and by one joint base
rating of the outer root. An idempotent subset survives all square prunings.
Returned defects are candidates, with no assertion of a positive derivation.
"""
from collections import defaultdict


def joint_defects(table, graph, base_ratings, upper=None):
    rows = defaultdict(set)
    for s, t in graph:
        rows[s].add(t)
    defects = {}
    tested = 0
    for r, content, members in base_ratings:
        q = set(members)
        for e in members:
            if table[e][e] != e:
                continue
            support = rows[e] & q
            # A fixed point G=GG is a subset of every successive support.
            while True:
                reduced = support & {table[u][v] for u in support for v in support}
                if reduced == support:
                    break
                support = reduced
            targets = {table[table[u][r]][v] for u in support for v in support}
            for t in targets - rows[e]:
                if upper is None or (e,t) in upper:
                    defects.setdefault((e,t),(r,content,tuple(sorted(support))))
            tested += 1
    return defects,tested

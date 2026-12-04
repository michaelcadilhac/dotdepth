"""A graph upper based on product closure and joint imprints at exact content."""
from collections import defaultdict, deque


def compute(table, letters, points, upper=None):
    basis=[(g,1<<i,g) for i,g in enumerate(letters)]
    Q=defaultdict(set)
    for r,b,values in points:
        Q[b].update((r,e) for e in values)
    admissible={b:{p for p in row if p[::-1] in row} for b,row in Q.items()}
    if upper is not None:
        admissible={b:row&upper[b] for b,row in admissible.items()}
    rounds=[]
    while True:
        reached={(0,0,0)}
        queue=deque(reached)
        while queue:
            s,b,t=queue.popleft()
            for u,c,v in basis:
                dest=(table[s][u],b|c,table[t][v])
                if dest not in reached:
                    reached.add(dest);queue.append(dest)
        rows=defaultdict(set)
        for s,b,t in reached:
            if (s,t) in admissible[b]:
                rows[s,b].add(t)
        extra=set()
        for r,b,members in points:
            q=set(members)
            for e in members:
                if table[e][e]!=e:continue
                k=rows[e,b]&q
                while True:
                    reduced=k & {table[u][v] for u in k for v in k}
                    if k==reduced:break
                    k=reduced
                targets={table[table[u][r]][v] for u in k for v in k}
                extra.update((e,b,t) for t in targets if t not in rows[e,b] and (e,t) in admissible[b])
        rounds.append((len(reached),len(basis),len(extra)))
        if not extra:
            graph={(s,t) for (s,b),r in rows.items() for t in r}
            return graph,rows,rounds
        basis.extend(sorted(extra))


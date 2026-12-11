"""Frame a known first-stage M211 omission as a pair at absorbing zero."""
import json
from pathlib import Path
import pickle
from full_expansion_fast_search import monoid
from verify_sigma3_guarded_ideal import first_graph
from sigma3_last_reset299 import base


def main():
    old=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())['monoid211']
    T=old['table'];n=len(T);source=88;target=150
    assert (source,target) not in old['trivial_sigma3_pairs']
    # Cayley states carry the old product. The three fresh states are an input,
    # an accepting terminal and another terminal. No gate leaves either terminal.
    entry,accept,other=n,n+1,n+2
    gs=[tuple(row[g] for row in T)+(entry,accept,other) for g in old['generator_indices']]
    enter=tuple(0 if i==entry else -1 for i in range(n+3))
    leave=tuple(-1 if i>=n or i==source else accept if i==target else other for i in range(n+3))
    folder=Path('proof-search/_archive/research-cache/211-zero-frame')
    a,first,q=base(folder,tuple(gs)+(enter,leave));els=a['elements'];t=a['table']
    idx={v:i for i,v in enumerate(els)}
    emb=[idx[tuple(row[m] for row in T)+(entry,accept,other)] for m in range(n)]
    s,h=a['generator_indices'][-2:]
    e=t[t[s][emb[source]]][h];u=t[t[s][emb[target]]][h]
    assert set(els[e])=={-1} and u!=e
    assert (e,u) not in first
    print(len(t),len(first),(e,u),flush=True)
    (folder/'zero-first.json').write_text(json.dumps({'size':len(t),'first':len(first),
              'source_old_pair':[source,target],'zero_pair':[e,u],'missing_at_first':True,
              'old_embedding':emb,'enter':s,'leave':h},indent=2)+'\n')


if __name__=='__main__':main()

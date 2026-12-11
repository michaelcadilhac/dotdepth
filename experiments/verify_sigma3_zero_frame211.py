"""Audit framing an old first omission at an actual absorbing zero."""
import pickle
from pathlib import Path
import json
from verify_sigma3_joint_base import check_first


def main():
    folder=Path('proof-search/_archive/research-cache/211-zero-frame')
    t,first,q,base=check_first(folder,Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
    data=pickle.loads((folder/'first.pkl').read_bytes())['input']
    note=json.loads((folder/'zero-first.json').read_text())
    bundle=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())
    m=bundle['monoid211'];old=m['table'];emb=note['old_embedding'];n=len(old)
    s,h=data['generator_indices'][-2:];e,z=note['source_old_pair']
    source,accepted=note['zero_pair'];identity=tuple(range(n+3))
    assert data['elements'][0]==identity
    assert data['elements'][s]==tuple(0 if i==n else -1 for i in identity)
    assert data['elements'][h]==tuple(-1 if i>=n or i==e else n+1 if i==z else n+2 for i in identity)
    for x,i in enumerate(emb):
        assert data['elements'][i]==tuple(row[x] for row in old)+identity[n:]
    assert all(t[emb[x]][emb[y]]==emb[v] for x,row in enumerate(old) for y,v in enumerate(row))
    assert all((u in set_emb)==(x in set_emb and y in set_emb) for set_emb in (set(emb),)
               for x,row in enumerate(t) for y,u in enumerate(row))
    assert set(t[source])=={source} and all(row[source]==source for row in t)
    def framed(graph):
        out={(source,source)}
        for x,y in graph:
            a,b=emb[x],emb[y]
            out.update([(a,b),(t[s][a],t[s][b]),(t[a][h],t[b][h]),(t[t[s][a]][h],t[t[s][b]][h])])
        return out
    assert first==framed(m['trivial_sigma3_pairs'])
    final=framed(bundle['sigma3_211'])
    assert (source,accepted) in final-first
    assert (e,z) in bundle['sigma3_211']-m['trivial_sigma3_pairs']
    assert t[t[s][emb[e]]][h]==source and t[t[s][emb[z]]][h]==accepted
    report={'size':len(t),'first':len(first),'exact_second_graph':len(final),'first_gain':len(final-first),
            'zero_first_gain':sorted([u for x,u in final-first if x==source]),
            'old_pair':[e,z],'framed_pair':[source,accepted],'base':base}
    (folder/'zero-frame-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report['first'],report['exact_second_graph'],report['zero_first_gain'])


if __name__=='__main__':main()

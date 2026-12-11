"""Find homomorphisms from E1(M211) into E1 of larger inputs.

Preserved letters dominate the embedded old ratings and have the same
first coordinates. Such a homomorphism transfers every old E2 rating
into the downset of the new E2 by lifting its positive Pi2 premises.
"""
from pathlib import Path
import argparse
import pickle
import json
from full_expansion_sigma1 import Expansion
from sigma3_counterexample_validate import minimize_generators


def expansion(data, pairs):
    t=data['table'];ex=Expansion(t,30000);row=[0]*len(t)
    for r,s in pairs:row[s]|=1<<r
    initial=[(s,1<<s|ex.product(ex.product(1<<s,row[s]),1<<s)) if t[s][s]==s else (s,1<<s) for s in range(len(t))]
    el,gens,trans=ex.generate(initial)
    gens,trans=minimize_generators(gens,trans)
    return ex,initial,el,gens,trans


def attempt(source,new,initial,ex,generators,trans,old,embed):
    es,gs,ts=source
    def lift(x):
        s,f=x
        v=0
        while f:
            bit=f&-f;f^=bit;v|=1<<embed[bit.bit_length()-1]
        return embed[s],v
    target=set(new);expected=[lift(x) for x in es]
    if set(expected)<=target:
        return {'kind':'literal','source_size':len(es),'target_size':len(new)}
    for mode in ('actual-first-updates','prefer-literal'):
        images=[initial[embed[s]] if mode=='actual-first-updates' or lift((s,f)) not in target else lift((s,f)) for s,f in gs]
        val={0:new[0]};order=[0];bad=None
        for i in order:
            for a,j in enumerate(ts[i]):
                y=ex.multiply(val[i],images[a])
                if j in val:
                    if val[j]!=y:bad=(i,a,j);break
                else:val[j]=y;order.append(j)
            if bad is not None:break
        if bad is None:
            assert len(val)==len(es) and all(y in target and y[0]==expected[i][0] and expected[i][1]&~y[1]==0 for i,y in val.items())
            return {'kind':mode,'source_size':len(es),'target_size':len(new),'image_size':len(set(val.values()))}
    return {'kind':'unsettled','source_size':len(es),'target_size':len(new),'literally_absent':len(set(expected)-target)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',nargs='?',type=Path,default=Path('proof-search/_archive/research-cache/211-rank-two-extensions'))
    args=parser.parse_args()
    old=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())['monoid211']
    _,_,oldels,oldgens,oldtrans=expansion(old,old['sigma2_pairs'])
    for p in sorted(args.folder.glob('*/screen.json')):
        meta=json.loads(p.read_text());folder=p.parent
        if not meta['known_omitted_at_first']:continue
        d=pickle.loads((folder/'first.pkl').read_bytes());a=d['input']
        idx={g:i for i,g in enumerate(a['elements'])};embed=[idx[g] for g in old['elements']]
        oracle=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])
        ex,initial,els,gs,ts=expansion(a,oracle['projected_sigma2_pairs'])
        assert ex.graph(els)==d['pairs']
        r=attempt((oldels,oldgens,oldtrans),els,initial,ex,gs,ts,old,embed)
        (folder/'old-first-transfer.json').write_text(json.dumps(r,indent=2)+'\n')
        print(folder.name,r,flush=True)
        if r['kind']=='unsettled':
            d.update(elements=els,generators=gs,transitions=ts)
            pickle.dump(d,(folder/'first-full.pkl').open('wb'))


if __name__=='__main__':main()

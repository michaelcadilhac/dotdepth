"""Upper-bound pairs after adding a letter by first/last marker decomposition."""
from pathlib import Path
import pickle
import json


def products(left,right,table):
    return {(table[x][u],table[y][v]) for x,y in left for u,v in right}


def upper(table,g,old,initial):
    marker={(g,g)}
    left=products(old,marker,table)
    right=products(marker,old,table)
    base=old|products(left,old,table)
    current=set(initial)
    sizes=[len(current)]
    while True:
        candidates=products(products(left,current,table),right,table)
        following=current & (base|candidates)
        if following==current:break
        current=following;sizes.append(len(current))
    return current,sizes


def main():
    bundle=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes());old=bundle['monoid211']
    for case in sorted(Path('proof-search/_archive/research-cache/211-rank-two-extensions').glob('*/screen.json')):
        folder=case.parent;d=pickle.loads((folder/'first.pkl').read_bytes());a=d['input'];t=a['table']
        idx={g:i for i,g in enumerate(a['elements'])};embed=[idx[g] for g in old['elements']]
        known={(embed[s],embed[t]) for s,t in bundle['sigma3_211']}
        oracle=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])
        q=set(map(tuple,oracle['projected_sigma2_pairs']));z={p for p in q if p[::-1] in q}
        final,sizes=upper(t,a['generator_indices'][-1],known,z)
        if (folder/'second-lower-graph.pkl').exists():lower=pickle.loads((folder/'second-lower-graph.pkl').read_bytes())
        else:
            lower=d['pairs']|known
            # Compute the multiplicative closure of these two submonoids.
            while True:
                add=products(lower,lower,t)-lower
                if not add:break
                lower|=add
        assert lower<=final
        defects=json.loads((folder/'second-lower.json').read_text())['joint_defects'] if (folder/'second-lower.json').exists() else json.loads(case.read_text())['joint_defects']
        filtered=[(e,t) for e,t,*_ in defects if (e,t) in final]
        report={'lower':len(lower),'upper_sizes':sizes,'remaining':len(final-lower),
                'surviving_joint_defects':filtered}
        (folder/'single-letter-upper.json').write_text(json.dumps(report,indent=2)+'\n')
        print(folder.name,len(final-lower),len(filtered),flush=True)


if __name__=='__main__':main()

"""Audit the new rank-two cases, using the previously established M211 result."""
import argparse
import json
from pathlib import Path
import pickle
from sigma3_single_letter_upper import products, upper
from sigma3_joint_base_filter import joint_defects
from sigma3_211_first_embedding import expansion
from verify_sigma3_joint_base import check_first


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',nargs='?',type=Path,default=Path('proof-search/_archive/research-cache/211-rank-two-extensions'))
    root=parser.parse_args().folder
    history=pickle.loads(Path('proof-search/_archive/research-cache/211-rank-two-extensions/old-211-stages.pkl').read_bytes())
    old=history['input'];old_e1=history['expansions'][1]
    old_graph={(s,t) for s,f in history['expansions'][2] for t in range(211) if f>>t&1}
    expected=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())['sigma3_211']
    assert len(old_e1)==763 and old_graph==expected and len(old_graph)==731
    _,_,old_es,old_gens,old_trans=expansion(old,old['sigma2_pairs'])
    assert old_es==old_e1
    for case in sorted(root.glob('*/screen.json')):
        folder=case.parent
        data=pickle.loads((folder/'first.pkl').read_bytes())['input']
        table,first,points,base=check_first(folder,Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
        assert data['generators'][:-1]==tuple(old['generators'])
        new_index={v:i for i,v in enumerate(data['elements'])}
        embed=[new_index[v] for v in old['elements']]
        assert all(table[embed[s]][embed[t]]==embed[u] for s,row in enumerate(old['table']) for t,u in enumerate(row))
        old_in_new={(embed[s],embed[t]) for s,t in old_graph}
        q={(r,e) for r,b,values in points for e in values}
        transfer_method='already present'
        if old_in_new<=first:
            lower=first
        else:
            new_ex,updates,new_e1,_,_=expansion(data,q)
            lifted={(embed[s],sum(1<<embed[t] for t in range(211) if f>>t&1)) for s,f in old_e1}
            if lifted<=set(new_e1):
                transfer_method='literal'
            elif (folder/'relational-transfer-verification.json').exists():
                result=json.loads((folder/'relational-transfer-verification.json').read_text())
                assert result['verified'] and result['remaining_defects']==[]
                print(folder.name,'see independent relational transfer report',flush=True)
                continue
            else:
                images=[updates[embed[s]] for s,f in old_gens]
                target_set=set(new_e1)
                vals={0:new_e1[0]};order=[0]
                for i in order:
                    s,f=old_e1[i];u,g=vals[i]
                    assert vals[i] in target_set and u==embed[s] and all(g>>embed[t]&1 for t in range(211) if f>>t&1)
                    for a,y in enumerate(images):
                        j=old_trans[i][a];z=new_ex.multiply(vals[i],y)
                        if j in vals:assert vals[j]==z
                        else:vals[j]=z;order.append(j)
                assert len(vals)==len(old_e1)
                transfer_method='synchronized generator homomorphism'
            lower=first|old_in_new
            while True:
                add=products(lower,lower,table)-lower
                if not add:break
                lower|=add
        exact_upper,sizes=upper(table,data['generator_indices'][-1],old_in_new,
                                {p for p in q if p[::-1] in q})
        assert lower<=exact_upper
        unfiltered,_=joint_defects(table,lower,points)
        escaped,checks=joint_defects(table,lower,points,exact_upper)
        if escaped:
            pickle.dump(lower,(folder/'second-lower-graph.pkl').open('wb'))
            unresolved={'size':len(table),'lower_pairs':len(lower),'marker_upper_sizes':sizes,
                        'joint_defects':[[e,t,*w] for (e,t),w in sorted(escaped.items())],
                        'base':base,'transfer_method':transfer_method}
            (folder/'extension-unresolved.json').write_text(json.dumps(unresolved,indent=2)+'\n')
            print(folder.name,len(lower),len(escaped),'unresolved',flush=True)
            continue
        result={'size':len(table),'exact_pairs':len(lower),'first_pairs':len(first),
                'transfer_method':transfer_method,'old_second_pairs':len(old_graph),
                'marker_upper_sizes':sizes,'joint_tests':checks,'unfiltered_joint_defects':len(unfiltered),
                'remaining_joint_defects':0,'base':base}
        (folder/'extension-verification.json').write_text(json.dumps(result,indent=2)+'\n')
        print(folder.name,len(lower),flush=True)


if __name__=='__main__':main()

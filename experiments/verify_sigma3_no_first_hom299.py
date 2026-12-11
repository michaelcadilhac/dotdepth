"""Audit the absence of a dominating old-first-expansion homomorphism in M299."""
import json
from pathlib import Path
import pickle
from sigma3_211_first_embedding import expansion
from verify_sigma3_joint_base import check_first


def main():
    folder=Path('proof-search/_archive/research-cache/211-source-extensions/trial16-299')
    old=pickle.loads(Path('proof-search/_archive/sigma3-394-verification.pkl').read_bytes())['monoid211']
    history=pickle.loads(Path('proof-search/_archive/research-cache/211-rank-two-extensions/old-211-stages.pkl').read_bytes())
    original,_,es,gs,ts=expansion(old,old['sigma2_pairs'])
    assert es==history['expansions'][1]
    d=pickle.loads((folder/'first-full.pkl').read_bytes());a=d['input']
    _,graph,points,base=check_first(folder,Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
    q={(r,e) for r,b,members in points for e in members}
    actual,_,new,_,_=expansion(a,q)
    assert new==d['elements'] and actual.graph(new)==graph
    idx={v:i for i,v in enumerate(a['elements'])};emb=[idx[v] for v in old['elements']]
    assert all(a['table'][emb[s]][emb[t]]==emb[u] for s,row in enumerate(old['table']) for t,u in enumerate(row))
    def lift(x):
        s,f=x
        return emb[s],sum(1<<emb[t] for t in range(211) if f>>t&1)
    images=[]
    for x in gs:
        s,f=lift(x)
        options=[(r,g) for r,g in new if r==s and not f&~g]
        assert len(options)==1
        images.append(options[0])
    words={0:()};values={0:new[0]};order=[0];conflict=None
    for i in order:
        for a_index,j in enumerate(ts[i]):
            w=words[i]+(a_index,)
            y=actual.multiply(values[i],images[a_index])
            if j in words:
                if y!=values[j]:
                    conflict=(j,words[j],w,values[j],y);break
            else:
                words[j]=w;values[j]=y;order.append(j)
        if conflict:break
    assert conflict
    j,w,v,y,z=conflict
    def evalw(ex,pool,word,identity):
        result=identity
        for letter in word:result=ex.multiply(result,pool[letter])
        return result
    assert evalw(original,gs,w,es[0])==evalw(original,gs,v,es[0])==es[j]
    assert evalw(actual,images,w,new[0])==y!=z==evalw(actual,images,v,new[0])
    render=lambda x:[x[0],list(actual.members(x[1]))]
    absent=[x for x in es if lift(x) not in set(new)]
    result={'verified':True,'source_size':len(es),'target_size':len(new),'literal_absences':len(absent),
            'graph':len(graph),'base_certificate':base,'forced_generator_images':[render(x) for x in images],
            'source_index':j,'word_left':w,'word_right':v,'image_left':render(y),'image_right':render(z)}
    (folder/'no-first-hom-verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(j,w,v,render(y),render(z),flush=True)


if __name__=='__main__':main()

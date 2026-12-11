from pathlib import Path
import pickle,json
from itertools import product
from collections import Counter
from sigma3_211_first_embedding import expansion
from full_expansion_sigma1 import Expansion
p=Path('proof-search/_archive/research-cache/763-as-input');f=pickle.loads((p/'first.pkl').read_bytes());d=f['input'];old=d['old'];pi=f['projection']
ex,_,es,gs,ts=expansion(old,old['sigma2_pairs']);ne=Expansion(d['table']);new=f['elements']
def extend(mask):
 out=0
 while mask:
  bit=mask&-mask;mask^=bit;out|=1<<pi[bit.bit_length()-1]
 return out
z=[(pi[s],extend(F)) for s,F in new];choices=[[i for i,(r,h) in enumerate(z) if r==s and F&~h==0] for s,F in gs]
all_reports=[]
for which in product(*choices):
 images=[new[i] for i in which];reached=[(0,new[0])];seen=set(reached)
 for x,y in reached:
  for i,g in enumerate(images):
   dest=ts[x][i],ne.multiply(y,g)
   if dest not in seen:seen.add(dest);reached.append(dest)
 bad=[(x,y) for x,y in reached if ex.multiply(es[x],es[x])==es[x] and ne.multiply(y,y)!=y]
 roots=Counter(es[x][0] for x,y in bad)
 print(which,len(seen),len(bad),roots,flush=True)
 all_reports.append({'lift':which,'states':len(seen),'bad':len(bad),'bad_roots':roots})
(p/'relational-lift-screen.json').write_text(json.dumps(all_reports,indent=2))

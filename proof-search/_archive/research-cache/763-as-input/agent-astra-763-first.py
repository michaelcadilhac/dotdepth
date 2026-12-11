from pathlib import Path
import pickle,json
from full_expansion_sigma1 import Expansion
from sigma3_counterexample_validate import minimize_generators
p=Path('proof-search/_archive/research-cache/763-as-input');p.mkdir(exist_ok=True)
h=pickle.loads(Path('proof-search/_archive/research-cache/211-rank-two-extensions/old-211-stages.pkl').read_bytes());E=h['expansions'][1];old=h['input'];n=len(E)
with Path('/tmp/dotdepth-proof-211-E763.input.txt').open() as stream:
 size,k=map(int,next(stream).split());g=list(map(int,next(stream).split()));T=[list(map(int,line.split())) for line in stream]
assert n==size==len(T)
ex=Expansion(old['table']);assert all(E[T[i][j]]==ex.multiply(x,y) for i,x in enumerate(E) for j,y in enumerate(E))
Q=json.loads(Path('/tmp/dotdepth-full-sigma3-211-oracle-active.jsonl').read_text().splitlines()[-1])['sigma2_pairs']
U=Expansion(T,50000)
rows=[0]*n
for r,x in Q:rows[x]|=1<<r
first=[(s,1<<s|U.product(U.product(1<<s,rows[s]),1<<s)) if T[s][s]==s else (s,1<<s) for s in range(n)]
D,G,tr=U.generate(first);G,tr=minimize_generators(G,tr)
graph=U.graph(D);pi=[s for s,F in E];projection={(pi[s],pi[t]) for s,t in graph}
print('first',len(D),len(G),len(graph),len(projection),len(h['pairs']-projection),flush=True)
d={'input':{'table':T,'generator_indices':g,'elements':E,'old':old},'elements':D,'generators':G,'transitions':tr,'pairs':graph,'projection':pi}
pickle.dump(d,(p/'first.pkl').open('wb'))

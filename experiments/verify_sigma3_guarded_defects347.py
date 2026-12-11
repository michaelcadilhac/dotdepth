"""Bind all primitive defects of the two rank gates to checked M347 separators."""
import hashlib
import json
from pathlib import Path
import pickle
from collections import defaultdict

from verify_sigma3_guarded_ideal import first_graph


def audit(first, oracle, bound, old_report):
    a=pickle.loads(first.read_bytes())['input']
    prior=json.loads(bound.read_text())
    assert prior['oracle_sha256']==hashlib.sha256(oracle.read_bytes()).hexdigest()
    old=json.loads(old_report.read_text())
    assert old['verified'] and old['monoid']==347
    embedding=a['old_embedding']
    shadow={(embedding[w['e']],embedding[w['t']]):w for w in old['primitive_defects']}
    graph,partners=first_graph(a['table'],json.loads(oracle.read_text().splitlines()[-1]))
    assert len(graph)==prior['first_graph_pairs']
    table=a['table']
    rows=defaultdict(set)
    for s,t in graph:
        rows[s].add(t)
    defects=set()
    for e,rs in rows.items():
        if table[e][e]!=e:
            continue
        left={table[u][r] for u in rs for r in partners[e]}
        for p in left:
            defects.update((e,table[p][v]) for v in rs if table[p][v] not in rs)
    assert defects==set(shadow)
    return {'size':len(table),'verified':True,'exact_first_pairs':len(graph),
            'guarded_verification_sha256':hashlib.sha256(bound.read_bytes()).hexdigest(),
            'old_separator_verification_sha256':hashlib.sha256(old_report.read_bytes()).hexdigest(),
            'defects':[{'s':s,'t':t,'old_s':shadow[s,t]['e'],'old_t':shadow[s,t]['t'],
                        'separator_layer':shadow[s,t]['layer']} for s,t in sorted(defects)]}


if __name__=='__main__':
    cache=Path('proof-search/_archive/research-cache')
    source=Path('proof-search/_archive/sigma3-347-target-verification.json')
    for n,first,oracle in [
        (1088,Path('proof-search/_archive/sigma3-later-periodic-cycle12-first.pkl'),Path('/tmp/dotdepth-proof-cycle1088.jsonl')),
        (1140,cache/'1140-gate/first.pkl',cache/'1140-gate/base.projected.jsonl')]:
        folder=cache/f'{n}-gate'
        result=audit(first,oracle,folder/'guarded-ideal-verification.json',source)
        (folder/'old-separator-defects-verification.json').write_text(json.dumps(result,indent=2)+'\n')
        print(n,len(result['defects']),flush=True)

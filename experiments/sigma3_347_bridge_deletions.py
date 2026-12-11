"""Screen one-edge deletions at either copy bridge of M347."""
import argparse
import json
from pathlib import Path
import pickle
import subprocess

from full_expansion_fast_search import monoid, write_input
from sigma3_joint_base_filter import joint_defects
from verify_sigma3_guarded_ideal import first_graph


def mutations(original, mode):
    if mode == 'bridge-deletions':
        for letter in (4,5):
            for state, target in enumerate(original[letter]):
                if target >= 0:
                    yield letter, state, -1
    else:
        for state in (8,11):
            for target in range(state-2,state+1):
                yield 0,state,target
        for letter in (1,2,3):
            for state in (8,11):
                for target in (state-2,state-1):
                    yield letter,state,target
            for state in (6,9):
                for target in (state+1,state+2):
                    yield letter,state,target


def screen(base, output, mode):
    original = base['generators']
    for letter, state, target in mutations(original, mode):
        generators = list(map(list, original))
        generators[letter][state] = target
        generators = tuple(map(tuple, generators))
        raw = monoid(generators, 650)
        if raw is None:
            continue
        elements, table, indices, words, omega = raw
        n = len(table)
        suffix = f'-to{target}' if target >= 0 else ''
        folder = proof-search/_archive/f'letter{letter}-state{state}{suffix}-{n}'
        folder.mkdir(exist_ok=True,parents=True)
        write_input(folder/'base.in',raw)
        with (folder/'base.projection.txt').open('w') as stream:
            print(n,file=stream)
            print(*range(n),file=stream)
            for row in table:
                print(*row,file=stream)
        with (folder/'base.jsonl').open('w') as out, (folder/'base.log').open('w') as err:
            proc=subprocess.run(['proof-search/_archive/research-cache/bin/sigma2-projected',
                folder/'base.in',folder/'base.projection.txt','1500000',
                folder/'base-positive.json','75'],stdout=out,stderr=err)
        if proc.returncode:
            print(folder,'unfinished',proc.returncode,flush=True)
            continue
        oracle=json.loads((folder/'base.jsonl').read_text().splitlines()[-1])
        graph,_=first_graph(table,oracle)
        defects,tests=joint_defects(table,graph,oracle['maximal_pointed_ratings'])
        data=dict(generators=generators,elements=elements,table=table,
                  generator_indices=indices,words=words,omega=omega)
        pickle.dump(dict(input=data,pairs=graph), (folder/'first.pkl').open('wb'))
        report={'letter':letter,'state':state,'new_target':target,'size':n,
                'first_pairs':len(graph),'joint_tests':tests,
                'joint_defects':[[e,t,*w] for (e,t),w in sorted(defects.items())]}
        (folder/'screen.json').write_text(json.dumps(report,indent=2)+'\n')
        print(folder,len(graph),len(defects),flush=True)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=('bridge-deletions','separator-mutations'),default='bridge-deletions')
    args=parser.parse_args()
    source=Path('proof-search/_archive/research-cache/fast-sigma3-targets/347.pkl')
    screen(pickle.loads(source.read_bytes())['input'],Path(f'proof-search/_archive/research-cache/347-{args.mode}'),args.mode)

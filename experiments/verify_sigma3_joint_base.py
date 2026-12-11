"""Verify graph equality by the joint Pol(AT) upper filter."""
import argparse
import hashlib
import json
from pathlib import Path
import pickle
import subprocess

from sigma3_joint_base_filter import joint_defects
from verify_projected_sigma2_positive import read_tables, verify
from verify_sigma3_guarded_ideal import bind_tables, first_graph


def check_first(folder, binary):
    first = pickle.loads((folder/'first.pkl').read_bytes())
    oracle_path = folder/'base.jsonl'
    oracle = json.loads(oracle_path.read_text().splitlines()[-1])
    table_path, projection_path = folder/'base.in', folder/'base.projection.txt'
    data = first['input']
    bind_tables(data, table_path, projection_path)
    table = data['table']
    for s, power in enumerate(data['omega']):
        p = s
        for _ in range(len(table)):
            if table[p][s] == p:
                break
            p = table[p][s]
        assert p == power and table[p][s] == p
    base = verify(*read_tables(table_path, projection_path),
                  json.loads((folder/'base-positive.json').read_text()),oracle)
    points = oracle['maximal_pointed_ratings']
    upper_path = folder/'base-upper.txt'
    with upper_path.open('w') as stream:
        print(len(points),file=stream)
        for r,b,q in points:
            print(r,b,len(q),*q,file=stream)
    proc = subprocess.run([binary, table_path, projection_path, upper_path],
                          check=True, capture_output=True, text=True)
    upper = json.loads(proc.stdout)
    assert upper['verified_upper']
    graph, _ = first_graph(table, oracle)
    assert graph == first['pairs']
    report = {'size':len(table),'first_pairs':len(graph),'base_positive':base,
              'base_upper':upper,'base_oracle_sha256':hashlib.sha256(oracle_path.read_bytes()).hexdigest()}
    return table, graph, points, report


def check(folder, binary):
    table, graph, points, report = check_first(folder, binary)
    defects, tests = joint_defects(table, graph, points)
    assert not defects
    return dict(report, exact_pairs=len(graph), joint_checks=tests)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders',type=Path,nargs='+')
    parser.add_argument('--binary',type=Path,default=Path('proof-search/_archive/research-cache/bin/verify-projected-upper'))
    args = parser.parse_args()
    for folder in args.folders:
        report = check(folder,args.binary)
        (folder/'joint-base-verification.json').write_text(json.dumps(report,indent=2)+'\n')
        print(folder,report['exact_pairs'],flush=True)

#!/usr/bin/env python3
"""Assemble and recheck the finite M394 completeness/stopping certificate.

The independent saturation upper checks are supplied as separate reports.
This script checks how their monoids, quotients, expansion rounds, and the
subalphabet guard fit together.  It does not assume expansion completeness.
"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import pickle

from full_expansion_sigma1 import Expansion
from sigma2_tightness_search import tightness_failure


def load(path):
    with open(path, 'rb') as stream:
        return pickle.load(stream)


def projected_rows(path, size):
    events = [json.loads(line) for line in open(path)]
    assert events[0].get('complete', True)
    rows = [0] * size
    for r, x in events[-1]['projected_sigma2_pairs']:
        rows[x] |= 1 << r
    return rows


def read_table(path):
    values = list(map(int, Path(path).read_text().split()))
    n, k = values[:2]
    assert len(values) == 2 + k + n*n
    return [values[2+k+i*n:2+k+(i+1)*n] for i in range(n)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, default=Path('/tmp/dotdepth-agent-coupled394'))
    parser.add_argument('--output', type=Path, default=Path('proof-search/_archive/sigma3-394-verification.json'))
    args = parser.parse_args(); folder = args.directory
    data = load(folder/'second-677upper.pkl')
    first = load(folder/'first.pkl')
    sub = load(folder/'sub226-result.pkl')
    old157 = load('/tmp/dotdepth-full-sigma3-157.pkl')
    old211 = load('/tmp/dotdepth-full-sigma3-211.pkl')
    truth211 = load('/tmp/dotdepth-sigma3-check-full211.pkl')
    monoid, T = data['input'], data['input']['table']
    ex = Expansion(T)
    Q = monoid['sigma2_pairs']
    base_events = [json.loads(line) for line in open(folder/'base-oracle.jsonl')]
    assert base_events[0]['complete']
    assert set(map(tuple, base_events[-1]['projected_sigma2_pairs'])) == Q
    base_rows = [0] * len(T)
    for y, x in Q:
        base_rows[x] |= 1 << y

    def update(elements, rows):
        return [(s, f | ex.product(ex.product(f, rows[i]), f))
                if T[s][s] == s and ex.product(f, f) == f else (s, f)
                for i, (s, f) in enumerate(elements)]

    diagonal = [(s, 1 << s) for s in range(len(T))]
    E1, _, _ = ex.generate(update(diagonal, base_rows))
    assert E1 == first['elements'] == data['source']
    exact_rows = projected_rows(folder/'first-oracle.jsonl', len(E1))
    assert exact_rows == data['rows']
    E2, _, _ = ex.generate(update(E1, exact_rows))
    assert E2 == data['elements']
    R = ex.graph(E2)
    assert R == data['pairs']

    # Both block restrictions are actual monoid homomorphisms.
    pi157, pi211 = monoid['projection157'], monoid['projection211']
    for target, projection in [(old157, pi157), (old211, pi211)]:
        U = target['input']['table']
        assert projection[0] == 0
        for x in range(len(T)):
            for y in range(len(T)):
                assert projection[T[x][y]] == U[projection[x]][projection[y]]
    R157, R211 = old157['pairs'], truth211['pairs']
    assert R211 == old211['pairs']
    upper = {(s, t) for s, t in Q if (t, s) in Q
             and (pi157[s], pi157[t]) in R157
             and (pi211[s], pi211[t]) in R211}
    assert R <= upper
    assert upper == monoid['sigma3_component_upper']

    # Verify the order of the target E677 table, not just its size.
    E677 = old157['expansions'][-2]
    T677 = read_table('/tmp/dotdepth-full-sigma3-157.input.txt')
    ex157 = Expansion(old157['input']['table'])
    index677 = {element: i for i, element in enumerate(E677)}
    for x, left in enumerate(E677):
        for y, right in enumerate(E677):
            assert E677[T677[x][y]] == ex157.multiply(left, right)
    image677 = [index677[(pi157[s], sum(1 << u for u in {pi157[t] for t in ex.members(f)}))]
                for s, f in E2]
    assert image677 == data['image677'] and len(set(image677)) == 677
    target_rows = projected_rows('/tmp/dotdepth-root-projected157.jsonl', 677)
    upper_rows = [sum(1 << u for u in ex.members(base_rows[s])
                      if target_rows[image677[i]] >> pi157[u] & 1)
                  for i, (s, f) in enumerate(E2)]
    assert upper_rows == data['upper_rows677']
    maxima = ex.maximal(E2)
    maximum_rows = defaultdict(list)
    for s, f in maxima:
        maximum_rows[s].append(f)
    def covered(s, f):
        return any(f & ~g == 0 for g in maximum_rows[s])
    assert all(covered(s, f) for s, f in update(E2, upper_rows))
    strong_checks = 0
    for i, element in enumerate(E2):
        power = element
        seen = set()
        while ex.multiply(power, power) != power:
            assert power not in seen
            seen.add(power); power = ex.multiply(power, element)
        s, f = power
        assert covered(s, f | ex.product(ex.product(f, upper_rows[i]), f))
        strong_checks += 1

    # The eight residual pairs have fibers entirely in the four-letter
    # subalphabet: both extra letters have zero image in the 157 quotient.
    zero157 = next(z for z, row in enumerate(old157['input']['table'])
                   if all(t == z for t in row)
                   and all(row2[z] == z for row2 in old157['input']['table']))
    assert all(pi157[monoid['generator_indices'][a]] == zero157 for a in (4, 5))
    embedding = sub['input']['embedding']; inverse = {x:i for i,x in enumerate(embedding)}
    subT = sub['input']['table']
    for s, row in enumerate(subT):
        for t, st in enumerate(row):
            assert embedding[st] == T[embedding[s]][embedding[t]]
    assert [embedding[g] for g in sub['input']['generator_indices']] == monoid['generator_indices'][:4]
    extras = sorted(upper - R)
    assert len(extras) == 8
    excluded = []
    for s, t in extras:
        assert pi157[s] != zero157 and pi157[t] != zero157
        assert (inverse[s], inverse[t]) not in sub['truth']['pairs']
        word = lambda x: ''.join(chr(97+a) for a in monoid['words'][x])
        excluded.append({'pair':[s,t], 'words':[word(s),word(t)],
                         'projection157':[pi157[s],pi157[t]],
                         'projection211':[pi211[s],pi211[t]],
                         'subalphabet_pair':[inverse[s],inverse[t]]})

    checks = {}
    for name in ['base-positive', 'base-upper', 'first-positive', 'first-upper',
                 'target677-upper', 'sub226-upper', 'component211-upper']:
        report = json.loads((folder/(name+'-verified.json')).read_text())
        assert report.get('verified', report.get('verified_upper', False))
        checks[name] = report
    checks['component157-upper'] = json.loads(Path('proof-search/_archive/sigma3-157-upper-verification.json').read_text())
    assert checks['component157-upper']['verified']
    graph_sizes = [len(ex.graph(E)) for E in [diagonal, E1, E2]]
    assert graph_sizes[0] < graph_sizes[1] < graph_sizes[2]
    exponent = 1
    for x in range(len(T)):
        power, count = x, 1
        while T[power][x] != power:
            assert count <= len(T), 'Nonaperiodic input'
            power = T[power][x]; count += 1
        exponent = max(exponent, count)
    report = {
        'verified':True, 'result':'The modified Pi_2 expansion is complete on M394; this is not a counterexample.',
        'monoid_size':394, 'alphabet_size':6, 'aperiodic_exponent':exponent,
        'generators_as_partial_transformations':monoid['generators'],
        'expansion_sizes':[394,len(E1),len(E2)], 'graph_sizes':graph_sizes,
        'maximal_sizes':[len(ex.maximal(E)) for E in [diagonal,E1,E2]],
        'exact_sigma3_pairs':len(R),
        'final_graph_is_pi2_tight':False, 'tightness_failure':tightness_failure(T,Q,R),
        'quotient_homomorphism_products_checked':2*len(T)**2,
        'target677_table_products_checked':len(E677)**2,
        'surjective_expansion_quotient_size':len(set(image677)),
        'halt_bound':{'stage':3, 'criterion':'Equal maximal-element sets',
                     'reason':'Every ordinary update using the proven upper bound on Pi_2 projections is dominated by E2; E2 is multiplicatively closed and each update includes its old rating.',
                     'next_expansion_elements_computed':False,
                     'strong_upper_ratings_checked':strong_checks},
        'component_upper_pairs':len(upper), 'residual_excluded_pairs':excluded,
        'subalphabet_guard':{'letters':'abcd', 'forbidden_letters':'ef', 'zero157':zero157,
                            'submonoid_size':len(subT), 'sigma3_upper_pairs':len(sub['truth']['pairs']),
                            'argument':'Nonzero M157 images force both fibers to avoid e,f. A Sigma_3 separator over abcd extends by inverse erasure followed by intersection with (abcd)*, which is Pi_1 and hence Sigma_3.'},
        'independent_oracle_and_saturation_checks':checks,
        'source_directory':str(folder),
        'assembly_script':'experiments/verify_sigma3_coupled394.py'
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2)+'\n')
    # Keep the finite assembly data portable, without the large temporary tables.
    assembled = {'input':monoid,'E1':E1,'E2':E2,'E1_projected_pi2':exact_rows,
                 'E2_projected_pi2_upper':upper_rows,'image677':image677,
                 'target677':E677,'target677_projected_pi2':target_rows,
                 'monoid157':old157['input'],'sigma3_157':R157,
                 'monoid211':old211['input'],'sigma3_211':R211,
                 'subalphabet':sub,'report':report}
    pickle.dump(assembled, args.output.with_suffix('.pkl').open('wb'))
    print(json.dumps({k:report[k] for k in ['verified','monoid_size','expansion_sizes','graph_sizes','exact_sigma3_pairs','final_graph_is_pi2_tight','halt_bound']}, indent=2))


if __name__ == '__main__':
    main()

"""Rebuild both exact old stages and check the internal 98 to 166 premise."""
import gzip
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from full_expansion_sigma1 import Expansion
from sigma3_three_round_selector347 import BASE, OUT
from verify_projected_sigma2_positive import verify as verify_positive
from verify_sigma3_target_separator347 import matrices


def load_proof(path):
    with gzip.open(path, 'rt') as stream:
        return json.load(stream)


def multiplication(expansion, elements):
    indices = {value: i for i, value in enumerate(elements)}
    return [[indices[expansion.multiply(x, y)] for y in elements] for x in elements]


def exact_rows(folder, table, projection, root, cert):
    generators = cert['generators']
    # A generating alphabet and the full monoid alphabet have identical pairs
    # by substitutions in both directions. Check the generation hypothesis.
    reachable = [0]
    seen = {0}
    for x in reachable:
        for g in generators:
            y = table[x][g]
            if y not in seen:
                reachable.append(y)
                seen.add(y)
    assert len(seen) == len(table)
    positive = verify_positive(table, generators, projection, root, cert)
    rows = [0] * len(table)
    monoid, hom, cover = [folder / name for name in ('table', 'projection', 'cover')]
    with monoid.open('w') as stream:
        print(len(table), len(generators), file=stream)
        print(*generators, file=stream)
        for row in table:
            print(*row, file=stream)
    with hom.open('w') as stream:
        print(len(root), file=stream)
        print(*projection, file=stream)
        for row in root:
            print(*row, file=stream)
    with cover.open('w') as stream:
        print(len(cert['maximal_roots']), file=stream)
        for i in cert['maximal_roots']:
            r, mask, images = cert['proofs'][i][:3]
            print(r, mask, len(images), *images, file=stream)
            for x in images:
                rows[x] |= 1 << r
    checker = Path('proof-search/_archive/research-cache/bin/verify-projected-upper')
    upper = json.loads(subprocess.check_output([checker, monoid, hom, cover]))
    assert upper['verified_upper']
    return rows, {'lower': positive, 'upper': upper}


def update(expansion, elements, rows):
    generators = []
    for x, middle in zip(elements, rows, strict=True):
        s, f = x
        if expansion.multiply(x, x) == x:
            f |= expansion.product(expansion.product(f, middle), f)
        generators.append((s, f))
    return expansion.generate(generators)[0]


def main():
    import pickle

    cache = pickle.loads(BASE.read_bytes())
    old_values, root, original_generators = matrices()
    assert root == cache['input']['table']
    assert old_values == cache['input']['elements']
    assert tuple(old_values[g] for g in original_generators) == tuple(cache['input']['generators'])
    expansion = Expansion(root)
    e0 = [(s, 1 << s) for s in range(len(root))]
    assert e0 == cache['expansions'][0]
    with TemporaryDirectory() as name:
        temp = Path(name)
        base = load_proof(Path('proof-search/_archive/sigma3-347-target-base-positive.json.gz'))
        assert base['generators'] == original_generators
        p0, info0 = exact_rows(temp, root, list(range(len(root))), root, base)
        # Also bind the exact old scalar rows used in the outer two-path check.
        old_pairs = {(r, x) for x, row in enumerate(p0) for r in expansion.members(row)}
        assert old_pairs == set(map(tuple, cache['input']['sigma2_pairs']))
        e1 = update(expansion, e0, p0)
        assert e1 == cache['expansions'][1]
        p1, info1 = exact_rows(temp, multiplication(expansion, e1), [s for s, _ in e1],
                               root, load_proof(OUT / 'old-E1-positive.json.gz'))
    e2 = update(expansion, e1, p1)
    assert e2 == cache['source'] == cache['expansions'][2]
    assert e2[98] == (28, sum(1 << x for x in (28, 151, 160)))
    assert e1[23] == (22, sum(1 << x for x in (22, 28, 47)))
    assert not any(f >> 151 & f >> 160 & 1 for _, f in e1)
    assert old_values[151][2] == 2 and old_values[160][0] == 2 and old_values[166][2] == 4
    term = json.loads((OUT / 'old-E2-98-to-166.json').read_text())
    proof2 = verify_positive(multiplication(expansion, e2), term['generators'],
                             [s for s, _ in e2], root, term)
    conclusion = term['proofs'][term['maximal_roots'][0]]
    assert conclusion[0] == 166 and 98 in conclusion[2]
    report = {'verified': True, 'old_stage_sizes': list(map(len, (e0, e1, e2))),
              'old_base': info0, 'old_first': info1, 'old_second_local_positive': proof2,
              'second_element_98': [28, [28, 151, 160]], 'internal_pi2_middle': 166,
              'strict_downsets_0_to_1_to_2': True}
    (OUT / 'old-history-verification.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report))


if __name__ == '__main__':
    main()

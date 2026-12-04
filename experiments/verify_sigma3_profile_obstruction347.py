"""Verify the obstruction to every untyped original-alphabet BΣ₂ profile."""
import argparse
import gzip
import json
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_projected_sigma2_positive import verify as verify_positive
from verify_sigma3_target_separator157 import certify_base
from verify_sigma3_target_separator347 import matrices, step


def verify(base_proof, second_proof):
    _, table, gens = matrices()
    ex = Expansion(table)
    rows, _ = certify_base(table, gens, ex, base_proof)
    seeds = []
    for s, m in enumerate(rows):
        f = 1 << s
        if table[s][s] == s:
            f |= ex.product(ex.product(f, m), f)
        seeds.append((s, f))
    first, _, _ = ex.generate(seeds)
    index = {x: i for i, x in enumerate(first)}
    etable = [[index[ex.multiply(x, y)] for y in first] for x in first]
    proof = verify_positive(etable, second_proof['generators'], [s for s, f in first],
                            table, second_proof)
    root = second_proof['proofs'][second_proof['maximal_roots'][0]]
    assert root[0] == 263 and 718 in root[2]
    node = first[718]
    e, f = node
    assert e == 151 and ex.multiply(node, node) == node
    h = e, f | ex.product(ex.product(f, 1 << 263), f)
    x = h
    for a in (4, 0, 5):
        diag = (gens[a], 1 << gens[a])
        assert diag in index
        x = ex.multiply(x, diag)
    x = ex.multiply(x, h)
    required = {151, 225, 250, 305}
    anchor, F = x
    assert anchor == 28 and required <= set(ex.members(F))
    assert ex.product(F, F) == F
    graph = ex.graph(first)
    assert {(151, t) for t in (151, 250, 305)} <= graph
    assert table[151][151] == 151 and table[305][305] == 305
    assert table[250][305] == 250
    assert table[table[250][225]][151] == 160
    assert (151, 160) not in graph
    states = [(0, 0)]
    visited = set(states)
    for s, q in states:
        for a, g in enumerate(gens):
            nxt = table[s][g], step(q, a)
            if nxt not in visited:
                visited.add(nxt)
                states.append(nxt)
    assert {q for s, q in states if s == 151} == {0, 4}
    assert {q for s, q in states if s == 160} == {5}
    return {'verified': True, 'first_size': len(first), 'local_pair_proof': proof,
            'sound_rating': [anchor, list(ex.members(F))], 'middle': 225,
            'left': 250, 'left_right_unit': 305, 'right': 151,
            'false_pair': [151, 160]}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base', type=Path)
    parser.add_argument('premise', type=Path)
    args = parser.parse_args()
    with gzip.open(args.base, 'rt') as source:
        print(json.dumps(verify(json.load(source), json.loads(args.premise.read_text())), indent=2))

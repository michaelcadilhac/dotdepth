"""Verify the obstruction to fixed-E stability using mutual lower pairs."""

import gzip
import json
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_sigma2_pair_certificate import verify as verify_sigma2
from verify_sigma3_target_separator157 import ACCEPT, DFA, certify_base, transforms


def verify(base_proof, pair_proof, derivation):
    table, generators = transforms()
    expansion = Expansion(table)
    rows, _ = certify_base(table, generators, expansion, base_proof)
    seeds = []
    for source in range(len(table)):
        rating = 1 << source
        if table[source][source] == source:
            rating |= expansion.product(expansion.product(rating, rows[source]), rating)
        seeds.append((source, rating))
    elements, _, _ = expansion.generate(seeds)
    index = {x: i for i, x in enumerate(elements)}
    multiplication = [
        [index[expansion.multiply(x, y)] for y in elements] for x in elements
    ]
    assert len(elements) == 677
    pairs, positive = verify_sigma2(multiplication, pair_proof)
    projection = [source for source, _ in elements]
    memberships = set()
    used = set()
    for conclusion, reason in derivation['steps']:
        x, target = conclusion
        rule = reason[0]
        if rule == 'initial':
            assert projection[x] == target
        elif rule == 'mul':
            left, right = reason[1:]
            j, a = left
            k, b = right
            assert tuple(left) in memberships and tuple(right) in memberships
            assert multiplication[j][k] == x and table[a][b] == target
        elif rule == 'sandwich':
            left, middle, right = reason[1:]
            j, a = left
            k, b = right
            assert j == k == x and multiplication[x][x] == x
            assert tuple(left) in memberships and tuple(right) in memberships
            assert (x, middle) in pairs and (middle, x) in pairs
            assert table[table[a][projection[middle]]][b] == target
            used.add((x, middle))
        else:
            raise ValueError(f'Unexpected rule {rule}')
        memberships.add(tuple(conclusion))
    x, target = derivation['conclusion']
    assert (x, target) in memberships
    assert (projection[x], target) == (87, 91)

    states = [(0, 0)]
    seen = set(states)
    for source, state in states:
        for letter, generator in enumerate(generators):
            successor = table[source][generator], DFA[state][letter]
            if successor not in seen:
                seen.add(successor)
                states.append(successor)
    source_states = {state for image, state in states if image == projection[x]}
    target_states = {state for image, state in states if image == target}
    assert source_states and source_states <= ACCEPT
    assert target_states and not target_states & ACCEPT
    return {
        'verified': True,
        'expansion_elements': len(elements),
        'forced_false_pair': [projection[x], target],
        'membership_steps': len(memberships),
        'used_mutual_premises': sorted(used),
        'positive_base': positive,
        'reachable_separator_product_states': len(states),
    }


if __name__ == '__main__':
    output = Path(__file__).resolve().parents[1] / 'proof-search' / '_archive'
    with gzip.open(output / 'sigma3-157-target-base-positive.json.gz', 'rt') as source:
        base = json.load(source)
    proof = json.loads((output / 'sigma3-157-symmetric-stability-premises.json').read_text())
    steps = json.loads((output / 'sigma3-157-symmetric-stability-derivation.json').read_text())
    print(json.dumps(verify(base, proof, steps), indent=2))

#!/usr/bin/env python3
"""Check a periodic subrating with a simultaneous Sigma_3 soundness proof.

Only positive Sigma_2 derivations are used. No saturation or completeness
theorem is needed: the two reversed pairs give one elementary Pol(Pi_2)
rating, whose displayed product contains the periodic subrating.
"""
import json
from pathlib import Path
import pickle

from full_expansion_sigma1 import Expansion
from verify_sigma2_pair_certificate import verify


def main():
    output = Path(__file__).resolve().parents[1] / 'proof-search' / '_archive'
    with (output / 'sigma3-sound-periodic-subrating.pkl').open('rb') as src:
        data = pickle.load(src)
    table = data['input']['table']
    expansion = Expansion(table)
    certificate = json.loads(
        (output / 'sigma3-sound-periodic-premises.json').read_text())
    claims, result = verify(table, certificate)
    assert claims == {(49, 46), (34, 46)}

    e = 46
    assert table[e][e] == e
    rating = (1 << e)
    for middle in (49, 34):
        rating |= 1 << table[table[e][middle]][e]
    assert set(expansion.members(rating)) == {46, 66, 70}
    elementary = (e, rating)

    product = (0, 1)
    for index in data['target_generator_word']:
        factor = data['generators'][index]
        assert factor[1].bit_count() == 1 or factor == elementary
        assert factor[1] >> factor[0] & 1
        product = expansion.multiply(product, factor)
    assert product == (13, sum(1 << x for x in (13, 65, 81, 91, 103)))

    h = data['periodic_subset']
    g = expansion.product(h, h)
    assert h & ~product[1] == 0 and h >> product[0] & 1
    assert h != g
    assert expansion.product(g, h) == h == expansion.product(h, g)
    assert expansion.product(g, g) == g
    assert table[13][13] == 13

    result.update({
        'verified_periodic_sound_subrating': True,
        'parent_first': product[0],
        'parent_rating': list(expansion.members(product[1])),
        'subset': list(expansion.members(h)),
        'square': list(expansion.members(g)),
        'soundness_basis': (
            'Diagonal ratings; two positively certified Pi2 premises; '
            'the elementary sound Pol(Pi2) rule; products; downward closure. '
            'No completeness theorem used.'),
    })
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

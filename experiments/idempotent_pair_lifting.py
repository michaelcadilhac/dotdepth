#!/usr/bin/env python3
"""Verify an obstruction to lifting Sigma_2 pairs with an idempotent endpoint.

This is NOT a counterexample to the modified expansion algorithm.
The mathematical argument is in proof-search/_archive/pdf/modified-expansion-sigma3.tex.
"""
import json

from trivial_pairs_corrected import monoid, contents, exact


def verify():
    small_generators = [(0, 2, -1), (0, -1, 1), (1, -1, -1)]
    large_generators = [
        (0, 2, -1, 3, 4, 5),
        (0, -1, 1, 3, 4, 5),
        (1, -1, -1, 4, 5, 5),
    ]
    small, table, generators, _, _ = monoid(small_generators)
    large, cover_table, _, _, _ = monoid(large_generators)
    projection = [small.index(x[:3]) for x in large]
    assert set(projection) == set(range(len(small)))
    assert all(
        projection[cover_table[x][y]] == table[projection[x]][projection[y]]
        for x in range(len(large)) for y in range(len(large))
    )
    for multiplication in (table, cover_table):
        assert all(
            multiplication[multiplication[x][x]][x] == multiplication[x][x]
            for x in range(len(multiplication))
        )

    states, content_images, _ = contents(table, generators)
    small_pairs, _, _ = exact(table, states, content_images)
    cover_generators = [large.index(x) for x in large_generators]
    states, content_images, _ = contents(cover_table, cover_generators)
    large_pairs, _, _ = exact(cover_table, states, content_images)

    r = generators[2]
    zero = small.index((-1, -1, -1))
    r_preimages = [x for x, y in enumerate(projection) if y == r]
    zero_preimages = [x for x, y in enumerate(projection) if y == zero]
    idempotent_zero_preimages = [
        x for x in zero_preimages if cover_table[x][x] == x
    ]
    assert (r, zero) in small_pairs
    assert idempotent_zero_preimages
    assert not any(
        (x, y) in large_pairs
        for x in r_preimages for y in idempotent_zero_preimages
    )
    return {
        'verified': True,
        'scope': 'Failure of a generic lifting lemma, not of the algorithm',
        'quotient_size': len(small),
        'cover_size': len(large),
        'aperiodic_identity': 'x^2=x^3',
        'sigma2_pair_counts': [len(small_pairs), len(large_pairs)],
        'r_preimages': r_preimages,
        'zero_preimages': zero_preimages,
        'idempotent_zero_preimages': idempotent_zero_preimages,
        'pair_lifts': [
            [x, y] for x in r_preimages for y in zero_preimages
            if (x, y) in large_pairs
        ],
    }


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))

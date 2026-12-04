"""Compatible projected idempotent sandwiches from a strong-closed terminal expansion."""
from collections import defaultdict
from functools import lru_cache

from full_expansion_sigma1 import Expansion


def build_atlas(table, elements, partner_rows):
    """Return bitmask rows keyed by (idempotent anchor, left value, right value).

    The caller must certify that the supplied full-alphabet Π₂ partner rows
    are upper bounds for the given expansion.  The strong-closure check here
    then makes the result an upper for every iteration on every extension.
    """
    ex = Expansion(table)
    if len(elements) != len(partner_rows):
        raise ValueError('One projected Π₂ row is required per expansion element')
    by_anchor = defaultdict(list)
    for source, rating in elements:
        by_anchor[source].append(rating)

    @lru_cache(maxsize=None)
    def full_support_pairs(source, rating):
        pairs = set()
        mandatory = 1 << source
        optional = rating & ~mandatory
        subset = optional
        while True:
            support = subset | mandatory
            if ex.product(support, support) == support:
                members = tuple(ex.members(support))
                pairs.update((a, b) for a in members for b in members)
            if not subset:
                return pairs
            subset = (subset - 1) & optional

    atlas = defaultdict(int)
    for (source, rating), row in zip(elements, partner_rows, strict=True):
        power = rating
        while ex.product(power, power) != power:
            power = ex.product(power, rating)
        anchor = source
        while table[anchor][anchor] != anchor:
            anchor = table[anchor][source]
        strong = power | ex.product(ex.product(power, row), power)
        if not any(strong & ~g == 0 for g in by_anchor[anchor]):
            raise ValueError(f'Strong downset closure fails at source {source}, rating {rating}')
        if anchor == source:
            for a, b in full_support_pairs(source, rating):
                atlas[source, a, b] |= row
    return dict(atlas)

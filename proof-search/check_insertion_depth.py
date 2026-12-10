#!/usr/bin/env python3
"""Compare paid insertion paths and principal ideal depth on small powerset monoids."""

from collections import Counter
from itertools import permutations, product


def powerset_table(table):
    subsets = [
        frozenset(i for i, keep in enumerate(flags) if keep)
        for flags in product((False, True), repeat=len(table))
    ]
    indices = {subset: i for i, subset in enumerate(subsets)}
    multiplication = [
        [indices[frozenset(table[a][b] for a in left for b in right)] for right in subsets]
        for left in subsets
    ]
    return subsets, indices, multiplication


def depths(table):
    subsets, indices, multiplication = powerset_table(table)
    size = len(subsets)
    ideals = [
        frozenset(
            multiplication[multiplication[a][f]][b] for a, b in product(range(size), repeat=2)
        )
        for f in range(size)
    ]
    ideal_depth = {}
    for ideal in sorted(set(ideals), key=len, reverse=True):
        ideal_depth[ideal] = max(
            (1 + depth for upper, depth in ideal_depth.items() if ideal < upper), default=0
        )

    edges = {(f, result, 0) for f, ideal in enumerate(ideals) for result in ideal}
    for f, subset in enumerate(subsets):
        if multiplication[f][f] == f:
            for j in range(size):
                sandwich = multiplication[multiplication[f][j]][f]
                result = indices[subset | subsets[sandwich]]
                if result != f:
                    assert ideals[result] < ideals[f]
                    edges.add((f, result, 1))

    # Start at any subset with cost zero. If the longest paths fail to
    # stabilize after size - 1 edges, some cycle has positive cost.
    paid_depth = [0] * size
    for _ in range(size):
        after = paid_depth.copy()
        for source, target, cost in edges:
            after[target] = max(after[target], paid_depth[source] + cost)
        if after == paid_depth:
            break
        paid_depth = after
    else:
        raise AssertionError("Positive cycle in paid insertion graph")

    result = [(ideal_depth[ideal], paid) for ideal, paid in zip(ideals, paid_depth)]
    assert all(paid <= ideal for ideal, paid in result)
    return dict(zip(subsets, result))


def monoids(size):
    """Generate associative tables up to relabeling, with identity at index 0."""
    values = tuple(range(size))
    nonunit = values[1:]
    relabelings = [(0, *order) for order in permutations(nonunit)]
    for entries in product(values, repeat=(size - 1) ** 2):
        table = (values,) + tuple(
            (a,) + entries[(a - 1) * (size - 1):a * (size - 1)] for a in nonunit
        )
        if any(
            table[table[a][b]][c] != table[a][table[b][c]]
            for a, b, c in product(nonunit, repeat=3)
        ):
            continue
        if any(
            tuple(tuple(order.index(table[order[a]][order[b]]) for b in values) for a in values) < table
            for order in relabelings
        ):
            continue
        yield table


def maximum_depths(subset_depths):
    return tuple(map(max, zip(*subset_depths.values())))


def main():
    zero_monoid = ((0, 1), (1, 1))
    group_with_zero = ((0, 1, 2), (1, 0, 2), (2, 2, 2))
    for names, table, expected in (
        (("1", "0"), zero_monoid, (3, 1)),
        (("1", "g", "0"), group_with_zero, (4, 2)),
    ):
        subset_depths = depths(table)
        maxima = maximum_depths(subset_depths)
        assert maxima == expected
        print(f"{', '.join(names)}  ideal depth -> paid depth, maxima {maxima}")
        for subset, (ideal, paid) in subset_depths.items():
            label = ", ".join(names[i] for i in sorted(subset))
            print(f"  {{{label}}}  {ideal} -> {paid}")

    for size, expected_count in enumerate((1, 2, 7, 35), start=1):
        counts = Counter(maximum_depths(depths(table)) for table in monoids(size))
        count = sum(counts.values())
        assert count == expected_count
        print(
            f"Size {size}, {count} monoids, counts by (ideal maximum, paid maximum) "
            f"{dict(sorted(counts.items()))}"
        )
    print("Every paid path depth is at most the corresponding principal ideal depth")


if __name__ == "__main__":
    main()

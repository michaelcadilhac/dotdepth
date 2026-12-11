#!/usr/bin/env python3
"""Check the finite ordered monoids in the mixed first-step example."""

from collections import deque
from itertools import combinations, combinations_with_replacement, product


def multiply(left, right):
    """Apply the transformations in reading order."""
    return tuple(right[state] for state in left)


def below(left, right):
    return all(x <= y for x, y in zip(left, right))


def omega(transformation):
    value = transformation
    powers = set()
    while value not in powers:
        powers.add(value)
        value = multiply(value, transformation)
    idempotents = [value for value in powers if multiply(value, value) == value]
    assert len(idempotents) == 1
    return idempotents[0]


def generated_monoid(unit, generators):
    queue = deque([unit])
    elements = {unit}
    while queue:
        current = queue.popleft()
        for generator in generators:
            following = multiply(current, generator)
            if following not in elements:
                elements.add(following)
                queue.append(following)
    return elements


def check_ordered_monoid(elements, unit):
    for x in elements:
        assert below(x, x)
        assert multiply(unit, x) == x == multiply(x, unit)
        square = multiply(x, x)
        assert square == multiply(square, x)

    for x, y in product(elements, repeat=2):
        assert multiply(x, y) in elements
        if below(x, y) and below(y, x):
            assert x == y

    for x, y, z in product(elements, repeat=3):
        assert multiply(multiply(x, y), z) == multiply(x, multiply(y, z))
        if below(x, y):
            assert below(multiply(z, x), multiply(z, y))
            assert below(multiply(x, z), multiply(y, z))
            if below(y, z):
                assert below(x, z)


def all_upsets(elements):
    comparisons = [(x, y) for x, y in product(elements, repeat=2) if x != y and below(x, y)]
    return {
        frozenset(subset)
        for size in range(len(elements) + 1)
        for subset in combinations(elements, size)
        if all(x not in subset or y in subset for x, y in comparisons)
    }


def check_upsets(elements, upsets):
    assert frozenset() in upsets and frozenset(elements) in upsets
    for left, right in product(upsets, repeat=2):
        assert left | right in upsets and left & right in upsets

    for context_left, context_right, upset in product(elements, elements, upsets):
        quotient = frozenset(
            value for value in elements
            if multiply(multiply(context_left, value), context_right) in upset
        )
        assert quotient in upsets


UNIT = (0, 1, 2)
EXTENSIVE = (0, 2, 2)
INCREMENT = (1, 2, 2)
DECREMENT = (0, 0, 1)
E = (0, 1, 1)
ZERO = (0, 0, 0)


def check_example(a, expected_elements, expected_idempotents, expected_upsets, separator):
    elements = generated_monoid(UNIT, (a, DECREMENT))
    assert elements == expected_elements
    check_ordered_monoid(elements, UNIT)
    assert sum(multiply(x, x) == x for x in elements) == expected_idempotents
    upsets = all_upsets(elements)
    assert len(upsets) == expected_upsets
    check_upsets(elements, upsets)

    assert below(UNIT, a)
    assert multiply(a, DECREMENT) == E == omega(E)
    t = omega(DECREMENT)
    assert t == multiply(DECREMENT, DECREMENT) == ZERO
    sandwich = multiply(multiply(E, t), E)
    assert sandwich == ZERO and below(sandwich, E) and not below(E, sandwich)
    assert separator == {x for x in elements if below(E, x)}
    assert separator in upsets and E in separator and sandwich not in separator
    print(
        f"a={a}: {len(elements)} elements, {expected_idempotents} idempotents, "
        f"and {len(upsets)} upsets"
    )


def screen_chains():
    expected_counts = ((1, 1), (9, 6), (100, 50))
    for states, expected in enumerate(expected_counts, start=1):
        unit = tuple(range(states))
        transformations = tuple(combinations_with_replacement(range(states), states))
        eligible = 0
        failures = set()
        for a, b in product(transformations, repeat=2):
            a_omega = omega(a)
            if not below(unit, a_omega):
                continue
            eligible += 1
            e = omega(multiply(a_omega, b))
            t = omega(b)
            if not below(e, multiply(multiply(e, t), e)):
                failures.add((a, b))

        pair_count = len(transformations) ** 2
        assert (pair_count, eligible) == expected
        assert failures == ({(EXTENSIVE, DECREMENT)} if states == 3 else set())
        print(f"{states} states: {pair_count} pairs, {eligible} eligible, {len(failures)} failures")


def main():
    check_example(
        EXTENSIVE, {UNIT, EXTENSIVE, DECREMENT, E, (0, 0, 2), ZERO},
        expected_idempotents=5, expected_upsets=8, separator={UNIT, EXTENSIVE, E},
    )
    a_omega = omega(EXTENSIVE)
    assert a_omega == EXTENSIVE and below(UNIT, a_omega)
    assert omega(multiply(a_omega, DECREMENT)) == E

    check_example(
        INCREMENT, {UNIT, INCREMENT, DECREMENT, (2, 2, 2), E, (1, 1, 2), ZERO, (1, 1, 1)},
        expected_idempotents=6, expected_upsets=10,
        separator={UNIT, INCREMENT, (2, 2, 2), E, (1, 1, 2), (1, 1, 1)},
    )
    e = omega(multiply(omega(INCREMENT), DECREMENT))
    assert e == (1, 1, 1) == multiply(multiply(e, ZERO), e)
    screen_chains()


if __name__ == "__main__":
    main()

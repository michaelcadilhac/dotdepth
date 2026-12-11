#!/usr/bin/env python3
"""Exhaust the finite generator bound for the binary example in round-boundary.md."""


N, E, O, X = range(4)
IDENTITY = tuple(range(4))
SINK = (X,) * 4
A = (N, O, E, X)
ODD_B = (E, X, E, X)
EVEN_B = (E, E, X, X)


def then(left, right):
    """Compose transformations in word order."""
    return tuple(right[state] for state in left)


def omega(value, multiply):
    power = value
    while multiply(power, power) != power:
        power = multiply(power, value)
    return power


def closure(unit, generators, multiply):
    reachable = {unit}
    pending = [unit]
    for left in pending:
        for right in generators:
            result = multiply(left, right)
            if result not in reachable:
                reachable.add(result)
                pending.append(result)
    return reachable


def source_product(left, right):
    odd, even, parity, capped_count = left
    next_odd, next_even, next_parity, next_count = right
    return (
        then(odd, next_odd),
        then(even, next_even),
        parity ^ next_parity,
        min(capped_count + next_count, 2),
    )


def row_product(left, right):
    even, parity, old, new = left
    next_even, next_parity, next_old, next_new = right
    return then(even, next_even), parity ^ next_parity, then(old, next_old), new ^ next_new


def finite_generators(sources):
    middle_values = {odd for odd, _, _, _ in sources}
    rows = set()
    for source in sources:
        odd, even, parity, capped_count = source
        # At every k >= 2 the upper witness preserves each b count below 2.
        new_labels = (parity,) if capped_count < 2 else (0, 1)
        old_labels = {odd}
        if source_product(source, source) == source:
            # Allow every middle image in an addition. This contains the
            # V_i-restricted choices for every i and retains the old label.
            old_labels.update(then(then(odd, middle), odd) for middle in middle_values)

        # Each row tracks one selected label in each coordinate. Products
        # choose one from each factor, and weakening can only discard labels.
        rows.update((even, parity, old, new) for old in old_labels for new in new_labels)
    return rows


def main():
    unit = (IDENTITY, IDENTITY, 0, 0)
    a = (A, A, 0, 0)
    b = (ODD_B, EVEN_B, 1, 1)
    sources = closure(unit, (a, b), source_product)
    even_cells = {(even, parity) for _, even, parity, _ in sources if even[N] != X and parity == 0}
    assert all(odd == SINK for odd, even, _, count in sources if even[N] != X and count == 2)

    generators = finite_generators(sources)
    rows = closure((IDENTITY, 0, IDENTITY, 0), generators, row_product)
    forbidden = {
        (even, parity, old, new)
        for even, parity, old, new in rows
        if (even, parity) in even_cells and old[N] != X and new == 1
    }
    assert not forbidden, forbidden

    # Old addition at a^omega using a^(omega+1), followed by multiplication
    # by b and then omega. The outer upper witness is (a^omega b)^(omega+1).
    h = omega(a, source_product)
    v = source_product(h, b)
    x = omega(v, source_product)
    upper = source_product(x, v)
    middle = source_product(h, a)[0]
    addition = then(then(h[0], middle), h[0])
    old = omega(then(addition, ODD_B), then)
    assert addition == A and addition != h[0]
    assert (x[1], x[2]) in even_cells and x[0] == SINK
    assert old[N] != X and upper[2] == 1
    witness = (x[1], x[2], old, upper[2])
    assert witness not in rows

    print(f"Extended source monoid size {len(sources)}")
    print(f"Projected generator bound has {len(generators)} rows")
    print(f"Product closure has {len(rows)} rows")
    print(f"All {len(even_cells)} even-gap, even-parity cells have zero forbidden rows")
    print(f"Observer cell of x {witness[:2]}")
    print(f"Original old action at a^omega {h[0]}")
    print(f"Added old action at a^omega {addition}")
    print(f"Accepting old action (ab)^omega {old}")
    print(f"Outer witness parity {upper[2]}")


if __name__ == "__main__":
    main()

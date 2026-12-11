"""Finite observer screen for distributed Σ3 insertions in dyadic spacers."""

from itertools import product
from math import factorial


ALPHABET = "abc#"


def observer(count_residue):
    # State tracks the prefix c(ab)+, an absorbing hit, and a c count.
    # A c or # immediately after c(ab)+ completes a clean delimited block.
    states = tuple(product(range(5), range(count_residue)))
    index = {state: i for i, state in enumerate(states)}
    moves = (
        (0, 0, 1, 0),  # inactive
        (2, 0, 1, 0),  # immediately after c
        (0, 3, 1, 0),  # after a
        (2, 0, 4, 4),  # after one or more ab pairs
        (4, 4, 4, 4),  # hit
    )
    return {
        letter: tuple(index[moves[phase][i], (residue + (letter == "c")) % count_residue]
                      for phase, residue in states)
        for i, letter in enumerate(ALPHABET)
    }


def multiply(left, right):
    return tuple(right[i] for i in left)


def identity(action):
    return tuple(range(len(action)))


def power(action, exponent):
    result = identity(action)
    while exponent:
        if exponent % 2:
            result = multiply(result, action)
        action = multiply(action, action)
        exponent //= 2
    return result


def omega(action):
    return power(action, factorial(len(action)))


def finite_pair(generators, n, base):
    a, b, c, marker = (generators[letter] for letter in ALPHABET)
    ab = multiply(a, b)
    lower, upper = marker, marker
    cutoff = (n + 1) // 2
    for j in range(1, n + 1):
        count = base ** j
        flank = power(ab, count)
        middle = multiply(c, flank)
        block = multiply(multiply(middle, a), flank)
        spacer = power(block, count)
        partner = multiply(multiply(spacer, middle), spacer) if j >= cutoff else spacer
        lower = multiply(multiply(lower, spacer), lower)
        upper = multiply(multiply(upper, partner), upper)
    return lower, upper


def ground_pair(generators, n, base):
    a, b, c, marker = (generators[letter] for letter in ALPHABET)
    ab = multiply(a, b)
    lower, upper = marker, marker
    cutoff = (n + 1) // 2
    for j in range(1, n + 1):
        if j < cutoff:
            count = base ** j
            flank = power(ab, count)
            block = multiply(multiply(multiply(c, flank), a), flank)
            spacer = power(block, count)
            partner = spacer
        else:
            # q=c(ab)^ω ≤₂ p=c(ab)^ω a(ab)^ω. This is the Σ2
            # insertion over ab with middle a, followed by a common c.
            flank = omega(ab)
            q = multiply(c, flank)
            p = multiply(multiply(q, a), flank)
            # Σ3 insertion, then common product. These are exact term
            # constructions; the two sides of the sandwich reuse p.
            spacer = omega(p)
            partner = multiply(multiply(spacer, q), spacer)
        lower = multiply(multiply(lower, spacer), lower)
        upper = multiply(multiply(upper, partner), upper)
    return lower, upper


def ground_upper(generators):
    unit = identity(next(iter(generators.values())))
    monoid = [unit]
    index = {unit: 0}
    for action in monoid:
        for letter in generators.values():
            result = multiply(action, letter)
            if result not in index:
                index[result] = len(monoid)
                monoid.append(result)
    assert all(multiply(action, omega(action)) == omega(action) for action in monoid)
    table = tuple(tuple(index[multiply(x, y)] for y in monoid) for x in monoid)
    omegas = tuple(index[omega(x)] for x in monoid)
    letters = tuple(index[g] for g in generators.values())
    edges = [(0, 0)]
    seen = set(edges)
    for x, y in edges:
        for a in letters:
            for pair in ((x, table[y][a]), (table[x][a], table[y][a])):
                if pair not in seen:
                    seen.add(pair)
                    edges.append(pair)
    sizes = [len(seen)]
    # This is an upper estimate. Scalar-matched transitivity can use an
    # incompatible middle term, so membership is no positive certificate.
    for _ in (2, 3):
        pairs = {(i, i) for i in range(len(monoid))}
        for low, high in seen:
            e = omegas[high]
            pairs.add((e, table[table[e][low]][e]))
        while True:
            before = set(pairs)
            pairs.update((omegas[x], omegas[y]) for x, y in before)
            for x, y in before:
                for u, v in before:
                    pairs.add((table[x][u], table[y][v]))
                    if y == u:
                        pairs.add((x, v))
            if pairs == before:
                break
        seen = pairs
        sizes.append(len(seen))
    return index, seen, sizes


def main():
    for residue in (1, 2, 3, 5, 7, 11, 13):
        generators = observer(residue)
        base = factorial(len(next(iter(generators.values()))))
        cases = set()
        for n in range(2, 65):
            actual = finite_pair(generators, n, base)
            replay = ground_pair(generators, n, base)
            assert actual == replay, (residue, n)
            assert actual[0] != actual[1]
            cases.add(actual)
        print(f"modulus {residue}: 63 finite/replay checks, {len(cases)} endpoint pairs",
              flush=True)
        if residue == 1:
            index, upper, sizes = ground_upper(generators)
            assert all((index[x], index[y]) in upper for x, y in cases)
            assert all((index[y], index[x]) not in upper for x, y in cases)
            print(f"aperiodic upper: {len(index)} actions, {sizes} pairs at levels 1–3; "
                  "all reversed pairs excluded", flush=True)


if __name__ == "__main__":
    main()

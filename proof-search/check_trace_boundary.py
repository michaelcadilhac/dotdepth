#!/usr/bin/env python3
"""Compute the syntactic monoid and verify the finite claims for U."""

from itertools import product


ALPHABET = "bc"
SCAN, B, BB, GAP, GAP_B, GAP_BB, HIT = range(7)

# The NFA accepts A*bbc(bc)*bbcA*. Determinization and complementation
# give a complete DFA for U.
NFA = (
    ((SCAN, B), (SCAN,)),
    ((BB,), ()),
    ((), (GAP,)),
    ((GAP_B,), ()),
    ((GAP_BB,), (GAP,)),
    ((), (HIT,)),
    ((HIT,), (HIT,)),
)


def reachable(start, step):
    """Return reachable objects with shortest representative words."""
    representatives = {start: ""}
    pending = [start]
    for value in pending:
        for index, letter in enumerate(ALPHABET):
            after = step(value, index)
            if after not in representatives:
                representatives[after] = representatives[value] + letter
                pending.append(after)
    return representatives


def subset_step(states, letter):
    return frozenset(after for state in states for after in NFA[state][letter])


def minimal_dfa():
    subsets = list(reachable(frozenset({SCAN}), subset_step))
    accepting = [HIT not in states for states in subsets]
    transitions = [
        tuple(subsets.index(subset_step(states, letter)) for letter in range(2))
        for states in subsets
    ]

    # Refine by acceptance and the classes of the two successors.
    classes = [int(not accepts) for accepts in accepting]
    while True:
        signatures = {}
        refined = [
            signatures.setdefault((accepts, *(classes[q] for q in row)), len(signatures))
            for accepts, row in zip(accepting, transitions)
        ]
        if refined == classes:
            break
        classes = refined

    first = [classes.index(state) for state in range(len(signatures))]
    dfa = tuple(tuple(classes[q] for q in transitions[i]) for i in first)
    final = {state for state, i in enumerate(first) if accepting[i]}
    return len(subsets), dfa, final


def then(left, right):
    """Compose word actions in reading order."""
    return tuple(right[state] for state in left)


def positive_powers(value):
    powers = []
    while value not in powers:
        powers.append(value)
        value = then(value, powers[0])
    cycle_start = powers.index(value)
    return powers, len(powers) - cycle_start


def main():
    subset_count, dfa, final = minimal_dfa()
    state_words = reachable(0, lambda state, letter: dfa[state][letter])
    assert len(state_words) == len(dfa)

    identity = tuple(range(len(dfa)))
    actions = tuple(zip(*dfa))
    monoid = reachable(identity, lambda value, letter: then(value, actions[letter]))
    b, c = actions
    bc = then(b, c)
    d = then(then(b, b), c)
    cc = then(c, c)

    # Every element is represented by a word. The eventual period of each
    # element is one, so its last distinct positive power is its omega power.
    orbits = {value: positive_powers(value) for value in monoid}
    assert all(period == 1 for _, period in orbits.values())
    v = orbits[bc][0][-1]
    f_period = then(then(then(v, cc), v), d)
    m = orbits[f_period][0][-1]
    assert then(m, m) == m and m[0] in final

    positive_gaps, _ = orbits[bc]
    gaps = list(dict.fromkeys([identity, *positive_gaps]))
    forbidden = [then(then(d, gap), d) for gap in gaps]
    contextual = {
        then(then(left, core), right)
        for left, core, right in product(monoid, forbidden, monoid)
    }
    rejecting = {value for value in monoid if value[0] not in final}
    assert contextual == rejecting and m not in contextual

    # The same finite power orbits also cover every positive n and j in
    # the approximants ((bc)^n cc (bc)^n d)^j.
    approximants = {
        value for gap in positive_gaps
        for value in orbits[then(then(then(gap, cc), gap), d)][0]
    }
    assert all(value[0] in final for value in approximants)

    print(f"{subset_count} reachable subsets, {len(dfa)} minimal DFA states")
    print("state  word       b  c  accepts U")
    for state, (after_b, after_c) in enumerate(dfa):
        word = state_words[state] or "epsilon"
        print(f"{state:<6} {word:<10} {after_b}  {after_c}  {state in final}")
    print(f"syntactic monoid size {len(monoid)}")
    print(f"idempotents {sum(then(value, value) == value for value in monoid)}")
    exponent = max(len(powers) for powers, _ in orbits.values())
    print(f"aperiodic with least common stabilization exponent {exponent}")
    print(f"(bc)* orbit {gaps}")
    print(f"mu(f) = {m} = mu({monoid[m]}); idempotent and accepting")
    print(f"forbidden core images {sorted(set(forbidden))}")
    context_products = len(monoid) ** 2 * len(gaps)
    print(f"all {context_products} gap and context products give {sorted(contextual)}")
    print(f"all positive approximants give the accepting images {sorted(approximants)}")


if __name__ == "__main__":
    main()

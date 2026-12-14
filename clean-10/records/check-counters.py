"""Finite checks for the counter proof. Use Python 3.9+ with assertions.

The join test uses the singleton projection proved in Example ex:join.
The product test constructs actual tuples, without enumerating a power set.
"""
from functools import cache
from itertools import product
from math import factorial


def can_continue(limit, level, unresolved):
    """unresolved[n,k,i] contains distinct input sets E at depth n."""
    inputs = {}
    for (n, k, i), values in unresolved.items():
        assert 0 <= k < n <= limit and 1 < i <= level
        inputs.setdefault((k, i), set()).update(values)

    def fresh(k, i):
        return len(inputs.get((k, i), ()))

    def visit(current, saved):
        n = len(saved)
        for (k, i), count in current.items():
            if count and unresolved.get((n, k, i)):
                if n == limit:
                    return True
                remainder = current.copy()
                remainder[k, i] -= 1
                nxt = saved[k].copy()
                nxt[n, i-1] = fresh(n, i-1)
                if visit(nxt, saved+[remainder]):
                    return True
        return False

    return visit({(0, level): fresh(0, level)}, [{}])


def semilattice(d):
    top = (1 << d) - 1
    atoms = [1 << i for i in range(d)]
    monoid = [0, *atoms, top]

    def join(x, y):
        z = x | y
        return z if z in monoid else top

    # Images of pairs (scattered subword, word), generated componentwise.
    pairs = {(0, 0)}
    while True:
        new = {(join(a, x), join(b, y)) for a, b in pairs
               for y in atoms for x in (0, y)}
        if new <= pairs:
            break
        pairs |= new
    assert pairs == {(x, y) for x, y in product(monoid, repeat=2)
                     if join(x, y) == y}
    unresolved = {(e, m) for e, m in product(monoid, repeat=2)
                  if join(join(e, m), e) != e}
    assert all((m, e) not in pairs for e, m in unresolved)
    U = {frozenset([e]) for e, _ in unresolved}
    assert len(U) == d+1
    assert not can_continue(1, 3, {(1, 0, 3): set()})
    for N in range(1, 2*d+4):
        # Only these indices can be chosen. At each new level-two
        # coordinate the unit witness suffices to make one choice.
        gates = {(n, 0, 3): U for n in range(1, N+1)}
        for n in range(2, N+1):
            gates[n, n-1, 2] = {frozenset([0])}
        assert can_continue(N, 3, gates) == (N <= 2*d+2)


@cache
def diagonal(k, scalar):
    return (scalar,) + tuple(frozenset([diagonal(p, scalar)])
                             for p in range(k))


@cache
def multiply(x, y):
    assert len(x) == len(y)
    # Two-element semilattice, identity 0, all unused levels suppressed.
    return (max(x[0], y[0]),) + tuple(
        frozenset(multiply(a, b) for a in E for b in F)
        for E, F in zip(x[1:], y[1:]))


def insert_unit(n, k, m):
    t = list(diagonal(n, 0))
    assert len(m) == k+1 and multiply(diagonal(k, 0), m) == m
    t[k+1] |= frozenset([m])
    return tuple(t)


def factorial_witnesses(N):
    states = {diagonal(N, 0)}
    for k in range(N):
        options = {diagonal(N, 0), insert_unit(N, k, diagonal(k, 1))}
        for p in range(k):
            x = insert_unit(k, p, diagonal(p, 1))
            options.add(insert_unit(N, k, x))
        assert len(options) == k+2
        states = {multiply(x, y) for x in states for y in options}
    assert len(states) == factorial(N+1)
    return len(states)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for d in range(2, 21):
        semilattice(d)
    print("Join monoids, d=2..20: unfiltered 2d+3, filtered 1")
    print("Distinct product witnesses, N=1..6:",
          [factorial_witnesses(n) for n in range(1, 7)])

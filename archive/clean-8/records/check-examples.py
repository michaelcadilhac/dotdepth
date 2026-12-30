"""Finite tests only. Run with Python 3.9+ and assertions enabled."""
from functools import cache, reduce
from itertools import combinations, product
from math import prod
from typing import NamedTuple


def subsets(xs):
    for k in range(len(xs) + 1):
        yield from map(frozenset, combinations(xs, k))


def single(x):
    return frozenset([x])


def omega(x, mul):
    p = x
    while mul(p, p) != p:
        p = mul(p, x)
    return p


def sets(mul):
    @cache
    def times(F, G):
        return frozenset(mul(x, y) for x in F for y in G)
    return times


def insert(times, F, m):
    assert times(F, F) == F
    return F | times(times(F, single(m)), F)


def cyclic():
    # Exponents modulo 4. Every positive bound here is a power of two.
    # Record its exponent, using -1 for an unrestricted factor.
    class Factor(NamedTuple):
        level: int
        supplier: tuple = ()
        log_bound: int = -1

    def size(X):
        return 4 << sum(size(k.supplier) for k in X)

    def mul(x, y):
        if isinstance(x, int):
            return (x + y) % 4
        assert len(x) == len(y)
        return (mul(x[0], y[0]), *(times(F, G) for F, G in zip(x[1:], y[1:])))

    times = sets(mul)
    cube = lambda t: mul(mul(t, t), t)

    def seed(X, a):
        if not X:
            return a
        return (a, *(single(seed(k.supplier, a)) for k in X))

    H = frozenset([0, 2])
    assert {times(H, A) for A in subsets(range(4))} == {
        frozenset(), H, frozenset([1, 3]), frozenset(range(4))}

    def raise_bound(X, F):
        i, Y, b = X[-1]
        if F == single(seed(Y, 0)):
            d = size(Y)  # The singleton unit has every subset as a right product.
        else:
            assert not Y and F == H
            d = 2
        assert d > b
        return X[:-1] + (Factor(i, Y, d),)

    def step(X, t, m, proof=None):
        # Follow a single successful insertion on the last factor.
        i, Y, _ = X[-1]
        G = insert(times, t[-1], m)
        assert G > t[-1]
        minus = raise_bound(X, t[-1])
        if i == 1:
            assert t == seed(minus, 0)
            if proof is None:
                assert m in {seed(Y, a) for a in range(4)}
            else:
                assert m == proof(Y)
            visited.append(minus)
        else:
            Z = Y + (Factor(i - 1, minus),)
            result = proof(Z)
            assert (result[:-1] if Y else result[0]) == m and t in result[-1]
        return omega(t, mul)[:-1] + (G,)

    X = (Factor(3),)
    x, e = seed(X, 1), seed(X, 0)
    y, f = (1, single(x)), (0, single(e))
    assert mul(x, cube(x)) == e and mul(y, cube(y)) == f
    visited = []

    def second(Z):
        assert seed(Z, 1) == x + (single(y),)
        r = step(Z, seed(Z, 0), y)
        u = mul(cube(seed(Z, 1)), r)
        assert u == cube(x) + (frozenset([cube(y), f]),)
        return u

    def first(Y):
        assert seed(Y, 1) == y and seed(Y, 0) == f
        r = step(Y, f, cube(x), second if Y[-1].level == 2 else None)
        assert r == (0, {e, cube(x)})
        assert mul(y, r) == (1, {x, e})
        return mul(y, r)

    out = step(X, e, 1, first)
    Xm = (Factor(3, (), 4),)
    Ym = (Factor(2, Xm, 64),)
    # Both copies of X retain bound 16. The last bound has exponent 4 * 2^64.
    assert visited == [Xm + (Factor(1, Ym, 4 << 64),)]
    assert out == (0, {0, 1}) and cube(out) == (0, set(range(4)))
    X2 = (Factor(2),)
    assert step(X2, e, 1, first) == out
    X16 = (Factor(2, (), 4),)
    assert visited[-1] == (Factor(1, X16, 64),)
    print("C4: levels two and three, two copies of the bound 16, full group by cubing")

    # Compare the two reversals at level two with different inner bounds.
    X4 = raise_bound(X2, H)
    assert X4 == (Factor(2, (), 2),)
    Y4 = (Factor(1, X4),)
    Y16 = (Factor(1, X16),)
    assert seed(Y4, 1) == seed(Y16, 1) == y
    h = (0, H)

    def obtain_h(X):
        assert X == X4

        def reverse(Y):
            assert Y == Y16
            return mul(mul(y, y), step(Y, f, mul(x, x)))

        return step(X, e, 2, reverse)

    r = step(Y4, f, h, obtain_h)
    assert r == (0, {e, h})

    def reverse_at_h(Y):
        assert Y == Y4
        return mul(first(Y), r)

    assert step(X2, h, 1, reverse_at_h) == (0, set(range(4)))
    # At 16 only powers of x occur inside. Identify them with C4 and
    # compute the entire unrestricted level-one output in these coordinates.
    powers = [seed(X16, a) for a in range(4)]
    assert h not in powers and out not in powers and len(set(powers)) == 4
    assert all(mul(powers[i], powers[j]) == powers[mul(i, j)]
               for i, j in product(range(4), repeat=2))
    Q = finite_case(range(4), mul, (0, 1), 1)
    assert r not in {(a, frozenset(powers[j] for j in F)) for a, F in Q}
    print("C4: inner bounds 4 and 16 distinguish the reversed outputs")


def finite_case(M, mul, generators, width):
    """Level-one factors supplied by M. width=0 checks only the subset monoid."""
    times = sets(mul)
    E = list(subsets(M))
    c = {F: len({times(F, A) for A in E}) for F in E}
    assert all(c[times(F, G)] <= min(c[F], c[G]) for F in E for G in E)
    active = set()
    for F in E:
        if times(F, F) != F:
            continue
        for m in M:
            G = insert(times, F, m)
            if G != F:
                assert times(F, G) == times(G, F) == G and c[G] < c[F]
                active.add(F)
    if not width:
        return

    seeds = {(s,) + (single(s),) * width for s in generators}

    def combine(x, y):
        return (mul(x[0], y[0]), *(times(F, G) for F, G in zip(x[1:], y[1:])))

    def generate(steps):
        seen, todo = set(steps), list(steps)
        while todo:
            t = todo.pop()
            for v in steps:
                w = combine(t, v)
                if w not in seen:
                    seen.add(w)
                    todo.append(w)
        return seen

    # The independent level-one middle test admits exactly M in these examples.
    assert {t[0] for t in generate(seeds)} == set(M)
    base_count = {s: len({mul(s, m) for m in M}) for s in M}

    def count(t):
        return base_count[t[0]] * prod(c[F] for F in t[1:])

    @cache
    def outputs(t, j):
        p = omega(t, combine)
        results = {p[:j] + (G,) + p[j+1:] for m in M
                   if (G := insert(times, t[j], m)) != t[j]}
        assert all(count(t) >= count(p) > count(r) for r in results)
        return results

    def saturate(P):
        # Apply every selected insertion to the current submonoid.
        steps = seeds.copy()
        while True:
            S = generate(steps)
            for t in S:
                for j, F in enumerate(t[1:], 1):
                    if (j, F) in P:
                        steps.update(outputs(t, j))
            if steps <= S:
                return S

    sources = list(product(range(1, width + 1), active))

    @cache
    def solve(bounds):
        steps = seeds.copy()
        for j, F in sources:
            if c[F] > bounds[j-1]:
                raised = bounds[:j-1] + (c[F],) + bounds[j:]
                for t in solve(raised):
                    if t[j] == F:
                        steps.update(outputs(t, j))
        return generate(steps)

    if width == 1:
        S = solve((0,))
        assert S == saturate(sources)
        return S

    # Independent simultaneous closures for the 957 historical test cases.
    # Only this comparison allows arbitrary subsets of strict sources.
    closure = {P: saturate(P) for P in subsets(sources)}
    for P, S in closure.items():
        steps = seeds.copy()
        for j, F in P:
            cut = frozenset((k, U) for k, U in P if k != j or c[U] > c[F])
            smaller = closure[cut]
            assert smaller <= S and all(c[t[j]] < c[F] for t in S - smaller)
            for t in smaller:
                if t[j] == F:
                    steps.update(outputs(t, j))
        assert generate(steps) == S

    patterns = set()
    for bounds in product(range(len(E) + 1), repeat=2):
        P = frozenset((j, F) for j, F in sources if c[F] > bounds[j-1])
        patterns.add(P)
        assert solve(bounds) == closure[P]
    return len(closure), len(patterns), solve.cache_info().currsize


def bounds():
    totals = []
    for n in (1, 2, 3):
        M = range(n)
        for cells in product(M, repeat=(n-1)**2):
            table = dict(zip(product(range(1, n), repeat=2), cells))

            def mul(x, y):
                return table.get((x, y), x + y)  # identity 0

            if all(mul(mul(x, y), z) == mul(x, mul(y, z))
                   for x, y, z in product(M, repeat=3)):
                totals.append(finite_case(M, mul, M, 2))
    assert len(totals) == 14
    assert tuple(map(sum, zip(*totals))) == (941, 163, 950)
    assert finite_case(range(4), lambda x, y: (x + y) % 4, (0, 1), 2) == (16, 9, 289)
    print("Two level-one factors: 1239 bound pairs, 172 patterns, 957 closure tests")


def factors():
    M = ("", "a", "b", "ab", "ba", "aba", "bab", "0")
    mul = lambda x, y: x + y if x + y in M else "0"
    Q = finite_case(M, mul, ("", "a", "b"), 1)
    times = sets(mul)
    P = times(*(insert(times, single(""), a) for a in "ab"))
    assert P == {"", "a", "b", "ab"} and times(P, P) == set(M)
    for a, v in (("a", "aba"), ("b", "bab")):
        assert reduce(times, [frozenset(M), single(a)] * 2 + [frozenset(M)]) == {"0", v}

    actual = {(s, F) for s, G in Q for F in subsets(G)}
    # Independent scattered-subword enumeration. Longer words can only
    # have zero above them, and zero always occurs by appending aa.
    expected = set()
    for n in range(5):
        for letters in product("ab", repeat=n):
            w = "".join(letters)
            G = {"0"} | {v for v in M[:-1] if letters in combinations(v, n)}
            expected.update((w if w in M else "0", F) for F in subsets(G))
    assert (len(Q), len(actual)) == (119, 430)
    assert actual == expected
    zero = {F for s, F in actual if s == "0"}
    assert {F for F in zero if not any(F < G for G in zero)} == {
        frozenset(["0", "aba"]), frozenset(["0", "bab"])}
    print(f"Factors: {len(Q)} occurrences, {len(actual)} after subsets")


def compose(x, y):
    return "".join(y[int(i)] for i in x)


def three_states():
    # E=0, O=1, X=2. Collapse the two constant-X pairs.
    one, zero = ("012", False), ("222", False)
    g, B, m = ("102", False), ("202", False), ("012", True)

    def mul(x, y):
        t = compose(x[0], y[0])
        return zero if t == "222" else (t, x[1] or y[1])

    p = mul(g, B)
    assert mul(g, g) == one and mul(B, B) == mul(p, B) == zero
    assert mul(B, p) == B and mul(p, p) == p
    times = sets(mul)
    K = times(insert(times, single(one), g), single(B))
    F = times(K, K)
    assert F == {zero, B, p} == times(F, F)
    assert mul(mul(m, B), B) == zero
    q = mul(mul(p, m), p)
    assert q in insert(times, F, m) - F and q != zero and q[1] and not p[1]
    print("Three states: the spurious insertion mixes both c bits")


def other_examples():
    times = sets(lambda x, y: x * y)
    coarse = {single(0), single(1)}
    for x in (0, 1):
        assert insert(times, single(x), x) == single(x)
        for y in (0, 1):
            assert times(single(x), single(y)) == single(x*y)
    assert insert(times, single(1), 0) == {0, 1} not in coarse

    assert (1 + 2) % 3 == 0 != (1 + 1) % 3
    a, b = "022", "001"
    M = ("012", a, b, compose(a, b), compose(b, a), compose(b, b))
    assert M == ("012", "022", "001", "011", "002", "000")
    assert all(compose(x, y) in M for x in M for y in M)
    finite_case(M, compose, (), 0)
    h, z = omega(compose(omega(a, compose), b), compose), omega(b, compose)
    assert (h, z, compose(compose(h, z), h)) == ("011", "000", "000")
    le = lambda x, y: all(i <= j for i, j in zip(x, y))
    assert le("012", a) and not le(h, z)
    print("Unary quotient and monotone maps verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    cyclic()
    bounds()
    factors()
    three_states()
    other_examples()

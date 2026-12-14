"""Finite tests only. Run with Python 3.9+ and assertions enabled."""
from functools import cache, reduce
from itertools import combinations, product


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
    # Exponents modulo 4. A tree is a tuple of (level, child, forbidden)
    # edges. The calculation checks one certificate, without enumerating O.
    def mul(x, y):
        if isinstance(x, int):
            return (x + y) % 4
        return (mul(x[0], y[0]), *(times(F, G) for F, G in zip(x[1:], y[1:])))

    times = sets(mul)

    def seed(X, a):
        if not X:
            return a
        return (a, *(single(seed(Y, a)) for _, Y, _ in X))

    def edge(i, Y=(), blocked=frozenset()):
        return (i, Y, blocked)

    def step(X, t, m, proof):
        # The branch always uses the last edge. Only insertion is blocked.
        i, Y, forbidden = X[-1]
        F = t[-1]
        assert F not in forbidden
        G = insert(times, F, m)
        assert G > F
        minus = X[:-1] + (edge(i, Y, forbidden | {F}),)
        if i == 1:
            letter = seed(Y, 1)
            assert t == seed(minus, 0) and m in (letter, cube(letter))
            visited.append(minus)
        else:
            Z = Y + (edge(i - 1, minus),)
            result = proof(Z)
            assert (result[:-1] if Y else result[0]) == m and t in result[-1]
        return omega(t, mul)[:-1] + (G,)

    X = (edge(3),)
    x, e = seed(X, 1), seed(X, 0)
    y, f = (1, single(x)), (0, single(e))
    cube = lambda t: mul(mul(t, t), t)
    assert mul(x, cube(x)) == e and mul(y, cube(y)) == f
    visited = []

    def second(Z):
        assert seed(Z, 1) == (1, single(1), single(y))
        r = step(Z, seed(Z, 0), y, None)
        u = mul(cube(seed(Z, 1)), r)
        assert u == cube(x) + (frozenset([cube(y), f]),)
        return u

    def first(Y):
        assert seed(Y, 1) == y and seed(Y, 0) == f
        r = step(Y, f, cube(x), second)
        assert r == (0, {e, cube(x)})
        assert mul(y, r) == (1, {x, e})
        return mul(y, r)

    out = step(X, e, 1, first)
    # Both copies of the level-three edge keep the first exclusion.
    Xm = (edge(3, (), single(single(0))),)
    Ym = (edge(2, Xm, single(single(e))),)
    assert visited == [Xm + (edge(1, Ym, single(single(f))),)]
    assert out == (0, {0, 1}) and cube(out) == (0, set(range(4)))
    # The earlier level-two calculation needs only one reversal.
    def shorter(Y):
        return mul(y, step(Y, f, cube(x), None))

    assert step((edge(2),), e, 1, shorter) == out
    F = insert(times, single(0), 2)
    assert times(F, F) == times(F, single(2)) == F == {0, 2}
    assert insert(times, F, 1) == set(range(4)) and omega(2, mul) == 0
    print("C4: two reversals, three exclusions, full group by cubing")


def finite_case(M, mul, generators, width):
    """Level-one edges to leaves. width=0 checks only the subset monoid."""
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

    @cache
    def outputs(t, j):
        p = omega(t, combine)
        return {p[:j] + (G,) + p[j+1:] for m in M
                if (G := insert(times, t[j], m)) != t[j]}

    def saturate(P):
        # All permissions applied simultaneously to the current submonoid.
        steps = seeds.copy()
        while True:
            S = generate(steps)
            for t in S:
                for j, F in enumerate(t[1:], 1):
                    if (j, F) in P:
                        steps.update(outputs(t, j))
            if steps <= S:
                return S

    if width == 1:
        return saturate({(1, F) for F in active})

    # Enumerate permission sets in increasing cardinality for deletion.
    # Omit idempotents incapable of any strict step.
    answers = {}
    for P in subsets(list(product(range(1, width + 1), active))):
        S = saturate(P)
        steps = seeds.copy()
        for j, F in P:
            smaller = answers[P - {(j, F)}]
            assert smaller <= S
            assert all(c[t[j]] < c[F] for t in S - smaller)
            for t in smaller:
                if t[j] == F:
                    steps.update(outputs(t, j))
        answers[P] = generate(steps)
        assert answers[P] == S
    return len(answers)


def deletion():
    tables = cases = 0
    for n in (1, 2, 3):
        M = range(n)
        for cells in product(M, repeat=(n-1)**2):
            table = dict(zip(product(range(1, n), repeat=2), cells))

            def mul(x, y):
                return table.get((x, y), x + y)  # identity 0

            if all(mul(mul(x, y), z) == mul(x, mul(y, z))
                   for x, y, z in product(M, repeat=3)):
                cases += finite_case(M, mul, M, 2)
                tables += 1
    print(f"Two level-one edges: {tables} tables, {cases} permission choices")
    print("C4:", finite_case(range(4), lambda x, y: (x + y) % 4, (0, 1), 2),
          "permission choices")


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
    deletion()
    factors()
    three_states()
    other_examples()

"""Finite checks for clean-12. Run with Python 3.9+ and assertions enabled."""
from collections import Counter
from functools import cache
from itertools import combinations, product


def single(x):
    return frozenset([x])


def subsets(F):
    for size in range(len(F) + 1):
        yield from map(frozenset, combinations(F, size))


def downward(pairs):
    return {(s, T) for s, F in pairs for T in subsets(F)}


def set_product(mul):
    @cache
    def times(F, G):
        return frozenset(mul(x, y) for x in F for y in G)
    return times


def enlarge(times, E, m):
    assert times(E, E) == E
    return E | times(times(E, single(m)), E)


def generate(seeds, mul):
    seen, todo = set(seeds), list(seeds)
    while todo:
        x = todo.pop()
        for y in seeds:
            z = mul(x, y)
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


def next_relation(M, mul, previous, allowed=lambda e, m: True):
    """Close the generating inequalities under all contexts, then transitively."""
    R = {(x, x) for x in M}
    for m, e in previous:
        if mul(e, e) != e or not allowed(e, m):
            continue
        y = mul(mul(e, m), e)
        for a, b in product(M, repeat=2):
            R.add((mul(mul(a, e), b), mul(mul(a, y), b)))
    for z in M:
        R.update((x, y) for x, y in product(M, repeat=2)
                 if (x, z) in R and (z, y) in R)
    for x, y in R:
        for z in M:
            assert (mul(x, z), mul(y, z)) in R
            assert (mul(z, x), mul(z, y)) in R
            assert (y, z) not in R or (x, z) in R
    return R


def cones(M, R, project):
    return {(project(x), frozenset(project(y) for s, y in R if s == x))
            for x in M}


def cyclic(j):
    # Sparse derivation. Each tower element is (base, row_0, ..., row_{n-1}).
    # A row holds all j set coordinates. Only witnessed elements are stored.
    M = range(4)
    add = lambda a, b: (a + b) % 4
    known = [set() for _ in range(j + 1)]

    def remember(t):
        known[len(t) - 1].add(t)
        return t

    def beta(n, a):
        t = (a,)
        for k in range(n):
            t += ((single(t),) * j,)
        return t

    @cache
    def mul(t, u):
        assert len(t) == len(u)
        return (add(t[0], u[0]),) + tuple(
            tuple(times(F, G) for F, G in zip(row, other))
            for row, other in zip(t[1:], u[1:]))

    times = set_product(mul)

    def combine(t, u):
        assert t in known[len(t) - 1] and u in known[len(u) - 1]
        return remember(mul(t, u))

    def cube(t):
        return combine(combine(t, t), t)

    def insert(t, k, i, m, q=None):
        n = len(t) - 1
        assert 0 <= k < n and 1 <= i <= j and len(m) == k + 1
        assert mul(t, t) == t
        if i == 1:
            assert t in known[n] and m in known[k]
        else:
            assert n < j and q in known[n + 1]
            assert q[:k + 1] == m and t in q[n + 1][i - 2]
        row = t[k + 1]
        E = row[i - 1]
        G = enlarge(times, E, m)
        assert E < G
        new_row = row[:i - 1] + (G,) + row[i:]
        return remember(t[:k + 1] + (new_row,) + t[k + 2:])

    units = [remember(beta(n, 0)) for n in range(j + 1)]
    letters = [remember(beta(n, 1)) for n in range(j + 1)]
    for a, e in zip(letters, units):
        assert combine(a, cube(a)) == e
    g, x, y = letters[:3]
    e, f = units[1:3]
    r = None
    if j == 3:
        d = letters[3]
        r = combine(cube(d), insert(units[3], 2, 1, y))
        assert r[:2] == cube(x) and r[3][0] == {cube(y), f}
    q = combine(y, insert(f, 1, j - 1, cube(x), r))
    assert q[:1] == g and q[2][j - 2] == {x, e}
    t = insert(e, 0, j, g, q)
    assert t[:1] == units[0] and t[1][j - 1] == {units[0], g}
    if j == 3:
        # At N=3 repeat the derivation with the three nonidentity powers.
        # Check the sandwich identity even on ungenerated idempotents.
        for power in (1, 2, 3):
            gp, xp, yp, dp = [beta(n, power) for n in range(4)]
            r = combine(cube(dp), insert(units[3], 2, 1, yp))
            q = combine(yp, insert(f, 1, 2, cube(xp), r))
            u = insert(e, 0, 3, gp, q)
            for sets in product(subsets([beta(0, a) for a in M]), repeat=3):
                v = (0, sets)
                if mul(v, v) == v:
                    expected = sets[:2] + (enlarge(times, sets[2], gp),)
                    assert mul(mul(v, u), v) == (0, expected)
        print("C4, N=3: all first-coordinate middles resolved")
    full = cube(t)
    pairs = set()
    for a in M:
        u = combine(beta(1, a), full)
        pairs.add((u[0], frozenset(v[0] for v in u[1][j - 1])))
    R = set(product(M, repeat=2))
    for _ in range(j):
        R = next_relation(M, add, R)
        assert R == set(product(M, repeat=2))
    assert pairs == cones(M, R, lambda a: a)
    assert len(downward(pairs)) == 64
    print(f"C4, j={j}: 64 pairs on both sides")


def level_one(M, mul, seeds):
    """Full simultaneous closure at j=N=1."""
    assert generate(seeds, mul) == set(M)
    times = set_product(mul)

    def combine(t, u):
        return mul(t[0], u[0]), times(t[1], u[1])

    steps = {(a, single(a)) for a in seeds}
    while True:
        seen = generate(steps, combine)
        for a, F in seen:
            if combine((a, F), (a, F)) == (a, F):
                steps.update((a, enlarge(times, F, m)) for m in M)
        if steps <= seen:
            return seen


def factors():
    M = ("", "a", "b", "ab", "ba", "aba", "bab", "0")
    P = M + ("aa", "bb")
    mul = lambda x, y: x + y if x + y in M else "0"
    refined = lambda x, y: x + y if x + y in P else "0"
    project = lambda x: x if x in M else "0"
    assert generate(("", "a", "b"), refined) == set(P)
    assert all(project(refined(x, y)) == mul(project(x), project(y))
               for x, y in product(P, repeat=2))

    raw = level_one(M, mul, ("", "a", "b"))
    lower = downward(raw)
    coarse = next_relation(M, mul, set(product(M, repeat=2)))
    fine = next_relation(P, refined, set(product(P, repeat=2)))
    upper = downward(cones(M, coarse, project))
    better = downward(cones(P, fine, project))
    assert ("0", frozenset(["aba", "bab"])) in upper - lower

    # Every word of length >=4 has image zero and only zero above it.
    # Zero is always available above any word by appending aa.
    expected = set()
    for n in range(5):
        for letters in product("ab", repeat=n):
            w = "".join(letters)
            F = {"0"} | {v for v in M[:-1] if letters in combinations(v, n)}
            expected.update((project(w), T) for T in subsets(F))
    assert (len(raw), len(lower), len(upper)) == (119, 430, 440)
    assert expected == lower == better < upper
    assert Counter(x for x, F in upper - lower) == {"0": 2, "aba": 4, "bab": 4}
    assert {F for x, F in cones(P, fine, project) if x == "0"} == {
        single("0"), frozenset(["0", "aba"]), frozenset(["0", "bab"])}
    print(f"Factors: {len(raw)} tuples, {len(lower)} lower pairs, "
          f"{len(upper)} coarse and {len(better)} refined upper pairs")


def maps():
    # Trivial group part, pointwise order as the finite lattice comparison.
    def mul(x, y):
        return "".join(y[int(i)] for i in x)

    def le(x, y):
        return all(i <= j for i, j in zip(x, y))

    unit, a, b = "012", "022", "001"
    M = (unit, a, b, mul(a, b), mul(b, a), mul(b, b))
    assert M == ("012", "022", "001", "011", "002", "000")
    assert generate((unit, a, b), mul) == set(M)
    base = {(x, y) for x, y in product(M, repeat=2) if le(x, y)}
    assert all(le(mul(x, z), mul(y, z)) and le(mul(z, x), mul(z, y))
               for x, y in base for z in M)
    h, z = mul(a, b), mul(b, b)
    assert le(unit, a) and all(mul(e, e) == e for e in (a, h, z))
    assert mul(mul(h, z), h) == z and not le(h, z)
    R1 = next_relation(M, mul, set(product(M, repeat=2)), le)
    assert (z, h) in R1
    reversal = next_relation(M, mul, R1)
    forward = next_relation(M, mul, R1, le)
    assert (h, z) in reversal - forward and forward <= base
    print("Six maps: reversal alone admits 011 -> 000, the forward test excludes it")


def singleton_base():
    """The distinction between the two comparisons in Section 4.2."""
    generated = level_one((1,), max, (1,))
    only = (1, single(1))
    assert generated == {only}
    request = (1, frozenset())
    assert request[1] <= only[1]
    # At depth two, no combination of the sole input with itself adds
    # another member. The first inclusion below is therefore impossible.
    assert not single(request) <= single(only)
    assert all(any(x[0] == y[0] and x[1] <= y[1] for y in generated)
               for x in single(request))
    print("One-element monoid: recursive comparison holds, literal inclusion fails")


def depth_two():
    """The greatest tuple on every tuple for j=1 and the unary nonemptiness morphism."""
    M = (0, 1)
    M1 = tuple(product(M, subsets(M)))
    times = set_product(max)

    def mul1(x, y):
        return max(x[0], y[0]), times(x[1], y[1])

    times1 = set_product(mul1)

    def mul2(x, y):
        return mul1(x[0], y[0]), times1(x[1], y[1])

    O1 = level_one(M, max, M)
    O2 = {((s, single(s)), single((s, single(s)))) for s in M}
    # No higher level comparison is ever used, so N=2 already gives all O2.
    while True:
        old = O2.copy()
        O2.update(mul2(x, y) for x, y in product(old, repeat=2))
        for x, F in old:
            if mul2((x, F), (x, F)) == (x, F):
                O2.update(((x[0], enlarge(times, x[1], m)), F) for m in M)
                O2.update((x, enlarge(times1, F, m)) for m in O1)
        if old == O2:
            break

    def le1(x, y):
        return x[0] == y[0] and x[1] <= y[1]

    def le2(x, y):
        return le1(x[0], y[0]) and all(any(le1(p, q) for q in y[1])
                                       for p in x[1])

    # Above any u are u itself and ua. If u is nonempty, so is every v above u.
    def possible(x):
        return all(x[0] <= m for m in x[1])

    M2 = set(product(M1, subsets(M1)))
    realized = {(x, F) for x, F in M2 if possible(x)
                and all(x[0] <= y[0] and possible(y) for y in F)}
    assert len(M2) == 2048
    assert O2 < realized == {x for x in M2 if any(le2(x, y) for y in O2)}
    # At epsilon and a^omega, every insertion can use the idempotent
    # representative itself. Check the slot formula using the generated
    # depth-one sets, then distinguish inclusion from recursive comparison.
    greatest = {}
    for s in M:
        g = ((s, frozenset(m for m in M if s <= m)),
             frozenset(t for t in O1 if s <= t[0]))
        greatest[s] = g
        assert g in O2
        assert all(x[1] <= g[0][1] and F <= g[1] for x, F in O2 if x[0] == s)
        assert {x for x in M2 if le2(x, g)} == {x for x in realized if x[0][0] == s}
    assert all(mul2(greatest[s], greatest[t]) == greatest[max(s, t)]
               for s, t in product(M, repeat=2))
    assert greatest[0] != ((0, single(0)), single((0, single(0))))
    # At depth two distinct sets can dominate one another.
    a, b = (0, single(0)), (0, frozenset(M))
    x, y = (a, single(b)), (a, frozenset((a, b)))
    assert x != y and le2(x, y) and le2(y, x)
    print(f"Depth two: {len(M2)} tuples, {len(O2)} generated, "
          f"{len(realized)} realized, greatest tuples and products checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    cyclic(2)
    cyclic(3)
    factors()
    maps()
    singleton_base()
    depth_two()

"""Finite checks for one insertion at an omega power and the paper's examples."""
from functools import cache
from itertools import combinations, product


def subsets(xs):
    for k in range(len(xs) + 1):
        yield from map(frozenset, combinations(xs, k))


def greatest_member():
    # At one word and one old value, including absent old values.
    sets = list(subsets(range(3)))
    checked = 0
    for family in subsets(sets):
        for present, D in product((False, True), sets):
            greatest = (D in family and all(F <= D for F in family))
            required = greatest if present else not family
            query = all(any(J <= F for F in family) == (present and J <= D)
                        for J in sets)
            assert query == required
            checked += 1
    print(f"{checked} instances of the greatest-member equivalence verified")


def monoid_check(monoid, one, mult):
    assert all(mult(one, x) == mult(x, one) == x for x in monoid)
    assert all(mult(mult(x, y), z) == mult(x, mult(y, z))
               for x, y, z in product(monoid, repeat=3))

    # A factorial exponent works uniformly, even for noninvertible elements.
    omega = {}
    for l in monoid:
        p = l
        for n in range(2, len(monoid) + 1):
            base = p
            for _ in range(n - 1):
                p = mult(p, base)
        assert mult(p, p) == p
        omega[l] = p

    # Independently find the first idempotent among the positive powers.
    expected_power = {}
    for l in monoid:
        q = l
        for _ in monoid:
            if mult(q, q) == q:
                expected_power[l] = q
                break
            q = mult(q, l)
    assert omega == expected_power

    @cache
    def mul(F, G):
        return frozenset(mult(x, y) for x in F for y in G)

    def insert(l, F, m):
        # Only the active set is tested for idempotence.
        assert mul(F, F) == F
        return omega[l], F | mul(mul(F, frozenset({m})), F)

    def star(F, J):
        # Independently enumerate paths starting in F with steps in JF.
        steps = mul(J, F)
        reached, todo = set(F), list(F)
        while todo:
            x = todo.pop()
            for y in steps:
                z = mult(x, y)
                if z not in reached:
                    reached.add(z)
                    todo.append(z)
        return frozenset(reached)

    sets = list(subsets(monoid))
    ideals = {F: {mul(F, X) for X in sets} for F in sets}
    ranks = {F: len(sets) - len(ideals[F]) for F in sets}
    for F, G in product(sets, repeat=2):
        assert ranks[mul(F, G)] >= max(ranks[F], ranks[G])
    singles = simultaneous = 0
    for F in sets:
        if mul(F, F) != F:
            continue
        updates = {}
        for m in monoid:
            G = F | {mult(mult(f, m), g) for f in F for g in F}
            updates[m] = insert(one, F, m)[1]
            assert mul(F, G) == mul(G, F) == G
            if F != G:
                # G need not be idempotent. Check the strict ideal inclusion.
                assert ideals[G] < ideals[F] and ranks[G] > ranks[F]
            for l in monoid:
                p, result = insert(l, F, m)
                q = expected_power[l]
                assert (p, result) == (q, G)
                assert (mult(q, p), mul(F, result)) == (p, result)
                assert (mult(p, q), mul(result, F)) == (p, result)
                singles += 1

        for J in sets:
            lower = F | mul(mul(F, J), F)
            target = star(F, J)
            for order in (sorted(J), sorted(J, reverse=True)):
                P = F
                for m in order:
                    P = mul(P, updates[m])
                assert lower <= P <= target
                if F == {one} and one in J and mul(J, J) == J:
                    assert P == J
                # Powers of the product stabilize at F(JF)* in this round.
                X = P
                while (Y := mul(X, P)) != X:
                    assert X < Y <= target
                    X = Y
                assert X == target and mul(X, X) == X
            simultaneous += 1
    print(f"{singles} single and {simultaneous} simultaneous checks "
          f"on {len(monoid)} elements")
    return mul, insert


def first_level():
    M = ('', 'a', 'b', 'ab', 'ba', 'aba', 'bab', '0')

    def mult(x, y):
        return x + y if x + y in M else '0'

    mul, insert = monoid_check(M, '', mult)
    I = frozenset({''})
    _, A = insert('', I, 'a')
    _, B = insert('', I, 'b')
    P = mul(A, B)
    assert A == {'', 'a'} and B == {'', 'b'}
    assert (A | B) < P == {'', 'a', 'b', 'ab'}
    assert mul(P, P) == set(M)
    for letter, target in [('a', 'aba'), ('b', 'bab')]:
        singleton = frozenset({letter})
        assert mul(mul(singleton, frozenset(M)), singleton) == {'0', target}

    # Exact ordinary occurrences. At level one all middle values qualify.
    Q = {(s, frozenset({s})) for s in M}
    for n in range(1, 2 ** len(M)):
        old = Q.copy()
        Q |= {insert(s, F, m) for s, F in old if mul(F, F) == F for m in M}
        while True:
            products = {(mult(s, t), mul(F, G)) for s, F in Q for t, G in Q}
            if products <= Q:
                break
            Q |= products
        if Q == old:
            break
    else:
        raise AssertionError("example did not stabilize")

    # Independent enumeration of the first round. The only idempotents of M
    # are the identity and zero. Inserting at zero changes nothing. At the
    # identity an inserted factor is optional in the second coordinate.
    assert {s for s in M if mult(s, s) == s} == {'', '0'}
    seen = {('', I)}
    todo = list(seen)
    while todo:
        s, F = todo.pop()
        steps = {(mult(s, a), frozenset(mult(x, a) for x in F)) for a in 'ab'}
        steps.update((s, F | {mult(x, m) for x in F}) for m in M)
        todo.extend(steps - seen)
        seen.update(steps)
    assert n == 2 and Q == seen and len(Q) == 119
    assert ('', P) in Q and ('', frozenset(M)) in Q

    # All nonzero targets have length <= 3, so any longer word has support
    # {0}. Zero always occurs above a finite word by appending aa.
    actual = {(s, F) for s, G in Q for F in subsets(G)}
    expected = set()
    for n in range(5):
        for letters in product("ab", repeat=n):
            w = ''.join(letters)
            G = {'0'}
            for v in M[:-1]:
                if letters in combinations(v, n):
                    G.add(v)
            expected.update((w if w in M else '0', F) for F in subsets(G))
    assert actual == expected and len(actual) == 430
    zero = {F for s, F in actual if s == '0'}
    assert {F for F in zero if not any(F < G for G in zero)} == {
        frozenset({'0', 'aba'}), frozenset({'0', 'bab'})}
    print(f"{len(Q)} generated pairs, {len(actual)} pairs after taking subsets")


def composition(x, y):
    return ''.join(y[int(i)] for i in x)


def finite_approximation():
    # With all regular languages as the lattice, equality
    # is the comparison. Before identification only the same image can
    # supply a middle value. Both images have an idempotent witness.
    H = (1, 0)
    mul, insert = monoid_check(H, 1, lambda x, y: x * y)
    Q = {x: {frozenset({x})} for x in H}
    for x, y in product(H, repeat=2):
        assert {mul(F, G) for F in Q[x] for G in Q[y]} == Q[x * y]
    for x in H:
        assert all(insert(x, F, x) == (x, F) for F in Q[x])
    coarse = Q[0] | Q[1]
    _, updated = insert(0, frozenset({1}), 0)
    assert updated == frozenset(H) and updated not in coarse
    print("Identifying all words loses stability in the unary example")


def cyclic():
    # In additive notation the identity is 0 and the generator is 1.
    M = frozenset(range(4))
    mul, insert = monoid_check(range(4), 0, lambda x, y: (x + y) % 4)
    I = frozenset({0})
    _, G = insert(0, I, 1)
    assert G == {0, 1} and mul(G, G) == {0, 1, 2}
    assert mul(mul(G, G), G) == M
    _, F = insert(0, I, 2)
    assert F == {0, 2} and mul(F, F) == F
    assert insert(0, F, 1) == (0, M)
    # Multiplying F by {2} gives the same set with a nonidempotent old image.
    assert mul(F, frozenset({2})) == F
    assert insert(2, F, 1) == (0, M)
    # In a copy, D(a)^omega = {0} is smaller than D(a^omega) = M.
    K = frozenset({1})
    K = mul(mul(K, K), mul(K, K))
    assert K == I < M and mul(K, M) == mul(M, K) == M
    print("The cyclic example recovers the full group by cubing")


def base_comparison():
    a, b = "022", "001"
    M = ("012", a, b, composition(a, b), composition(b, a), composition(b, b))
    assert M == ('012', '022', '001', '011', '002', '000')
    assert all(composition(x, y) in M for x, y in product(M, repeat=2))
    monoid_check(M, '012', composition)
    h, z = M[3], M[5]
    assert all(composition(x, x) == x for x in (a, h, z))
    assert composition(composition(h, z), h) == '000'
    assert all(i <= j for i, j in zip('012', a))
    assert not all(i <= j for i, j in zip(h, z))
    print("The monotone-map example requires the forward base comparison")


if __name__ == "__main__":
    greatest_member()
    first_level()
    finite_approximation()
    cyclic()
    base_comparison()

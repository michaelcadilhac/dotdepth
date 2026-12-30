"""Independent finite checks for the common-witness, power, and base examples."""
from itertools import combinations, product
from functools import cache


def subsets(xs):
    for k in range(len(xs) + 1):
        yield from map(frozenset, combinations(xs, k))


def greatest_member():
    # Lemma 13 at one word and one old value, including absent old values.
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


def monoid_check(monoid, mult):
    @cache
    def mul(F, G):
        return frozenset(mult(x, y) for x in F for y in G)

    def insert(F, J):
        G = F
        while True:
            next_set = F | mul(mul(G, J), F)
            if next_set == G:
                return G
            G = next_set

    def rank(F):
        return len(sets) - len({mul(F, X) for X in sets})

    sets = list(subsets(monoid))
    ranks = {F: rank(F) for F in sets}
    for F, G in product(sets, repeat=2):
        assert ranks[mul(F, G)] >= max(ranks[F], ranks[G])
    updates = 0
    for F in sets:
        if mul(F, F) != F:
            continue
        for J in sets:
            G = insert(F, J)
            assert mul(F, G) == mul(G, F) == mul(G, G) == G
            assert F == G or ranks[F] < ranks[G]
            assert insert(F, mul(mul(F, J), F)) == G
            P = F
            for m in sorted(J):
                P = mul(P, insert(F, frozenset({m})))
            X = P
            for _ in monoid:
                X = mul(X, P)
            assert X == G
            updates += 1
    print(f"{updates} simultaneous updates verified on {len(monoid)} elements")
    return mul, insert


def first_level():
    M = ('', 'a', 'b', 'ab', 'ba', 'aba', 'bab', '0')

    def mult(x, y):
        return x + y if x + y in M else '0'

    mul, insert = monoid_check(M, mult)

    # Word occurrences after each complete round. All middle values qualify.
    Q = {(s, frozenset({s})) for s in M}
    for n in range(1, 2 ** len(M)):
        old = Q.copy()
        Q |= {(s, insert(F, frozenset({m})))
              for s, F in old if mult(s, s) == s and mul(F, F) == F
              for m in M}
        while True:
            products = {(mult(s, t), mul(F, G)) for s, F in Q for t, G in Q}
            if products <= Q:
                break
            Q |= products
        if Q == old:
            break
    else:
        raise AssertionError("example did not stabilize")
    actual = {(s, F) for s, G in Q for F in subsets(G)}

    # All nonzero targets have length <= 3, so any longer word has support
    # {0}. Zero always occurs above a finite word by appending aa.
    expected = set()
    for n in range(5):
        for letters in product("ab", repeat=n):
            w = ''.join(letters)
            G = {'0'}
            for v in M[:-1]:
                if letters in combinations(v, n):
                    G.add(v)
            expected.update((w if w in M else '0', F) for F in subsets(G))
    assert actual == expected
    zero = {F for s, F in actual if s == '0'}
    assert {F for F in zero if not any(F < G for G in zero)} == {
        frozenset({'0', 'aba'}), frozenset({'0', 'bab'})}
    print(f"{len(Q)} generated pairs, {len(actual)} pairs after taking subsets")


def composition(x, y):
    return ''.join(y[int(i)] for i in x)


def finite_approximation():
    # Section 4.2. With all regular languages as the lattice, equality
    # is the comparison. Before identification only the same image can
    # supply a middle value. Both images have an idempotent witness.
    H = (1, 0)
    mul, insert = monoid_check(H, lambda x, y: x * y)
    Q = {x: {frozenset({x})} for x in H}
    for x, y in product(H, repeat=2):
        assert {mul(F, G) for F in Q[x] for G in Q[y]} == Q[x * y]
    for x in H:
        assert all(insert(F, frozenset({x})) in Q[x] for F in Q[x])
    coarse = Q[0] | Q[1]
    updated = insert(frozenset({1}), frozenset({0}))
    assert updated == frozenset(H) and updated not in coarse
    print("Identifying all words loses stability in the unary example")


if __name__ == "__main__":
    greatest_member()
    first_level()
    finite_approximation()
    _, insert = monoid_check(range(4), lambda x, y: (x + y) % 4)
    assert insert(frozenset({0}), frozenset({2})) == {0, 2}
    assert insert(frozenset({0, 2}), frozenset({1})) == set(range(4))
    a, b = "022", "001"
    M = ("012", a, b, composition(a, b), composition(b, a), composition(b, b))
    assert M == ('012', '022', '001', '011', '002', '000')
    assert all(composition(x, y) in M for x, y in product(M, repeat=2))
    monoid_check(M, composition)
    h, z = M[3], M[5]
    assert all(composition(x, x) == x for x in (a, h, z))
    assert composition(composition(h, z), h) == '000'

"""Check the three-point obstruction. Run with python3 (standard library only)."""
from collections import Counter, deque
from itertools import product

P = (1, 2, 3)
one = P
zero = (0, 0, 0)
g = (2, 3, 1)
E = {(i, j): tuple(j if k == i else 0 for k in P) for i, j in product(P, repeat=2)}

def mul(x, y):
    """Apply x, then y. Undefined is denoted 0 and stays undefined."""
    return tuple(y[i - 1] if i else 0 for i in x)

def times(X, Y):
    return frozenset(mul(x, y) for x in X for y in Y)

def generated(identity, gens, operation):
    """Enumerate all finite products by right multiplication."""
    gens = tuple(set(gens))
    found = {identity}
    pending = deque(found)
    while pending:
        x = pending.popleft()
        for y in gens:
            z = operation(x, y)
            if z not in found:
                found.add(z)
                pending.append(z)
    return found

def insert(X, m):
    return X | times(times(X, (m,)), X)

H = {one, zero, g, mul(g, g), *E.values()}
I = frozenset({one})
F = frozenset({zero, *(E[i, i] for i in P)})
empty = frozenset()
U = insert(F, g)
assert len(H) == 13 and times(H, H) == H and times(F, F) == F
assert U == F | {E[1, 2], E[2, 3], E[3, 1]} and times(U, U) == {zero, *E.values()}

# A joint image for alpha, mu and the additive cyclic group of order three.
def joint(x, y):
    X, a, i = x
    Y, b, j = y
    return times(X, Y), mul(a, b), (i + j) % 3

e = (I, one, 0)
a = (F, E[1, 1], 1)
b = (empty, g, 1)
letters = [a, b, *((empty, c, 0) for c in E.values())]
image = generated(e, letters, joint)
assert {m for X, m, i in image} == H
assert {m for X, m, i in image if X == F} == {E[1, 1]}
assert {(m, i) for X, m, i in image if X == I} == {(one, 0)}

# Soundness follows since every m in K is attainable above epsilon
# and thus K mu(w) K lies in D(w) for every profinite w.
K = {m for _, m, i in image if i == 0}
assert K == {one, zero, *E.values()}
assert all(X <= times(times(K, {m}), K) for X, m, _ in image)

# Exactly the idempotent joint images occur at idempotent profinite words.
idems = {x for x in image if joint(x, x) == x}
actual = {X for X, _, _ in image}
actual.update(insert(X, m) for X, _, d in idems for _, m, j in image if d == j)
actual.discard(empty)  # absorbing, irrelevant for a nonempty target
expected = {I, F, I | {zero}} | {X | {c} for X in (I, F) for c in E.values()}
assert actual == expected
products = generated(I, actual, times)
assert U not in products
assert times(U, U) in products
assert (len(image), len(idems), len(K), len(actual), len(products)) == (37, 7, 11, 18, 546)

# The unrestricted comparison admits a, b. Adding the singleton delta
# coordinate forces an idempotent input tuple to have group value 0.
assert joint(a, a)[0] == a[0] and a[2] == b[2] and insert(a[0], b[1]) == U
id_tuple = {X for X, _, i in image if i == 0 and times(X, X) == X}
copied = {X for X, _, _ in image} | {insert(X, m) for X in id_tuple for m in K}
assert copied == actual | {empty}

# The final union rule powers the unselected group coordinate to zero.
# With no group restriction a,b yield (U,{0}) at a^omega. With the
# restriction, projected generators give the same list as for rule 1.
admissible = {(X, i, m) for X, _, i in image if times(X, X) == X
              for _, m, j in image if i == j}
assert (F, 1, g) in admissible
assert (insert(F, g), (3 * 1) % 3) == (U, 0)
guarded = {X for X, _, _ in image} | {insert(X, m) for X, i, m in admissible if i == 0}
assert guarded == copied

print("joint images, idempotents, group-zero middle values:", len(image), len(idems), len(K))
print("nonempty generators, nonempty products:", len(actual), len(products))
print("nonempty product cardinalities:", sorted(Counter(map(len, products)).items()))
print("U occurs:", U in products, "  U squared occurs:", times(U, U) in products)

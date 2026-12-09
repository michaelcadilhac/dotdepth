"""Vérifications finies de la note. Exécuter avec python3 verifier-blocs.py."""

from collections import deque
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Top:
    value: object


@dataclass(frozen=True)
class Block:
    left: object
    valid: bool
    right: object


# None est le nouveau zéro de la cible. Dans la couverture, un bloc
# défaillant conserve ses extrémités, y compris si elles valent None.
class Extension:
    def __init__(self, multiply, good):
        self.multiply = multiply
        self.good = good

    def join(self, x, y):
        if x is None or y is None:
            return None
        if isinstance(x, Top):
            if isinstance(y, Top):
                return Top(self.multiply(x.value, y.value))
            return Block(self.multiply(x.value, y.left), y.valid, y.right)
        if isinstance(y, Top):
            return Block(x.left, x.valid, self.multiply(x.right, y.value))
        valid = x.valid and y.valid and self.good(self.multiply(x.right, y.left))
        return Block(x.left, valid, y.right)

    @staticmethod
    def project(x):
        if isinstance(x, Block) and not x.valid:
            return None
        return x

    def target_product(self, x, y):
        return self.project(self.join(x, y))


def transformation_monoid():
    generators = [(0, 2, 2, 3), (0, 1, 0, 3), (0, 1, 1, 3), (1, 3, 3, 3)]

    def multiply(x, y):
        return tuple(y[i] for i in x)

    unit = tuple(range(4))
    seen = {unit}
    todo = deque([unit])
    while todo:
        x = todo.popleft()
        for generator in generators:
            y = multiply(x, generator)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    assert len(seen) == 15
    assert all(multiply(x, x) == multiply(multiply(x, x), x) for x in seen)
    return seen, generators, multiply, unit


def check_regime(name, states, multiply, good, sigma, A, D, top_mate):
    extension = Extension(multiply, good)
    cover = [Top(x) for x in states]
    cover += [Block(p, h, r) for p, h, r in product(states, (False, True), states)]

    def support(x):
        if isinstance(x, Top):
            return frozenset(Top(v) for v in sigma(x.value))
        result = set()
        if x.valid or D:
            result.update(Block(a, True, b) for a, b in product(sigma(x.left), sigma(x.right)))
        if not x.valid or A:
            result.add(None)
        return frozenset(result)

    F = {x: support(x) for x in cover}
    source = {x: extension.project(x) for x in cover}
    assert all(source[x] in F[x] for x in cover)
    checked_sandwiches = 0
    for x in cover:
        idempotent = extension.join(x, x) == x
        for y in cover:
            xy = extension.join(x, y)
            assert source[xy] == extension.target_product(source[x], source[y])
            assert all(extension.target_product(a, b) in F[xy] for a, b in product(F[x], F[y]))
            if not idempotent:
                continue
            # On teste tous les milieux satisfaisant les conditions nécessaires
            # de la preuve. Ceci ne cherche pas à calculer les paires profinies.
            if isinstance(x, Top):
                if not isinstance(y, Top) or not top_mate(x.value, y.value):
                    continue
            elif x.valid and not A and source[extension.join(xy, x)] is None:
                continue
            for a, b in product(F[x], repeat=2):
                am = extension.target_product(a, source[y])
                assert extension.target_product(am, b) in F[x]
            checked_sandwiches += 1
    print(f"{name}: {len(cover)**2} produits, {checked_sandwiches} sandwiches")


def check_aperiodic_obstruction():
    states, generators, mul, unit = transformation_monoid()
    zero = (3, 3, 3, 3)
    old = Extension(mul, lambda t: t == zero)
    op = old.target_product
    old_elements = {Top(t) for t in states} | {None}
    old_elements.update(Block(s, True, t) for s, t in product(states, repeat=2))
    assert len(old_elements) == 241
    assert all(op(x, x) == op(op(x, x), x) for x in old_elements)

    def word(*letters):
        value = Top(unit)
        for a in letters:
            value = op(value, a)
        return value

    def omega(x):
        return op(x, x)

    a, b, c, d = map(Top, generators)
    delimiter = Block(unit, True, unit)
    x = omega(word(a, c, b, c))
    y = word(x, a, b, x)
    u = omega(word(d, y))
    v = word(u, d, x, u)
    e = omega(word(delimiter, v))
    o = omega(word(delimiter, u))
    assert e == Block(unit, True, zero) and op(e, e) == e and o is None

    new = Extension(op, lambda t: t == o)
    top_unit = Top(unit)
    left = Block(o, True, top_unit)
    right = Block(top_unit, True, o)
    failure = new.target_product(new.target_product(left, Top(e)), right)
    live = new.target_product(new.target_product(left, Top(o)), right)
    assert failure is None and live == Block(o, True, o)

    def graded(x, grade):
        return None if x is None else (x, grade)

    def graded_product(x, y):
        if x is None or y is None:
            return None
        return graded(new.target_product(x[0], y[0]), max(x[1], y[1]))

    b_unit, b_other = graded(live, 0), graded(live, 1)
    assert graded_product(b_unit, b_unit) == b_unit
    assert graded_product(graded_product(b_unit, b_other), b_unit) == b_other
    assert b_other not in {None, b_unit}
    print("Obstruction apériodique: témoin e, zéro interne et sandwich de grades vérifiés.")


def check_counter_supports():
    for bound in range(1, 5):
        counts = range(bound + 1)

        def add(k, l, failure=0):
            return min(bound, k + l + failure)

        for A, D in [(False, False), (True, False), (True, True)]:
            ranges = [set(range(0 if D else k, bound + 1 if A else k + 1)) for k in counts]
            for k, l, failure in product(counts, counts, (0, 1)):
                for alt in (0, 1):
                    if (alt < failure and not D) or (alt > failure and not A):
                        continue
                    assert all(add(x, y, alt) in ranges[add(k, l, failure)]
                               for x, y in product(ranges[k], ranges[l]))
            if A:
                up = {0}
                for _ in counts[1:]:
                    up = {add(x, y) for x, y in product(up, (0, 1))}
                for k in counts:
                    old = set(range(k + 1)) if D else {k}
                    assert {add(x, y) for x, y in product(old, up)} == ranges[k]
            else:
                assert all(k in (0, bound) for k, f in product(counts, (0, 1)) if add(k, k, f) == k)
    print("Compteurs aux seuils 1 à 4: intervalles engendrés et inclusion multiplicative vérifiés.")


def check_counter_quotient():
    # Actions à droite de l'automate des préfixes du sous-mot dispersé tat.
    unit, a, t = tuple(range(4)), (0, 2, 2, 3), (1, 1, 3, 3)

    def multiply(x, y):
        return tuple(y[i] for i in x)

    w1 = multiply(multiply(a, t), a)
    w2 = multiply(multiply(w1, t), a)
    assert len({a, w1, w2}) == 3 and multiply(multiply(w2, t), a) == w2
    representatives = (a, w1, w2)
    top = (unit, t)
    cover = [Top(x) for x in top] + list(product(top, range(3), top))

    def join(x, y):
        if isinstance(x, Top):
            if isinstance(y, Top):
                return Top(multiply(x.value, y.value))
            return (multiply(x.value, y[0]), y[1], y[2])
        if isinstance(y, Top):
            return (x[0], x[1], multiply(x[2], y.value))
        bad = multiply(x[2], y[0]) == t
        return (x[0], min(2, x[1] + y[1] + bad), y[2])

    def project(x):
        if isinstance(x, Top):
            return x.value
        return multiply(multiply(x[0], representatives[x[1]]), x[2])

    for x, y in product(cover, repeat=2):
        assert project(join(x, y)) == multiply(project(x), project(y))
    for s in map(project, cover):
        assert multiply(s, s) == multiply(multiply(s, s), s)
    print(f"Exemple tat: seuil 2 nécessaire, projection vérifiée sur {len(cover)**2} produits.")


if __name__ == "__main__":
    states, _, mul, _ = transformation_monoid()
    singleton = lambda x: (x,)
    check_regime("A=0,D=0 (semi-treillis)", (0, 1), min, bool,
                 singleton, False, False, lambda x, y: x == y)
    check_regime("A=1,D=0 (monoïde à 15 éléments)", states, mul,
                 lambda x: x == (3, 3, 3, 3), singleton, True, False,
                 lambda x, y: mul(mul(x, y), x) == x)
    check_regime("A=1,D=1 (groupe à deux éléments)", (0, 1), int.__xor__,
                 bool, lambda x: (0, 1), True, True, lambda x, y: True)
    check_aperiodic_obstruction()
    check_counter_supports()
    check_counter_quotient()

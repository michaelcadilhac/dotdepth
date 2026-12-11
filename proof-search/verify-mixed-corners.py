"""Verify the explicit partial transformation monoid for the Sigma_3 example."""

from itertools import combinations


def product(left, right):
    return tuple(right[q] if q >= 0 else -1 for q in left)


def omega(value):
    # Every use here is in a monoid with x^3 = x^4.
    cube = product(product(value, value), value)
    assert product(cube, value) == cube
    return cube


def gap_automaton(level):
    letters, initial, finals = {"a": (1, 1)}, 0, {0}
    for i in range(1, level):
        size = len(letters["a"])
        waiting, reject = size, size + 1
        letters = {a: action + (waiting, reject) for a, action in letters.items()}
        letters[f"c{i}"] = tuple(
            reject if q in finals else initial for q in range(size)
        ) + (initial, reject)
        initial, finals = waiting, set(range(reject))
    return letters, initial, finals


def term_pair(letters, level):
    u, v = tuple(range(len(letters["a"]))), letters["a"]
    for i in range(1, level):
        p = product(v, letters[f"c{i}"])
        q = product(u, letters[f"c{i}"])
        power = omega(p)
        u, v = product(power, p), product(product(power, q), power)
    return u, v


def bracket_actions(letters, initial, finals):
    size = len(letters["a"])
    degree = 2 + 2 * size

    def inside(i, q):
        return 2 + i * size + q

    actions = {
        a: (-1, -1) + tuple(inside(i, action[q]) for i in range(2) for q in range(size))
        for a, action in letters.items()
    }
    actions["#"] = (inside(0, initial), inside(1, initial)) + (-1,) * (degree - 2)
    finish = [-1] * degree
    for q in range(size):
        i = 0 if q in finals else 1
        finish[inside(i, q)] = 1 - i
    actions["$"] = tuple(finish)
    return actions


def submonoid(generators):
    identity = tuple(range(len(generators["a"])))
    queue, seen = [identity], {identity}
    for element in queue:
        for letter in generators.values():
            value = product(element, letter)
            if value not in seen:
                seen.add(value)
                queue.append(value)
    return seen


def subsets(elements):
    return {frozenset(s) for k in range(len(elements) + 1) for s in combinations(elements, k)}


def main():
    letters, initial, finals = gap_automaton(4)
    u, v = term_pair(letters, 4)
    assert len(letters["a"]) == 8 and u[initial] in finals and v[initial] not in finals
    for s in submonoid(letters):
        assert product(s, s) == product(product(s, s), s)

    actions = bracket_actions(letters, initial, finals)
    monoid = submonoid(actions)
    degree = len(actions["a"])
    assert degree == 18
    for s in monoid:
        omega(s)
    assert any(product(s, s) != omega(s) for s in monoid)
    u, v = term_pair(actions, 4)

    def block(value):
        return product(product(actions["#"], value), actions["$"])

    p, q = block(u), block(v)
    zero, f, g = omega(p), omega(product(p, q)), omega(product(q, p))
    middle = product(f, p)
    blank = (-1,) * (degree - 2)
    assert (zero, f, g, middle) == ((-1,) * degree, (0, -1) + blank,
                                    (-1, 1) + blank, (1, -1) + blank)
    family = subsets([zero, f]) | subsets([zero, g])
    assert all(frozenset(product(x, y) for x in s for y in t) in family
               for s in family for t in family)
    for s in family:
        # Taking all possible middles suffices since the family is downward closed.
        enlarged = s | {product(product(x, m), y) for x in s for m in monoid for y in s}
        assert enlarged in family
    assert product(product(f, middle), g) == middle and middle not in set().union(*family)
    block_support = {p, q}
    power_support = {product(x, y) for x in block_support for y in block_support}
    assert power_support == {zero, f, g}
    assert {product(x, y) for x in power_support for y in power_support} == power_support
    arms = {product(product(x, middle), y) for x in power_support for y in power_support}
    assert middle in arms
    all_sandwiches = {product(product(x, m), y) for x in power_support
                      for m in monoid for y in power_support}
    assert all_sandwiches == {zero, f, g, p, q}
    print(f"{degree} states, {len(monoid)} transformations, {len(family)} local supports")


if __name__ == "__main__":
    main()

"""Ternary index-two gate with hidden first and last repeat colors."""

from check_sigma4_index_two import bfs, multiply

LETTERS = "#ab"
START = "start"
DEAD = "dead"


def emit(state):
    pending, _, first, last = state
    label = "abcd"[2 * int(first == "b") + int(last == "b")]
    if label == "d" and pending:
        return DEAD
    return (pending if label == "a" else label == "c", "", "", "")


def step(state, letter):
    if state == START:
        return (False, "", "", "") if letter == "#" else DEAD
    if state == DEAD:
        return DEAD
    if letter == "#":
        return emit(state)
    pending, previous, first, last = state
    if previous == letter:
        first = first or letter
        last = letter
    return pending, letter, first, last


def accepts(state):
    return state == START or (state != DEAD and emit(state) != DEAD)


def minimize():
    states = [START]
    ids = {START: 0}
    transitions = []
    for state in states:
        row = []
        for letter in LETTERS:
            y = step(state, letter)
            if y not in ids:
                ids[y] = len(states)
                states.append(y)
            row.append(ids[y])
        transitions.append(row)
    colors = [int(accepts(state)) for state in states]
    while True:
        classes = {}
        refined = []
        for color, row in zip(colors, transitions):
            key = (color, *(colors[y] for y in row))
            refined.append(classes.setdefault(key, len(classes)))
        if refined == colors:
            break
        colors = refined
    representatives = [colors.index(i) for i in range(len(classes))]
    generators = {a: tuple(colors[transitions[i][k]] for i in representatives)
                  for k, a in enumerate(LETTERS)}
    return generators, [accepts(states[i]) for i in representatives], len(states)


def main():
    generators, finals, count = minimize()
    one = tuple(range(len(finals)))
    monoid, ids, _ = bfs(one, generators, multiply)
    bad = []
    for value in monoid:
        square = multiply(value, value)
        if square != multiply(square, value):
            bad.append(ids[value])
    assert not bad, bad[:5]

    def product(*parts):
        value = one
        for part in parts:
            value = multiply(value, part)
        return value

    def omega(x):
        return multiply(x, x)

    mark, a, b = (generators[x] for x in LETTERS)
    t = omega(product(a, b))
    i, j = product(t, a, a, t), product(t, b, b, t)
    center = omega(product(i, j))
    A, B, C, D = [product(mark, x, center, y)
                  for x in (i, j) for y in (i, j)]
    g = product(C, omega(A), D)
    body = product(C, omega(A), B, omega(A), D)
    u = omega(body)
    v = product(u, g, u)
    assert finals[u[0]] and not finals[v[0]]
    assert (count, len(finals), len(monoid)) == (24, 17, 324)
    assert (ids[u], ids[v]) == (130, 169)
    print("DFA states", count, "minimal", len(finals), "monoid", len(monoid))
    print("BFS indices", ids[u], ids[v], "nonidempotents",
          sum(x != omega(x) for x in monoid))
    print("source", u, "target", v)
    print("generators", generators)


if __name__ == "__main__":
    main()

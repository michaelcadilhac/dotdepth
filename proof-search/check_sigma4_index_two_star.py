"""Reconstruct the visible-gate index-two pair for opaque lower stars."""

from check_sigma4_index_two import bfs, multiply

DATA = "abcCDuvw"
GATES = "phqo"
RAW = (*GATES, "#", "0", *DATA)
INITIAL = ((True, "A", "idle"), False)
DEAD = None


def cycle_step(previous, letter, cycle):
    if previous is None or letter not in cycle:
        return None
    if not previous:
        return letter if letter == cycle[0] else None
    if previous == letter or cycle[(cycle.index(previous) + 1) % len(cycle)] == letter:
        return letter
    return None


def success(previous, cycle):
    return previous in ("", cycle[-1])


def old_step(state, letter):
    left, right, phase, *info = state
    if phase == "idle":
        return (left, right, "p", "") if letter == "p" else DEAD
    if phase in ("p", "q"):
        current = info[0]
        if letter in "uvw":
            return left, right, phase, cycle_step(current, letter, "uvw"), *info[1:]
        passing = success(current, "uvw")
        if phase == "p" and letter == "h":
            return left, right, "h", passing, "", False, None
        if phase != "q" or letter != "o":
            return DEAD
        category = info[1]
        if passing != (category == "G"):
            return DEAD
        left = left and category != "G"
        if category == "A" and right == "A":
            right = "A"
        elif category == "G" and right in ("A", "G"):
            right = "G"
        elif category == "B" and right in ("G", "B"):
            right = "B"
        else:
            right = None
        return (left, right, "idle") if left or right else DEAD
    passing, periodic, found, gap = info
    if letter == "q":
        if passing and not success(periodic, "CbDac"):
            return DEAD
        kind = "G" if passing else ("B" if found else "A")
        return left, right, "q", "", kind
    if letter not in "abcCD":
        return DEAD
    periodic = cycle_step(periodic, letter, "CbDac")
    if letter == "C":
        gap = ""
    elif letter == "D":
        found |= success(gap, "abc")
        gap = None
    else:
        gap = cycle_step(gap, letter, "abc")
    return left, right, phase, passing, periodic, found, gap


def step(state, letter):
    if state is DEAD:
        return DEAD
    old, bit = state
    if letter in GATES or (bit and letter in DATA):
        old = old_step(old, letter)
        if old is DEAD:
            return DEAD
    return old, letter == "#"


def output(state):
    if state is DEAD or state[0][2] != "idle":
        return False, False
    left, right, _ = state[0]
    return left, right in ("G", "B")


def minimize():
    states = [INITIAL]
    ids = {INITIAL: 0}
    rows = []
    for state in states:
        row = []
        for letter in RAW:
            child = step(state, letter)
            if child not in ids:
                ids[child] = len(states)
                states.append(child)
            row.append(ids[child])
        rows.append(row)
    classes = list(map(output, states))
    while True:
        mapping, refined = {}, []
        for current, row in zip(classes, rows):
            key = current, tuple(classes[y] for y in row)
            refined.append(mapping.setdefault(key, len(mapping)))
        if classes == refined:
            break
        classes = refined
    reps = [classes.index(i) for i in range(len(mapping))]
    gens = {a: tuple(classes[rows[i][k]] for i in reps) for k, a in enumerate(RAW)}
    return gens, [output(states[i]) for i in reps], len(states)


def main():
    gens, finals, raw_count = minimize()
    one = tuple(range(len(finals)))
    print("raw DFA", raw_count, "minimal", len(one), flush=True)
    elements, ids, words = bfs(one, gens, multiply)
    print("reachable", len(elements), flush=True)
    for action in elements:
        square = multiply(action, action)
        assert multiply(square, action) == square, words[ids[action]]

    def product(*parts):
        value = one
        for part in parts:
            value = multiply(value, part)
        return value

    def power(v):
        return multiply(v, v)

    tail = power(product(*(gens[i] for i in "0" + DATA)))
    tokens = {i: product(gens["#"], gens[i], tail) for i in "0" + DATA}
    neutral = power(tokens["0"])
    code = {i: product(neutral, tokens[i], neutral) for i in DATA}
    code.update({i: gens[i] for i in GATES})

    def word(s):
        return product(*(code[i] for i in s))

    z = power(word("CbDac"))
    l = power(word("abc"))
    r = product(l, code["b"], l)
    d = product(code["C"], r, code["D"])
    g = product(code["C"], l, code["D"])
    x = product(z, power(d), z)
    y = product(z, power(d), g, power(d), z)
    t = power(word("uvw"))
    u = product(t, code["v"], t)

    def frame(side, work):
        return product(code["p"], side, code["h"], work, code["q"], side, code["o"])

    source = power(frame(u, x))
    bridge = frame(t, z)
    target = product(source, bridge, power(frame(u, y)))
    assert finals[source[0]] == (True, False)
    assert finals[target[0]] == (False, True)
    assert power(frame(u, power(x))) == source
    alt = product(power(x), y, power(x))
    assert product(source, bridge, power(frame(u, alt))) == target
    assert (raw_count, len(finals), len(elements)) == (425, 121, 14694)
    assert (ids[source], ids[target]) == (1069, 11400)
    print("idempotents", sum(power(t) == t for t in elements))
    print("BFS pair", ids[source], ids[target], "from initial", source[0], target[0])


if __name__ == "__main__":
    main()

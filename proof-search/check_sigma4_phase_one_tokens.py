"""Verify the bounded-phase nested-token counterexample using a sound overestimate."""

from collections import deque


def build_monoid(alphabet, states, step):
    states = tuple(states)
    index = {state: i for i, state in enumerate(states)}
    identity = (tuple(range(len(states))), 0)
    generators = {
        letter: (tuple(index[step(state, letter)] for state in states), 1 << i)
        for i, letter in enumerate(alphabet)
    }

    def product(left, right):
        x, mask = left
        y, other = right
        return tuple(y[state] for state in x), mask | other

    values = [identity]
    ids = {identity: 0}
    for left in values:
        for right in generators.values():
            result = product(left, right)
            if result not in ids:
                ids[result] = len(values)
                values.append(result)
    table = [[ids[product(left, right)] for right in values] for left in values]
    return table, {a: ids[g] for a, g in generators.items()}, [v[1] for v in values]


def inner_automaton():
    # A head is the old homogeneous data parity, token-count parity, and
    # position. Position -2 is a boundary and -1 waits for the first a.
    heads = [(kind, count) for kind in (0, 1) for count in (0, 1)] + [(None, 0)]
    states = [None] + [(k, c, pos) for k, c in heads for pos in (-2, -1, 0, 1)]

    def step(state, letter):
        if state is None:
            return None
        kind, count, pos = state
        if pos == -2:
            return (kind, count, -1) if letter == "#" else None
        if letter == "a":
            return kind, count, 1 if pos == -1 else 1 - pos
        if letter == "$" and pos >= 0 and kind in (None, pos):
            return pos, 1 - count, -2
        return None

    return states, step


def outer_automaton(data_table, data_letters):
    header = tuple(data_letters) + ("D",)
    states = (
        [None]
        + [("boundary", s) for s in range(len(data_table))]
        + [("header", i) for i in range(len(header))]
        + [("data", s) for s in range(len(data_table))]
    )

    def step(state, letter):
        if state is None:
            return None
        phase, value = state
        if phase == "boundary":
            return ("header", 0) if letter == "O" else None
        if phase == "header":
            if letter != header[value]:
                return None
            return ("data", 0) if value + 1 == len(header) else ("header", value + 1)
        if letter == "Z":
            return "boundary", value
        if letter in data_letters:
            return "data", data_table[value][data_letters[letter]]
        return None

    return states, step


def omega(value, table):
    power = value
    while table[power][power] != power:
        power = table[power][value]
    return power


def concatenate(values, table):
    product = 0
    for value in values:
        product = table[product][value]
    return product


def check(name, data, wrap):
    table, letters, content = data
    a = letters["a"]
    even = omega(a, table)
    odd = table[even][a]
    x = concatenate((letters["#"], even, letters["$"]), table)
    y = concatenate((letters["#"], odd, letters["$"]), table)
    source = omega(x, table)
    target = table[omega(y, table)][y]
    if wrap:
        header = [letters[c] for c in ("O", "#", "a", "$", "D")]
        source = concatenate([*header, source, letters["Z"]], table)
        target = concatenate([*header, target, letters["Z"]], table)
        assert table[source][target] == target and table[target][source] == source
    assert source != target

    # All actual Σ₃ middles have the same content as their repeated flank.
    # Taking every such middle overestimates the first phase. Diagonal
    # letter generators add arbitrary left and right contexts in the closure.
    generators = {(value, value) for value in letters.values()}
    for s, row in enumerate(table):
        e = omega(s, table)
        for r in range(len(table)):
            if content[s] == content[r]:
                generators.add((table[e][s], table[table[e][r]][e]))
    pairs = {(0, 0)}
    queue = deque(pairs)
    while queue:
        left, right = queue.popleft()
        left_row = table[left]
        right_row = table[right]
        for a1, a2 in generators:
            pair = left_row[a1], right_row[a2]
            if pair not in pairs:
                pairs.add(pair)
                queue.append(pair)
    assert (source, target) not in pairs
    print(
        f"{name}: {len(table)} scalars, {len(generators)} generator pairs, "
        f"{len(pairs)} overestimated first-phase pairs, missing ({source}, {target})"
    )


if __name__ == "__main__":
    alphabet = ("#", "a", "$")
    inner = build_monoid(alphabet, *inner_automaton())
    check("data", inner, wrap=False)
    outer = build_monoid(alphabet + ("O", "D", "Z"), *outer_automaton(inner[0], inner[1]))
    check("right-zero block", outer, wrap=True)

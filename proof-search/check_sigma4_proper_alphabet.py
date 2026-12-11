#!/usr/bin/env python3
"""Rebuild the syntactic monoid of the ternary proper-alphabet example."""

ALPHABET = ("#", "a", "b")
START, DEAD = "start", "dead"


def emit(decoder, bit):
    """Read one bit of the 01/001/0001 code and reject c a* c."""
    clean, zeros = decoder
    if bit == 0:
        return (clean, zeros + 1) if zeros < 3 else None
    if zeros == 0:
        return None
    if zeros == 1:  # a does not change whether the last c is still clean.
        return clean, 0
    if zeros == 2:  # b spoils any pending clean gap.
        return False, 0
    return (True, 0) if not clean else None


def transition(state, letter):
    if state == DEAD:
        return DEAD
    if state == START:
        return ((False, 0), "") if letter == "#" else DEAD
    decoder, color = state
    if letter == "#":
        decoder = emit(decoder, int(color == "one"))
        return (decoder, "") if decoder is not None else DEAD
    if color in ("one", "zero"):
        return state
    if letter == color:
        return decoder, "one" if letter == "a" else "zero"
    return decoder, letter


def accepts(state):
    if state in (START, DEAD):
        return state == START
    decoder, color = state
    ended = emit(decoder, int(color == "one"))
    return ended is not None and ended[1] == 0


def reachable(initial, successor):
    states = [initial]
    index = {initial: 0}
    for state in states:
        for letter in ALPHABET:
            target = successor(state, letter)
            if target not in index:
                index[target] = len(states)
                states.append(target)
    return states, index


def minimize(states, index):
    classes = [int(accepts(state)) for state in states]
    while True:
        signatures = {}
        refined = []
        for state, group in zip(states, classes):
            targets = tuple(
                classes[index[transition(state, letter)]] for letter in ALPHABET
            )
            signature = group, targets
            refined.append(signatures.setdefault(signature, len(signatures)))
        if len(set(refined)) == len(set(classes)):
            break
        classes = refined
    representatives = dict(reversed(list(zip(refined, states))))
    start = refined[index[START]]

    def successor(group, letter):
        return refined[index[transition(representatives[group], letter)]]

    return representatives, start, successor


def multiply(left, right):
    return tuple(right[state] for state in left)


def main():
    parser_states, index = reachable(START, transition)
    representatives, start, successor = minimize(parser_states, index)
    states, index = reachable(start, successor)
    generators = {
        letter: tuple(index[successor(state, letter)] for state in states)
        for letter in ALPHABET
    }
    identity = tuple(range(len(states)))

    def product(*factors):
        result = identity
        for factor in factors:
            result = multiply(result, factor)
        return result

    def omega(value):
        power = value
        for _ in states:
            next_power = multiply(power, value)
            if next_power == power:
                return power
            power = next_power
        raise AssertionError("Transformation has nonstabilizing powers")

    marker, a, b = [generators[letter] for letter in ALPHABET]
    t = omega(product(a, b))
    i, j = product(t, a, a, t), product(t, b, b, t)
    zero = product(marker, omega(product(j, i)))
    one = product(marker, omega(product(i, j)))
    code_a = product(zero, one)
    code_b = product(zero, zero, one)
    code_c = product(zero, zero, zero, one)
    g = product(code_c, omega(code_a))
    d = product(code_c, omega(code_a), code_b, omega(code_a))
    u = omega(d)
    v = product(u, g, u)

    assert accepts(representatives[states[u[0]]])
    assert not accepts(representatives[states[v[0]]])
    monoid, scalar_indices = reachable(
        identity, lambda value, letter: multiply(value, generators[letter])
    )
    for value in monoid:
        omega(value)

    assert (len(parser_states), len(states), len(monoid)) == (42, 30, 1157)
    assert (scalar_indices[u], scalar_indices[v]) == (326, 46)
    print("Reachable parser states, minimal states, syntactic monoid size:",
          len(parser_states), len(states), len(monoid))
    print("Missed endpoints in zero-based BFS order (#,a,b):",
          scalar_indices[u], scalar_indices[v])


if __name__ == "__main__":
    main()

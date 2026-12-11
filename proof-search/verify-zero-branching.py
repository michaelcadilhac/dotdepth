"""Verify the finite decoder used in the two-successor obstruction at Sigma_3."""

from pathlib import Path
from runpy import run_path


helpers = run_path(str(Path(__file__).with_name("verify-mixed-corners.py")))
product = helpers["product"]
omega = helpers["omega"]


def decoder(field_actions, initial, finals):
    states = []
    for channel in (1, 2):
        for phase in (0, 1):
            states.append((channel, phase, 0, -1))
            for field in (1, 2):
                for state in range(len(field_actions["a"])):
                    states.append((channel, phase, field, state))
    index = {state: pos for pos, state in enumerate(states)}
    alphabet = ["#", "|", "$", *field_actions, *(a + "'" for a in field_actions)]

    def transition(state, letter):
        channel, phase, field, q = state
        if field == 0:
            if letter == "#":
                return (channel, phase, 1, initial)
            return None
        marked = q not in finals
        expected = phase == 1 and channel == field
        if field == 1:
            if letter in field_actions:
                return (channel, phase, 1, field_actions[letter][q])
            if letter == "|" and marked == expected:
                return (channel, phase, 2, initial)
        else:
            if letter.endswith("'"):
                return (channel, phase, 2, field_actions[letter[:-1]][q])
            if letter == "$" and marked == expected:
                return (channel, 1 - phase, 0, -1)
        return None

    actions = {a: tuple(index.get(transition(s, a), -1) for s in states) for a in alphabet}
    return actions, index


def main():
    fields, initial, finals = helpers["gap_automaton"](3)
    actions, index = decoder(fields, initial, finals)
    u, v = helpers["term_pair"](actions, 3)
    up, vp = helpers["term_pair"]({a: actions[a + "'"] for a in fields}, 3)
    zero = (-1,) * len(index)

    def block(first, second):
        value = product(actions["#"], first)
        value = product(value, actions["|"])
        return product(product(value, second), actions["$"])

    def boundary(arrows):
        result = list(zero)
        for channel, start, end in arrows:
            result[index[channel, start, 0, -1]] = index[channel, end, 0, -1]
        return tuple(result)

    neutral, first, second = block(u, up), block(v, up), block(u, vp)
    assert neutral == boundary([(1, 0, 1), (2, 0, 1)])
    assert first == boundary([(1, 1, 0)]) and second == boundary([(2, 1, 0)])
    assert block(v, vp) == zero and product(neutral, neutral) == zero
    even = product(neutral, first)
    odd = product(product(neutral, second), neutral)
    assert even == boundary([(1, 0, 0)]) and odd == boundary([(2, 0, 1)])
    support = {neutral, first, second}
    square = {product(s, t) for s in support for t in support}
    cube = {product(s, t) for s in square for t in support}
    assert square == {zero} | {boundary([(j, i, i)]) for j in (1, 2) for i in (0, 1)}
    assert cube == {zero} | {boundary([(j, i, 1 - i)]) for j in (1, 2) for i in (0, 1)}
    assert {product(s, t) for s in cube for t in support} == square
    monoid = helpers["submonoid"](actions)
    for value in monoid:
        omega(value)  # checks the cube is fixed by another right multiplication
    assert any(product(s, s) != omega(s) for s in monoid)
    print(f"{len(index)} states, {len(monoid)} transformations; x^3=x^4, x^2=x^3 fails")


if __name__ == "__main__":
    main()

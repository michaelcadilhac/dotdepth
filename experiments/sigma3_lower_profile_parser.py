"""Finite aperiodic input obstructing all input × BΣ₂ stable refinements."""
import argparse
import gzip
import json
from pathlib import Path


# Alphabet a,b,#,[,|,]. States of the inner DFA are before the first #,
# clean, clean ending in a, dirty, and an accepting sink.
INNER = ((0, 0, 1), (2, 1, 4), (3, 1, 4), (3, 3, 1), (4, 4, 4))
MACROS = {
    (1, 0, 0): {0: 0}, (0, 1, 0): {0: 0},
    (1, 0, 1): {1: 2, 2: 2},
    (0, 0, 0): {2: 3, 3: 3},
    (0, 1, 1): {3: 4, 4: 4},
}
DEAD = 255


def parser_step(state, letter):
    if isinstance(state, int):
        return (state, (), 0) if letter == 3 else None
    outer, finished, inner = state
    if letter < 3:
        return outer, finished, INNER[inner][letter]
    if letter == 4 and len(finished) < 2:
        return outer, finished + (int(inner == 4),), 0
    if letter == 5 and len(finished) == 2:
        result = MACROS.get(finished + (int(inner == 4),), {})
        return result.get(outer)
    return None


def generators():
    states = list(range(5))
    index = {x: x for x in states}
    transitions = []
    for state in states:
        row = []
        for a in range(6):
            nxt = parser_step(state, a)
            if nxt is None:
                row.append(-1)
            else:
                if nxt not in index:
                    index[nxt] = len(states)
                    states.append(nxt)
                row.append(index[nxt])
        transitions.append(row)

    sink = len(states)
    transitions = [tuple(x if x >= 0 else sink for x in row) for row in transitions]
    transitions.append((sink,) * 6)
    colors = [i if i < 5 else 5 for i in range(len(transitions))]
    while True:
        classes = {}
        new = []
        for i, row in enumerate(transitions):
            signature = colors[i], tuple(colors[j] for j in row)
            new.append(classes.setdefault(signature, len(classes)))
        if new == colors:
            break
        colors = new
    packed = {c: i for i, c in enumerate(c for c in range(len(set(colors)))
                                          if c != colors[sink])}
    return tuple(bytes(packed.get(colors[transitions[colors.index(c)][a]], DEAD)
                       for c in packed) for a in range(6))


def compose(x, y):
    return bytes(y[a] if a != DEAD else DEAD for a in x)


def monoid(gs):
    identity = bytes(range(len(gs[0])))
    elements = [identity]
    index = {identity: 0}
    transitions = []
    for x in elements:
        row = []
        for g in gs:
            y = compose(x, g)
            if y not in index:
                index[y] = len(elements)
                elements.append(y)
            row.append(index[y])
        transitions.append(row)
    return elements, index, transitions


def verify(gs, elements, index, transitions):
    indices = [index[g] for g in gs]

    def word_value(word):
        x = 0
        for letter in word:
            x = transitions[x]['ab#[|]'.index(letter)]
        return x

    macros = {bits: word_value('[' + '|'.join('##' if bit else '' for bit in bits) + ']')
              for bits in MACROS}
    assert macros[1, 0, 0] == macros[0, 1, 0]
    for bits, x in macros.items():
        edges = MACROS[bits]
        assert elements[x] == bytes(edges.get(q, DEAD) for q in range(len(gs[0])))
        assert compose(elements[x], elements[x]) == elements[x]
    a, c, b = [elements[macros[bits]] for bits in ((1, 0, 1), (0, 0, 0), (0, 1, 1))]
    target = index[compose(compose(a, c), b)]
    assert elements[target] == bytes(4 if q in (1, 2) else DEAD for q in range(len(gs[0])))
    max_power = 0
    for x in elements:
        power = x
        for exponent in range(1, len(gs[0])+1):
            nxt = compose(power, x)
            if nxt == power:
                break
            power = nxt
        else:
            raise AssertionError('periodic input')
        max_power = max(max_power, exponent)
    return {'verified': True, 'states': len(gs[0]), 'monoid': len(elements),
            'generator_indices': indices, 'max_stabilization_exponent': max_power,
            'macro_indices': {''.join(map(str, k)): v for k, v in macros.items()},
            'obstructed_false_pair': [macros[1, 0, 0], target]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', type=Path)
    args = parser.parse_args()
    gs = generators()
    elements, index, transitions = monoid(gs)
    report = verify(gs, elements, index, transitions)
    if args.export:
        args.export.mkdir(parents=True, exist_ok=True)
        table_path = args.export/'base.in'
        projection_path = args.export/'base.projection.txt'
        with table_path.open('w') as t, projection_path.open('w') as p:
            print(len(elements), len(gs), file=t)
            print(*(index[g] for g in gs), file=t)
            print(len(elements), file=p)
            print(*range(len(elements)), file=p)
            for x in elements:
                row = ' '.join(str(index[compose(x, y)]) for y in elements) + '\n'
                t.write(row)
                p.write(row)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

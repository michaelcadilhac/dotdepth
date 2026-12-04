#!/usr/bin/env python3
"""Verify the seven-state minimal DFA with the counterexample monoid.

Run from the repository root:
    python3 experiments/monoid_43_automaton.py
"""

from collections import deque
import json

from trivial_pairs_incompleteness import GENERATORS, compose


def verify():
    names = ["0", "1", "q", "0'", "1'", "q'", "sink"]
    sink, initial, accepting = 6, 2, 0
    transitions = {
        letter: tuple(sink if target < 0 else target for target in action)
        + (sink,)
        for letter, action in GENERATORS.items()
    }

    def run(state, word):
        for letter in word:
            state = transitions[letter][state]
        return state

    access = ["cbda", "cbd", "", "cbdac", "cb", "c", "a"]
    suffixes = ["", "a", "cbda", "d", "da", "bda"]
    for state, word in enumerate(access):
        assert run(initial, word) == state
    for state, word in enumerate(suffixes):
        assert [s for s in range(7) if run(s, word) == accepting] == [state]
    assert all(action[sink] == sink for action in transitions.values())

    identity = tuple(range(7))
    monoid = {identity}
    queue = deque([identity])
    while queue:
        left = queue.popleft()
        for right in transitions.values():
            product = tuple(right[state] for state in left)
            if product not in monoid:
                monoid.add(product)
                queue.append(product)
    assert len(monoid) == 43

    def restrict(action):
        return tuple(-1 if state == sink else state for state in action[:6])

    assert len({restrict(action) for action in monoid}) == 43
    for left in monoid:
        for right in monoid:
            product = tuple(right[state] for state in left)
            assert restrict(product) == compose(restrict(left), restrict(right))

    return {
        "states": names,
        "initial": names[initial],
        "accepting": [names[accepting]],
        "transition_table": {
            name: {a: names[t[state]] for a, t in transitions.items()}
            for state, name in enumerate(names)
        },
        "access_words": dict(zip(names, access)),
        "private_accepting_suffixes": dict(zip(names[:6], suffixes)),
        "minimal": True,
        "transition_monoid_size": len(monoid),
        "isomorphic_to_counterexample_monoid": True,
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))

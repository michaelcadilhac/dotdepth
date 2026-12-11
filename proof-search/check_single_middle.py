#!/usr/bin/env python3
"""Check the finite parts of the weighted one-middle example."""

from collections import deque
from itertools import combinations, product
from typing import NamedTuple


def subsets(values):
    return {
        frozenset(part)
        for length in range(len(values) + 1)
        for part in combinations(values, length)
    }


def weight_product(left, right):
    if left is None or right is None or (left + right).count("r") >= 2:
        return None
    reduced = ""
    for letter in left + right:
        if reduced and reduced[-1] != "r" and letter != "r":
            if reduced[-1] != letter:
                return None
        else:
            reduced += letter
    return reduced


END = (0, 0, 0)
OBSERVER = (0, 0, 0, 3)


def reset(weight):
    return (END, (weight,) * 3)


def action_product(left, right):
    left_state, left_weight = left
    right_state, right_weight = right
    return (
        tuple(right_state[state] for state in left_state),
        tuple(weight_product(left_weight[i], right_weight[state])
              for i, state in enumerate(left_state)),
    )


def support_product(left, right):
    return frozenset(action_product(a, b) for a, b in product(left, right))


def sandwich(old, middle):
    return old | support_product(support_product(old, (middle,)), old)


class Profile(NamedTuple):
    support: frozenset
    observer: tuple
    hashes: int

    def then(self, other):
        return Profile(
            support_product(self.support, other.support),
            tuple(other.observer[state] for state in self.observer),
            min(self.hashes + other.hashes, 2),
        )


UNIT = Profile(frozenset({((0, 1, 2), ("",) * 3)}), (0, 1, 2, 3), 0)
LETTERS = {
    "a": Profile(frozenset({((1, 2, 2), ("",) * 3)}), (1, 2, 2, 3), 0),
    "b": Profile(frozenset({((0, 0, 2), ("",) * 3)}), (0, 0, 2, 3), 0),
    "#": Profile(
        frozenset((END, ("r", "r", weight)) for weight in (None, "1", "2")),
        (3, 3, 0, 3),
        1,
    ),
}


def reachable_profiles():
    queue = deque([UNIT])
    found = {UNIT: ""}
    while queue:
        profile = queue.popleft()
        for letter, step in LETTERS.items():
            after = profile.then(step)
            if after not in found:
                found[after] = found[profile] + letter
                queue.append(after)
    return found


def omega_powers(profile):
    values = [UNIT]
    index = {UNIT: 0}
    value = profile
    while value not in index:
        index[value] = len(values)
        values.append(value)
        value = value.then(profile)
    start = index[value]
    period = len(values) - start
    exponent = ((start + period) // period) * period
    before, omega = (
        values[start + (power - start) % period]
        for power in (exponent - 1, exponent)
    )
    assert before.then(profile) == omega == omega.then(omega)
    return before, omega


def main():
    # None is zero, the empty string is the unit, and 1/2 stand for f1/f2.
    weights = {
        None, "", "1", "2", "r", "1r", "2r", "r1", "r2",
        "1r1", "1r2", "2r1", "2r2",
    }
    assert all(weight_product(a, b) in weights for a, b in product(weights, repeat=2))
    assert all(weight_product(a, "") == a == weight_product("", a) for a in weights)
    assert all(weight_product(a, None) is None is weight_product(None, a) for a in weights)
    for a, b, c in product(weights, repeat=3):
        assert weight_product(weight_product(a, b), c) == weight_product(a, weight_product(b, c))

    profiles = reachable_profiles()
    actions = set().union(*(profile.support for profile in profiles))
    assert all(action_product(a, b) in actions for a, b in product(actions, repeat=2))
    full_old = frozenset(reset(weight) for weight in (None, "1", "2"))
    corners = frozenset(reset(a + "r" + b) for a, b in product("12", repeat=2))
    cell = {profile for profile in profiles if profile.observer == OBSERVER}
    old_profiles = {profile for profile in cell if profile.then(profile) == profile}
    assert cell and all(profile.support <= full_old and profile.hashes > 0 for profile in cell)
    assert old_profiles and all(profile.hashes == 2 for profile in old_profiles)
    many_hashes = {profile for profile in profiles if profile.hashes == 2}
    middle_actions = set().union(*(profile.support for profile in many_hashes))
    assert all(path_weights[0] != "r" for _, path_weights in middle_actions)

    old_supports = {
        support for profile in old_profiles for support in subsets(profile.support)
        if support_product(support, support) == support
    }
    strict_upper_bound = {
        updated for old, middle in product(old_supports, middle_actions)
        if (updated := sandwich(old, middle)) > old
    }
    assert max(len(updated & corners) for updated in strict_upper_bound) == 2
    weakened_upper_bound = set().union(*(subsets(row) for row in strict_upper_bound))

    a, b, sharp = (LETTERS[letter] for letter in "ab#")
    _, u = omega_powers(a.then(b))
    _, a_omega = omega_powers(a)
    v = u.then(a_omega).then(u)
    h, z = v.then(sharp), u.then(sharp)
    before, h_omega = omega_powers(h)
    assert h.observer == h_omega.observer == OBSERVER
    assert h.hashes == 1 and h_omega.hashes == 2
    assert h.support == h_omega.support == full_old
    assert support_product(full_old, full_old) == full_old
    assert z.support == frozenset((END, ("r", weight, weight)) for weight in (None, "1", "2"))
    independent_outputs = {sandwich(full_old, middle) for middle in z.support}
    assert len(independent_outputs) == 1
    independent, = independent_outputs
    assert independent == full_old | corners
    assert all(sandwich(old, middle) <= independent for old, middle in product(old_supports, actions))

    genuine_middles = z.then(before).support | before.then(z).support
    assert {states for states, _ in genuine_middles} == {END}
    assert {path_weights[0] for _, path_weights in genuine_middles} == {None, "r1", "r2", "1r", "2r"}
    witnessed = {
        row for middle in genuine_middles
        if (row := sandwich(full_old, middle)) > full_old
    }
    assert len(witnessed) == 4 and all(len(row & corners) == 2 for row in witnessed)
    two_flank_middles = before.then(z).then(h_omega).support
    assert {states for states, _ in two_flank_middles} == {END}
    assert {path_weights[0] for _, path_weights in two_flank_middles} == {
        None, "1r1", "1r2", "2r1", "2r2",
    }
    witnessed_strict = {
        row for old, middle in product(old_supports, genuine_middles | two_flank_middles)
        if (row := sandwich(old, middle)) > old
    }
    assert witnessed_strict == strict_upper_bound
    weakened_witnessed = set().union(*(subsets(row) for row in witnessed))
    assert weakened_witnessed == weakened_upper_bound
    assert len(weakened_witnessed) == 72
    assert len(subsets(independent)) == 128

    print(f"{len(weights)} weights and {len(weights) ** 3} associativity triples")
    print(f"{len(actions)} target actions in {len(profiles)} synchronized profiles")
    print(f"{len(cell)} observer-cell profiles, {len(old_profiles)} idempotent")
    print(f"{len(old_supports)} idempotent old supports, {len(middle_actions)} middle actions from {len(many_hashes)} capped profiles")
    print(f"{len(witnessed_strict)} genuine strict rows, {len(witnessed)} maximal")
    print(f"{len(weakened_witnessed)} genuine weakened rows, {len(subsets(independent))} independently predicted weakened rows")


if __name__ == "__main__":
    main()

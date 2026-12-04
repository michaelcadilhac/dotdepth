#!/usr/bin/env python3
"""Aperiodic counterexamples to a stronger insertion rule for V = SL.

Scope correction: this does NOT refute the computation consisting only of
diagonals, (x^omega, x^omega y x^omega) for V-pairs (x,y), and products.
That computation is sound on aperiodic monoids. The rule refuted here also
allows (e,r), (e,s) already derived and (e,t) a V-pair to yield (e,rts).

For n >= 2, use the chain 0,...,n,q. The generators a,b decrement/increment
the first n+1 states and fix q; c maps only 0 to q; d maps only q to n.
Products act from left to right. Undefined values are represented by -1.

The closure rules derive (e, cd), where e is the partial identity on {q}.
The language {a,b}* union {a,b}* d {a,b,c,d}* separates the two fibers.
All checks below are finite and use only the Python standard library.
"""

from collections import deque


def compose(left, right):
    return tuple(-1 if x == -1 else right[x] for x in left)


def verify(n):
    assert n >= 2
    q = n + 1
    identity = tuple(range(n + 2))
    generators = {
        "a": tuple([-1] + list(range(n)) + [q]),
        "b": tuple(list(range(1, n + 1)) + [-1, q]),
        "c": tuple([q] + [-1] * (n + 1)),
        "d": tuple([-1] * (n + 1) + [n]),
    }

    def image(word):
        result = identity
        for letter in word:
            result = compose(result, generators[letter])
        return result

    monoid = {identity}
    queue = deque(monoid)
    while queue:
        element = queue.popleft()
        for generator in generators.values():
            result = compose(element, generator)
            if result not in monoid:
                monoid.add(result)
                queue.append(result)

    # Increasing partial maps have no cycles of length greater than one.
    # Also check the uniform aperiodicity identity directly.
    for element in monoid:
        values = [x for x in element if x != -1]
        assert values == sorted(set(values))
        power = identity
        for _ in range(n + 2):
            power = compose(power, element)
        assert compose(power, element) == power

    e = image("a" * (n + 1))
    f = image("ab")
    r = image("b" * n)
    t = image("a" * n + "cd" + "a" * n)
    bad_target = image("cd")
    assert compose(e, e) == e
    assert compose(f, f) == f
    assert e != bad_target

    # Equal-content words certify each input SL-pair.
    assert set("ab") == set("aba")
    assert image("aba") == image("a")
    # Inserting a between the two diagonal pairs at f derives (f, a^2 b).
    assert compose(compose(f, image("a")), f) == image("aab")
    # Multiply by diagonal pairs for b^n on the left and b on the right.
    assert image("b" * n + "ab" + "b") == e
    assert image("b" * n + "aab" + "b") == r
    # Thus (e,r) is computed. A second equal-content witness gives (e,t).
    u = "d" + "a" * n + "c"
    v = "a" * n + "cd" + "a" * n
    assert set(u) == set(v)
    assert image(u) == e and image(v) == t
    # The disputed insertion rule now derives the false pair (e,cd).
    assert compose(compose(r, t), r) == bad_target

    # DFA for L = {a,b}* union {a,b}* d A*:
    # 0 = no c/d yet, 1 = first c/d was d, 2 = first c/d was c.
    # States 0 and 1 accept. Check all words by product reachability.
    reachable = {(identity, 0)}
    queue = deque(reachable)
    while queue:
        element, state = queue.popleft()
        for letter, generator in generators.items():
            next_state = state
            if state == 0 and letter in "cd":
                next_state = 1 if letter == "d" else 2
            pair = (compose(element, generator), next_state)
            if pair not in reachable:
                reachable.add(pair)
                queue.append(pair)
    source_states = {s for m, s in reachable if m == e}
    target_states = {s for m, s in reachable if m == bad_target}
    assert source_states and source_states <= {0, 1}
    assert target_states == {2}

    print(
        f"n={n}: |M|={len(monoid)}; aperiodic; false pair derived; "
        f"separator verified on all words ({len(reachable)} product states)."
    )


if __name__ == "__main__":
    for parameter in (2, 3, 4):
        verify(parameter)

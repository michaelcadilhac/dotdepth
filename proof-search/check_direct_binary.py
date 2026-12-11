#!/usr/bin/env python3
"""Check the finite binary sandwich claim in direct-blocks-binary.md."""

import argparse
from collections import deque
from itertools import combinations, groupby, product


def alternating(first, length):
    pair = "xy" if first == "x" else "yx"
    return (pair * ((length + 1) // 2))[:length]


def nonempty_subsets(words):
    for size in range(1, len(words) + 1):
        for choice in combinations(words, size):
            yield frozenset(choice)


def display(words):
    ordered = sorted(words, key=lambda word: (len(word), word))
    return "{" + ",".join(word or "1" for word in ordered) + "}"


class BinaryMonoid:
    """Use shortest alternating representatives, including for long classes."""

    def __init__(self, cutoff):
        self.cutoff = cutoff
        self.words = ("",) + tuple(
            alternating(first, length)
            for length in range(1, cutoff + 2)
            for first in "xy"
        )
        self.elements = frozenset(self.words)
        self.table = {
            (left, right): self.multiply(left, right)
            for left, right in product(self.words, repeat=2)
        }

    def multiply(self, left, right):
        if not left or not right:
            return left or right
        length = len(left) + len(right) - (left[-1] == right[0])
        if length >= self.cutoff:
            length = self.cutoff + (length - self.cutoff) % 2
        return alternating(left[0], length)

    def multiply_sets(self, left, right):
        return frozenset(self.table[u, v] for u, v in product(left, right))

    def generated_submonoid(self, generators):
        closure = frozenset({""})
        while True:
            extended = closure | self.multiply_sets(closure, generators)
            if extended == closure:
                return closure
            closure = extended

    def verify_multiplication(self):
        def reduce_word(word):
            return "".join(letter for letter, _ in groupby(word))

        def reference(word):
            reduced = reduce_word(word)
            if len(reduced) < self.cutoff:
                return reduced
            return next(
                candidate for candidate in self.words
                if len(candidate) >= self.cutoff
                and candidate[0] == reduced[0] and candidate[-1] == reduced[-1]
            )

        # Check every quotient triple against reduction of the full raw word.
        for u, v, w in product(self.words, repeat=3):
            expected = reference(u + v + w)
            assert self.table[self.table[u, v], w] == expected
            assert self.table[u, self.table[v, w]] == expected

        # Check representatives that are longer than the stored ones as well.
        samples = self.words + tuple(
            alternating(first, length)
            for length in range(self.cutoff + 2, self.cutoff + 5)
            for first in "xy"
        )
        for u, v in product(samples, repeat=2):
            assert self.table[reference(u), reference(v)] == reference(u + v)


def reachable_sets(monoid, h, allowed):
    transitions = [(e, monoid.multiply_sets(e, h)) for e in allowed]
    histories = {h: ()}
    pending = deque([h])
    while pending:
        u = pending.popleft()
        for e, eh in transitions:
            extended = monoid.multiply_sets(u, eh)
            if extended not in histories:
                histories[extended] = histories[u] + (e,)
                pending.append(extended)
    return histories


def check(cutoff):
    monoid = BinaryMonoid(cutoff)
    monoid.verify_multiplication()
    allowed = tuple(
        subset
        for family in (("", "x", "y"), ("x", "xyx"), ("y", "yxy"))
        for subset in nonempty_subsets(family)
    )
    allowed = tuple(dict.fromkeys(allowed))
    failures = 0
    for generators in (frozenset(), *nonempty_subsets(("x", "y"))):
        h = monoid.generated_submonoid(generators)
        reachable = reachable_sets(monoid, h, allowed)
        eligible = matched_sets = seam_matches = group_failures = 0
        for u, history in reachable.items():
            if "" in u or u == {"x"} or u == {"y"}:
                continue
            eligible += 1
            seams = [
                c for c in allowed
                if monoid.multiply_sets(monoid.multiply_sets(u, c), u) == u
            ]
            if not seams:
                continue
            matched_sets += 1
            seam_matches += len(seams)
            ubu = monoid.multiply_sets(monoid.multiply_sets(u, monoid.elements), u)
            if ubu <= u:
                continue
            group_failures += len(seams)
            ordered_u = sorted(u, key=lambda w: (len(w), w))
            left, middle, right = next(
                (left, middle, right)
                for left, middle, right in product(ordered_u, monoid.words, ordered_u)
                if monoid.table[monoid.table[left, middle], right] not in u
            )
            value = monoid.table[monoid.table[left, middle], right]
            print(f"Failure at L={cutoff}, generators={display(generators)}")
            print(f"  U={display(u)} from H E_1 H ... E_k H with E's "
                  f"{[display(e) for e in history]}")
            print(f"  Matching C values: {[display(c) for c in seams]}")
            print(f"  {left or '1'} · {middle or '1'} · {right or '1'} = {value or '1'}")
        failures += group_failures
        print(f"{cutoff:2} {display(generators):>6} {len(reachable):9} {eligible:8} "
              f"{matched_sets:8} {seam_matches:8} {group_failures:8}", flush=True)
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cutoffs", nargs="*", type=int, default=range(3, 8))
    args = parser.parse_args()
    if any(cutoff < 3 for cutoff in args.cutoffs):
        parser.error("each cutoff must be at least 3")
    print(" L   gens reachable eligible  matched U,C hits failures", flush=True)
    failures = sum(check(cutoff) for cutoff in args.cutoffs)
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())

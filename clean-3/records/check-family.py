"""Check the example's cover and separator criteria for every recognized input.

A nonzero image has just one representative. For finite w, a nonzero image
occurs above w iff w is a subsequence of that representative. Zero is always
available by appending aa. Any profinite word below such a representative is
finite by the length test in Example 2. A set containing only zero has a
finite witness at every source. These facts reduce all cases to the DFA below.
"""
from collections import deque

words = ("", "a", "b", "ab", "ba", "aba", "bab")
zero = "0"
monoid = words + (zero,)

def bit(x):
    return 1 << monoid.index(x)

def step(state, a):
    x, suffixes, na, nb = state
    # Greedily match the next symbol in each target, None on failure.
    def follow(v):
        return v[v.index(a)+1:] if v is not None and a in v else None
    return (x+a if x+a in words else zero, tuple(map(follow, suffixes)),
            min(2, na + (a == "a")), min(2, nb + (a == "b")))

def values(state):
    x, suffixes, na, nb = state
    upper = bit(zero) + sum(bit(t) for t,v in zip(words,suffixes) if v is not None)
    excluded = sum(bit(t) for t,v in zip(words[:5],suffixes) if v is None)
    if na == 2:
        excluded |= bit("bab")
    if nb == 2:
        excluded |= bit("aba")
    assert not (upper & excluded)
    return bit(x), upper, excluded

start = ("", words, 0, 0)
todo = deque([start])
seen = {start}
while todo:
    state = todo.popleft()
    for a in "ab":
        dest = step(state, a)
        if dest not in seen:
            seen.add(dest)
            todo.append(dest)
rows = list(map(values,seen))
mask = range(1 << len(monoid))
pairs = {(x,f) for x,u,e in rows for f in mask if f & ~u == 0}
uncovered = {(x,f) for x,u,e in rows for f in mask if f & e == 0}
assert pairs == uncovered
assert all((x,255 ^ e) in pairs for x,u,e in rows)
# For each possible second input compare the sources included by L_Y
# with the sources from which no word lies below a word of Y.
for y in mask:
    forbidden = {x for x,u,e in rows if u & y}
    missing = {x for x,u,e in rows if y & ~e}
    assert not any(x & y and y & ~e == 0 for x,u,e in rows)
    for first in mask:
        assert any(first & x for x in forbidden) == any(first & x for x in missing)
print(len(rows), "reachable states,", len(monoid)*len(mask), "cover queries,",
      len(pairs), "present pairs,", len(mask)**2, "ordered separation queries")

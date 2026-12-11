"""Finite checks for the four hidden orientation codewords."""
from itertools import product

WORDS = ("000100100011", "000110010011", "000111011011", "011100111011")
assert all(len(w) == 12 for w in WORDS)
assert len({w[:6] for w in WORDS}) == len({w[6:] for w in WORDS}) == 4
for x, y, z in product(WORDS, repeat=3):
    assert x not in (y + z)[1:-1]
cases = 0
for factors in product(WORDS, repeat=5):
    s = "".join(factors)
    for start in range(12):
        for k in range(2, 24, 2):
            if k == 12:
                continue
            assert start + 2*k <= len(s)
            assert s[start:start+k] != s[start+k:start+2*k], (factors, start, k)
            cases += 1
print(f"distinct halves and aligned occurrences verified, {cases} short square checks passed")

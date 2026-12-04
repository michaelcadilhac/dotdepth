"""Finite, zero-offset rank induction on expanding tokens with shared seed ports."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import chain

from sigma4_equation_registers import compose


@dataclass(frozen=True)
class Certificate:
    # Keys of matches are (level, left, right), with one answer position
    # per occurrence in h(left). Path entries are literal contextual rewrites
    # (index, old substring, new substring).
    matches: dict
    paths: dict


class RankSystem:
    def __init__(self, run, h, seeds, obligations=(), permanent=(), growth=""):
        self.run = run
        self.h, self.seeds = dict(h), dict(seeds)
        self.obligations = frozenset(obligations)
        self.permanent = frozenset(permanent)
        self.growth = frozenset(growth)
        if (not h or set(h) != set(seeds) or any(not isinstance(c, str) or len(c) != 1 for c in h)
                or any(not isinstance(word, str) or set(word) - h.keys() for word in h.values())):
            raise ValueError("expected one substitution and seed per token")
        run._check(*seeds.values())
        if not self.growth <= h.keys():
            raise ValueError("unknown growth token")
        if self.growth:
            supports = {seeds[i].content for i in self.growth}
            if (len(supports) != 1 or not next(iter(supports))
                    or any(len(h[i]) < 2 or set(h[i]) - self.growth for i in self.growth)):
                raise ValueError("invalid full-support growth claim")
        for level, x, y in self.obligations | self.permanent:
            if (level not in range(1, 5) or not isinstance(x, str) or not isinstance(y, str)
                    or set(x + y) - h.keys()):
                raise ValueError("unknown token or level")
        self.rules = {j: frozenset((x, y) for l, x, y in self.permanent | self.obligations if l == j)
                      for j in range(1, 5)}
        for j, x, y in self.permanent:
            if x not in h or y not in h or not run.proves(j, seeds[x], seeds[y]):
                raise ValueError("missing permanent seed comparison")
            if len(h[x]) != len(h[y]) or any(not self._match(j, u, v) for u, v in zip(h[x], h[y])):
                raise ValueError("permanent comparison is not expansion-compatible")

    def _match(self, j, i, k):
        return i == k or (j, i, k) in self.permanent

    def expand(self, word):
        return "".join(map(self.h.__getitem__, word))

    def _growth(self, j, x, y):
        return j == 1 and x and y and set(x + y) <= self.growth

    def verify(self, cert):
        checked = set()

        def path(j, x, y):
            if x == y or (j, x, y) in checked:
                return
            key = (j, x, y)
            if key not in cert.paths:
                raise ValueError("missing contextual derivation")
            for pos, a, b in cert.paths[key]:
                if (not isinstance(pos, int) or not 0 <= pos <= len(x)
                        or not x.startswith(a, pos)
                        or ((a, b) not in self.rules[j] and not self._growth(j, a, b))):
                    raise ValueError("invalid contextual rewrite")
                x = x[:pos] + b + x[pos+len(a):]
            if x != y:
                raise ValueError("contextual derivation has wrong endpoint")
            checked.add(key)

        for j, p, q in self.obligations:
            if j > 1:
                path(j-1, q, p)
            left, right = self.expand(p), self.expand(q)
            answers = cert.matches.get((j, p, q))
            if answers is None or len(answers) != len(left):
                raise ValueError("missing occurrence")
            for i, t in enumerate(answers):
                if not isinstance(t, int) or not 0 <= t < len(right) or not self._match(j, left[i], right[t]):
                    raise ValueError("invalid matched token")
                path(j, left[:i], right[:t])
                path(j, left[i+1:], right[t+1:])

    def actions(self):
        """Simultaneous eventual residue zero. No one-step stability assumed."""
        keys = tuple(self.h)
        vector = tuple(self.seeds[i].value for i in keys)
        history, seen = [], {}
        while vector not in seen:
            seen[vector] = len(history)
            history.append(vector)
            table = dict(zip(keys, vector))
            def evaluate(word):
                value = self.run.identity
                for i in word:
                    value = compose(value, table[i])
                return value
            vector = tuple(evaluate(self.h[i]) for i in keys)
        start = seen[vector]
        period = len(history) - start
        return dict(zip(keys, history[start + (-start) % period]))

    def bind(self, cert):
        self.verify(cert)
        ports = {i: self.run._node("variable", value) for i, value in self.actions().items()}
        def term(word):
            return self.run.mul(*(ports[i] for i in word))
        for j, p, q in sorted(self.obligations | self.permanent):
            self.run.seeds.append((j, term(p), term(q)))
        return ports

    def synthesize(self):
        """Incomplete search for explicit finite paths. Never adds facts."""
        paths, matches = {}, {}
        contractions = {}
        for j, rules in self.rules.items():
            contractions[j] = sorted(((a, b) for a, b in rules if (b, a) in rules and len(a) > len(b)),
                                     key=lambda t: (-len(t[0]), t))

        @lru_cache(None)
        def normal(j, x):
            steps = []
            while True:
                for a, b in contractions[j]:
                    pos = x.find(a)
                    if pos >= 0:
                        steps.append((pos, a, b))
                        x = x[:pos] + b + x[pos+len(a):]
                        break
                else:
                    return x, tuple(steps)

        def invert(path):
            return tuple((i, b, a) for i, a, b in reversed(path))

        @lru_cache(None)
        def derive(j, x, y):
            if x == y:
                return ()
            if self._growth(j, x, y):
                return ((0, x, y),)
            sx, prefix = normal(j, x)
            sy, suffix = normal(j, y)
            if sx == sy:
                return prefix + invert(suffix)
            # Try one non-symmetric step at either endpoint, followed by
            # contractions. Each returned path is checked independently.
            for reverse, a, b in chain(((False, a, b) for a, b in sorted(self.rules[j])),
                                       ((True, b, a) for a, b in sorted(self.rules[j]))):
                if (b, a) in self.rules[j] and (a, b) in self.rules[j]:
                    continue
                u, v = (sy, sx) if reverse else (sx, sy)
                for i in range(len(u) + 1):
                    if not u.startswith(a, i):
                        continue
                    end, steps = normal(j, u[:i] + b + u[i+len(a):])
                    if end == v:
                        middle = ((i, a, b),) + steps
                        return prefix + (invert(middle) if reverse else middle) + invert(suffix)
            return None

        def found(j, x, y):
            path = derive(j, x, y)
            if path is None:
                return False
            if path:
                paths[j, x, y] = path
            return True

        for j, p, q in sorted(self.obligations):
            if j > 1 and not found(j-1, q, p):
                raise LookupError(("reverse", j, p, q))
            left, right = self.expand(p), self.expand(q)
            result = []
            for i, c in enumerate(left):
                for t, d in enumerate(right):
                    if (self._match(j, c, d) and found(j, left[:i], right[:t])
                            and found(j, left[i+1:], right[t+1:])):
                        result.append(t)
                        break
                else:
                    raise LookupError(("occurrence", j, p, q, i))
            matches[j, p, q] = tuple(result)
        cert = Certificate(matches, paths)
        self.verify(cert)
        return cert

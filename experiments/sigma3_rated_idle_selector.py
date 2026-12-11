"""A periodic-work selector for the uncoded full-partner-rating update."""
from functools import lru_cache
import json
from pathlib import Path
import pickle

ALPHABET = "abcuvpqho"
OUT = Path("proof-search/_archive/research-cache/rated-idle-selector")


def build():
    actions = [{} for _ in ALPHABET]
    next_state = 5
    phase_sets = {}
    for kind in "pqh":
        for src in range(5):
            if kind in "pq":
                if src > 2 and (kind != "q" or src != 4):
                    continue
                rows = [[0, 0, 0, 1, 2], [1, 1, 1, 2, 0], [2]*5]
                accepted = {0}
            else:
                if src == 4:
                    continue
                if src == 0:
                    rows, accepted = [[0]*5], {0}
                elif src in (1, 2):
                    # Before c, even, odd, bad, found c(ab)*c, invalid auxiliary.
                    rows = [[0, 0, 1, 5, 5], [2, 3, 4, 5, 5], [3, 1, 1, 5, 5],
                            [3, 3, 1, 5, 5], [4, 4, 4, 5, 5], [5]*5]
                    accepted = {0, 1, 2, 3} if src == 1 else {4}
                else:
                    # Position in (caab)*, with 4 the rejecting sink.
                    rows = [[4 if ch != "caab"[i] else (i+1) % 4 for ch in ALPHABET[:5]]
                            for i in range(4)] + [[4]*5]
                    accepted = {0}
            actions[ALPHABET.index(kind)][src] = next_state
            phase_sets[kind+str(src)] = list(range(next_state, next_state+len(rows)))
            for i, row in enumerate(rows):
                for j, t in enumerate(row):
                    actions[j][next_state+i] = next_state+t
                if kind in "pq":
                    dest = (-1 if src != {"p": 1, "q": 4}[kind] else {"p": 3, "q": 2}[kind]) if i in accepted else (src if src < 3 else -1)
                else:
                    dest = ({0: 0, 1: 1, 2: 2, 3: 4}[src]) if i in accepted else -1
                if dest >= 0:
                    actions[ALPHABET.index("o")][next_state+i] = dest
            next_state += len(rows)
    # A two-state quotient records explicitly whether any p,q,h,o occurs.
    guard = next_state
    for j in range(len(actions)):
        actions[j][guard] = guard + int(ALPHABET[j] in "pqho")
        actions[j][guard+1] = guard+1
    degree = next_state+2
    return [tuple(g.get(i, -1) for i in range(degree)) for g in actions], phase_sets


class Table:
    def __init__(self, generators):
        self.gen = generators
        self.states = [tuple(range(len(generators[0])))]
        self.index = {self.states[0]: 0}
        self.right = []
        self.words = [()]
        for i, s in enumerate(self.states):
            row = []
            for a, g in enumerate(generators):
                t = self.compose(s, g)
                if t not in self.index:
                    self.index[t] = len(self.states)
                    self.states.append(t)
                    self.words.append(self.words[i]+(a,))
                row.append(self.index[t])
            self.right.append(row)
        self.ids = self.right[0]

    @staticmethod
    def compose(s, t):
        return tuple(t[p] if p >= 0 else -1 for p in s)

    @lru_cache(maxsize=50000)
    def product(self, x, y):
        return self.index[self.compose(self.states[x], self.states[y])]

    def prod(self, *args):
        s = 0
        for t in args:
            s = self.product(s, t)
        return s

    def omega(self, x):
        seen = set()
        y = x
        while y not in seen:
            seen.add(y)
            nxt = self.product(y, x)
            if nxt == y:
                return y
            y = nxt
        raise ValueError(f"Periodic scalar {x}")


def main():
    gs, phases = build()
    m = Table(gs)
    a, b, c, u, v, p, q, h, o = m.ids
    power = [m.omega(s) for s in range(len(m.states))]
    omega = lambda x: power[x]
    z = omega(m.prod(c, a, a, b))
    l = omega(m.prod(a, b))
    r = m.prod(l, a, l)
    d = m.prod(c, r)
    good = m.prod(c, l)
    wA = m.prod(z, omega(d), z)
    wB = m.prod(z, omega(d), good, omega(d), z)
    L = omega(m.prod(u, v))
    R = m.prod(L, u, L)
    macro = lambda ctl, work: m.prod(p, ctl, o, h, work, o, q, ctl, o)
    va, vb, uz = macro(R, wA), macro(R, wB), macro(L, z)
    x, y = omega(va), m.prod(omega(va), uz, omega(vb))
    assert m.states[x][0] == 0 and m.states[y][1] == 2
    assert m.states[m.prod(h, wA, o)][1] == 1 and m.states[m.prod(h, wA, o)][2] == -1
    assert m.states[m.prod(h, wB, o)][1] == -1 and m.states[m.prod(h, wB, o)][2] == 2
    assert m.states[m.prod(h, z, o)][3] == 4
    assert m.prod(d, d) == d and m.prod(d, good, d) == wB
    old_work = {0}
    pending = [0]
    for s in pending:
        for letter in (a, b, c):
            image = m.product(s, letter)
            if image not in old_work:
                old_work.add(image)
                pending.append(image)
    outer_rate = {macro(R, m.prod(z, k, z)) for k in old_work}
    assert outer_rate == {72, 153}
    powered_rate = {m.prod(f, g) for f in outer_rate for g in outer_rate}
    assert powered_rate == {72, 76, 153}
    assert {m.prod(f, g) for f in powered_rate for g in powered_rate} == powered_rate
    assert m.prod(72, 385, 153) == 385
    assert all(m.product(m.ids[ALPHABET.index(letter)], m.ids[ALPHABET.index(letter)]) != m.ids[ALPHABET.index(letter)]
               for letter in "pqho")
    OUT.mkdir(exist_ok=True, parents=True)
    terms = dict(z=z, wA=wA, wB=wB, high_block_source=va, high_block_upper=vb, idle_connector=uz, X=x, Y=y)
    result = dict(size=len(m.states), degree=len(gs[0]), generators=m.ids, phases=phases,
                  terms=terms, aperiodic_elements=len(power),
                  coded_repair=dict(stage_one_core=[d, good, m.prod(d, good, d)],
                                    upper_rate=sorted(outer_rate), upper_power_rate=sorted(powered_rate),
                                    lower_sandwich=[72, 385, 153], pair_present_by_update=2))
    data = dict(generators=gs, elements=m.states, generator_indices=m.ids, right=m.right, representatives=m.words,
                original_alphabet=ALPHABET, phases=phases, terms=terms)
    (OUT / "input.pkl").write_bytes(pickle.dumps(data))
    (OUT / "design.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k != "phases"}))


if __name__ == "__main__":
    main()

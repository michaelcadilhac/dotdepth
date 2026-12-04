"""Four-port reachability on literal-delimited binary zones."""

from collections import deque
from dataclasses import dataclass
from enum import Enum
from functools import cached_property
from itertools import product
from typing import Callable, NamedTuple


class Answer(Enum):
    YES = "yes"
    NO = "no"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class DFA:
    alphabet: tuple
    rows: tuple[tuple[int, ...], ...]
    start: int
    final: frozenset[int]

    def __post_init__(self):
        object.__setattr__(self, "alphabet", tuple(self.alphabet))
        object.__setattr__(self, "rows", tuple(tuple(row) for row in self.rows))
        object.__setattr__(self, "final", frozenset(self.final))
        states = range(len(self.rows))
        if len(set(self.alphabet)) != len(self.alphabet):
            raise ValueError("duplicate alphabet symbol")
        if self.start not in states or not self.final.issubset(states):
            raise ValueError("invalid start or final states")
        if any(len(row) != len(self.alphabet) or any(q not in states for q in row)
               for row in self.rows):
            raise ValueError("expected a total transition table")

    @cached_property
    def columns(self):
        return {letter: i for i, letter in enumerate(self.alphabet)}

    def step(self, state, letter):
        return self.rows[state][self.columns[letter]]

    def accepts(self, word):
        state = self.start
        for letter in word:
            state = self.step(state, letter)
        return state in self.final

    def restrict(self, alphabet, start, end):
        columns = [self.alphabet.index(a) for a in alphabet]
        rows = tuple(tuple(row[i] for i in columns) for row in self.rows)
        return DFA(alphabet, rows, start, frozenset([end]))

    def reachable(self, start=None, alphabet=None):
        start = self.start if start is None else start
        letters = self.alphabet if alphabet is None else alphabet
        seen, pending = {start}, [start]
        for q in pending:
            for a in letters:
                r = self.step(q, a)
                if r not in seen:
                    seen.add(r)
                    pending.append(r)
        return seen

    def live(self):
        parents = [[] for _ in self.rows]
        for q, row in enumerate(self.rows):
            for r in row:
                parents[r].append(q)
        live, pending = set(self.final), list(self.final)
        for r in pending:
            for q in parents[r]:
                if q not in live:
                    live.add(q)
                    pending.append(q)
        return live

    def finite(self):
        live = self.live() & self.reachable()
        indegree = dict.fromkeys(live, 0)
        for q in live:
            for r in self.rows[q]:
                if r in live:
                    indegree[r] += 1
        ready = [q for q in live if not indegree[q]]
        for q in ready:
            for r in self.rows[q]:
                if r in live:
                    indegree[r] -= 1
                    if indegree[r] == 0:
                        ready.append(r)
        return len(ready) == len(live)


def automaton(alphabet, start, transition, accepting):
    """Materialize only reachable states of a finite-state construction."""
    queue, ids, rows, final = [start], {start: 0}, [], set()
    for state in queue:
        if accepting(state):
            final.add(ids[state])
        row = []
        for letter in alphabet:
            target = transition(state, letter)
            if target not in ids:
                ids[target] = len(queue)
                queue.append(target)
            row.append(ids[target])
        rows.append(tuple(row))
    return DFA(tuple(alphabet), tuple(rows), 0, frozenset(final))


class Domains(NamedTuple):
    w: DFA
    u: DFA
    v1: DFA
    v2: DFA


class Boundary(NamedTuple):
    w: int
    u: int
    v1: int
    v2: int


@dataclass(frozen=True)
class Step:
    entry: Boundary
    exit: Boundary
    alphabet: tuple
    marker_after: str | None
    verdict: Answer


@dataclass(frozen=True)
class Result:
    answer: Answer
    path: tuple[Step, ...] = ()


Binder = Callable[[Domains], Answer]


def _check(domains, zones, markers, recurring):
    data = set().union(*zones)
    if len(domains) != 4 or not zones or any(len(z) > 2 or len(set(z)) != len(z) for z in zones):
        raise ValueError("expected four registers and zones of at most two letters")
    if (data.intersection(markers) or len(set(markers)) != len(markers)
            or any(not isinstance(a, str) or not a for a in markers)):
        raise ValueError("markers must be fresh and distinct")
    if len(markers) != (1 if recurring else len(zones) - 1):
        raise ValueError("wrong number of markers")
    for domain in domains:
        if not data.union(markers).issubset(domain.alphabet):
            raise ValueError("carrier uses symbols missing from DFA")
        pending = [(domain.start, 0)]
        seen = set(pending)
        for q, phase in pending:
            valid_end = phase >= 0 if recurring else phase == len(zones) - 1
            if q in domain.final and not valid_end:
                raise ValueError("domain outside the declared carrier")
            for letter in domain.alphabet:
                new = -1
                if phase >= 0:
                    if recurring:
                        if letter == markers[0] or (phase == 1 and letter in data):
                            new = 1
                    elif letter in zones[phase]:
                        new = phase
                    elif phase < len(markers) and letter == markers[phase]:
                        new = phase + 1
                state = domain.step(q, letter), new
                if state not in seen:
                    seen.add(state)
                    pending.append(state)


def _step(domains, state, letter):
    return Boundary(*(d.step(q, letter) for d, q in zip(domains, state)))


def _edges(domains, start, alphabet, marker, live, binder):
    exits = []
    for d, q, active in zip(domains, start, live):
        targets = d.reachable(q, alphabet)
        exits.append(sorted(r for r in targets if (d.step(r, marker) if marker is not None else r) in active))
    for values in product(*exits):
        end = Boundary(*values)
        piece = Domains(*(d.restrict(alphabet, q, r) for d, q, r in zip(domains, start, end)))
        verdict = binder(piece)
        if not isinstance(verdict, Answer):
            raise TypeError("a binder must decide one joint tuple or return UNKNOWN")
        if verdict is not Answer.NO:
            target = _step(domains, end, marker) if marker is not None else end
            yield target, Step(start, end, alphabet, marker, verdict)


def _solve(domains, zones, markers, binder, recurring=False):
    _check(domains, zones, markers, recurring)
    # The path's Boolean records whether every binder on it answered YES.
    start = (0, Boundary(*(d.start for d in domains)), True)
    pending = deque([start])
    paths = {start: ()}
    live = tuple(d.live() for d in domains)
    if recurring:
        live = tuple({q for q in active if q in d.final or d.step(q, markers[0]) in active}
                     for d, active in zip(domains, live))
    result = Result(Answer.NO)
    while pending:
        phase, state, certain = key = pending.popleft()
        if recurring or phase == len(zones):
            if all(q in d.final for q, d in zip(state, domains)):
                if certain:
                    return Result(Answer.YES, paths[key])
                result = Result(Answer.UNKNOWN, paths[key])
            if not recurring:
                continue
        if recurring:
            state = _step(domains, state, markers[0])
        marker = markers[phase] if not recurring and phase < len(markers) else None
        end_candidates = live if recurring or marker is not None else tuple(d.final for d in domains)
        for target, step in _edges(domains, state, zones[phase], marker, end_candidates, binder):
            new = (0 if recurring else phase + 1, target, certain and step.verdict is Answer.YES)
            if new not in paths:
                paths[new] = paths[key] + (step,)
                pending.append(new)
    return result


def marked(domains: Domains, zones, markers, binder: Binder) -> Result:
    """Decide H on the marked carrier, subject to the supplied binary binder."""
    return _solve(domains, tuple(map(tuple, zones)), tuple(markers), binder)


def verify_marked_path(domains: Domains, zones, markers, path, binder: Binder) -> Answer:
    """Recompute the joint decisions for a proposed positive path."""
    zones, markers = tuple(map(tuple, zones)), tuple(markers)
    _check(domains, zones, markers, False)
    if len(path) != len(zones):
        return Answer.NO
    state = Boundary(*(d.start for d in domains))
    answer = Answer.YES
    for i, step in enumerate(path):
        marker = markers[i] if i < len(markers) else None
        if (step.entry != state or step.alphabet != zones[i] or step.marker_after != marker
                or step.verdict is not Answer.YES or not isinstance(step.exit, Boundary)):
            return Answer.NO
        if any(q not in range(len(d.rows)) for q, d in zip(step.exit, domains)):
            return Answer.NO
        roles = Domains(*(d.restrict(zones[i], q, r) for d, q, r in zip(domains, state, step.exit)))
        verdict = binder(roles)
        if verdict is Answer.NO:
            return Answer.NO
        if verdict is not Answer.YES:
            answer = Answer.UNKNOWN
        state = step.exit if marker is None else _step(domains, step.exit, marker)
    return answer if all(q in d.final for d, q in zip(domains, state)) else Answer.NO


def synchronized_tokens(domains: Domains, alphabet, marker, binder: Binder) -> Result:
    """Membership in the synchronized token calculus, not unrestricted H."""
    return _solve(domains, (tuple(alphabet),), (marker,), binder, recurring=True)

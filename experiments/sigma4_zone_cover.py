"""Compile a binary mixed tuple to a single enriched Sigma_3 noncovering query."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import product

from sigma3_saturation import sigma3
from sigma4_joint_zones import Answer, DFA, Domains, automaton


def _intersection(domains):
    initial = tuple(d.start for d in domains)
    queue, seen = [initial], {initial}
    for states in queue:
        if all(q in d.final for d, q in zip(domains, states)):
            return True
        for letter in domains[0].alphabet:
            target = tuple(d.step(q, letter) for d, q in zip(domains, states))
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return False


def _simple(domains):
    if any(d.start not in d.live() for d in domains):
        return Answer.NO
    if _intersection(domains):
        return Answer.YES
    # Finite points are isolated in every comparison used here. A finite
    # domain at any port forces one common finite word at all four ports.
    if any(d.finite() for d in domains):
        return Answer.NO
    if len(domains[0].alphabet) <= 1:
        return Answer.YES  # All four unary languages are infinite.
    return Answer.UNKNOWN


def _run_cap(domains):
    """Smallest positive bound after which every single-letter run is cyclic."""
    cap = 1
    for domain in domains:
        for image in zip(*domain.rows):
            indegree, depth = [0] * len(image), [0] * len(image)
            for target in image:
                indegree[target] += 1
            queue = [q for q, count in enumerate(indegree) if count == 0]
            for q in queue:
                target = image[q]
                depth[target] = max(depth[target], 1 + depth[q])
                cap = max(cap, depth[target])
                indegree[target] -= 1
                if not indegree[target]:
                    queue.append(target)
    return cap


def _capped(dfa, cap, p, q):
    a, b = dfa.alphabet

    @lru_cache(None)
    def run(states, letter, count):
        for _ in range(count):
            states = frozenset(dfa.step(s, letter) for s in states)
        if count == cap:
            # All lengths >= cap are allowed, including every cycle residue.
            closure = set(states)
            pending = list(states)
            for s in pending:
                r = dfa.step(s, letter)
                if r not in closure:
                    closure.add(r)
                    pending.append(r)
            states = frozenset(closure)
        return states

    def advance(states, block):
        i, j = block
        return run(run(states, a, i), b, j)

    alphabet = tuple(product(range(1, cap + 1), repeat=2))
    initial = run(frozenset([dfa.start]), b, p)
    return automaton(alphabet, initial, advance, lambda states: bool(run(states, a, q) & dfa.final))


def _joint_automata(alphabet, initial, step, acceptance):
    """Use one reachable, minimized Moore machine for all acceptance bits."""
    queue, ids, rows, masks = [initial], {initial: 0}, [], []
    for state in queue:
        masks.append(acceptance(state))
        row = []
        for letter in alphabet:
            target = step(state, letter)
            if target not in ids:
                ids[target] = len(queue)
                queue.append(target)
            row.append(ids[target])
        rows.append(tuple(row))

    partitions = masks
    while True:
        classes = {}
        refined = [
            classes.setdefault((partitions[q], tuple(partitions[r] for r in row)), len(classes))
            for q, row in enumerate(rows)
        ]
        if len(classes) == len(set(partitions)):
            break
        partitions = refined

    representatives = {}
    for q, part in enumerate(refined):
        representatives.setdefault(part, q)
    quotient = tuple(tuple(refined[r] for r in rows[q]) for q in representatives.values())
    return tuple(
        DFA(alphabet, quotient, refined[0],
            {part for part, q in representatives.items() if masks[q] & (1 << role)})
        for role in range(4)
    )


def _token_cover(domains):
    """Four recognizers in order T(U)+, T(V1)+, T(V2)+, T(U)* T(W) T(U)*."""
    opening, closing = "<", ">"
    letters = domains.u.alphabet + (opening, closing)
    starts = tuple(d.start for d in domains)

    def step(state, letter):
        if state is None:
            return None
        kind, mask, current = state
        if kind != "payload":
            return ("payload", mask, starts) if letter == opening else None
        if letter == opening:
            return None
        if letter != closing:
            next_states = tuple(d.step(q, letter) for d, q in zip(domains, current))
            return "payload", mask, next_states
        w, u, v1, v2 = (q in d.final for d, q in zip(domains, current))
        old_u, old_v1, old_v2, old_special = mask
        special = (old_u and w) or (old_special and u)
        return "boundary", (old_u and u, old_v1 and v1, old_v2 and v2, special), ()

    def acceptance(state):
        if state is None or state[0] != "boundary":
            return 0
        return sum(1 << i for i, accepted in enumerate(state[1]) if accepted)

    initial = ("empty", (True, True, True, False), ())
    return _joint_automata(letters, initial, step, acceptance)


@dataclass(frozen=True)
class CoverLimits:
    monoid: int = 64
    letters: int = 12
    contents: int = 512
    table: int = 4096
    rounds: int = 64
    subsets: int = 12


class _Limit(Exception):
    pass


def _guard(value, maximum):
    if maximum is not None and value > maximum:
        raise _Limit


def _semigroup(domains, limits):
    # A common transition action on the disjoint union of the four DFAs.
    offsets, size = [], 0
    for d in domains:
        offsets.append(size)
        size += len(d.rows)
    letters = [tuple(offset + d.step(q, a) for offset, d in zip(offsets, domains)
                     for q in range(len(d.rows))) for a in domains[0].alphabet]
    identity = tuple(range(size))
    elements, ids, positive = [identity], {identity: 0}, set()
    for value in elements:
        for letter in letters:
            target = tuple(letter[i] for i in value)
            if target not in ids:
                ids[target] = len(elements)
                elements.append(target)
                _guard(len(elements), limits.monoid if limits else None)
            positive.add(ids[target])
    table = [[ids[tuple(right[i] for i in left)] for right in elements] for left in elements]
    acceptance = [tuple(value[base + d.start] - base in d.final for base, d in zip(offsets, domains))
                  for value in elements]
    return table, positive, acceptance, tuple(ids[g] for g in letters)


def _well_formed(table, positive, acceptance, limits):
    """Successor transfer. Collapse letters only when both ends and eval agree."""
    values = range(len(table))
    boundary = -1
    ends = [boundary] + sorted(e for e in positive if table[e][e] == e)
    letters = []
    for l, r in product(ends, repeat=2):
        left, right = (0 if l == boundary else l), (0 if r == boundary else r)
        for t in sorted({table[table[left][s]][right] for s in values}):
            # A shared Sigma_3 star must have identical letter content. Drop
            # letters absent from every accepted word of at least one domain.
            before = [0] if l == boundary else values
            after = [0] if r == boundary else values
            possible = [False] * 4
            for x, y in product(before, after):
                mask = acceptance[table[table[x][t]][y]]
                possible = [a or b for a, b in zip(possible, mask)]
                if all(possible):
                    letters.append((l, t, r))
                    _guard(len(letters), limits.letters if limits else None)
                    break
    # A partial path is determined by its two border labels and product.
    # Include the empty path 0 and the invalid product 1.
    nodes = [None, None] + letters
    ids = {p: i for i, p in enumerate(nodes) if i >= 2}
    def multiply(i, j):
        if i == 0 or j == 0:
            return j if i == 0 else i
        if i == 1 or j == 1:
            return 1
        l, p, f = nodes[i]
        e, q, r = nodes[j]
        if f != e or f == boundary:
            return 1
        path = (l, table[p][q], r)
        if path not in ids:
            ids[path] = len(nodes)
            nodes.append(path)
        return ids[path]

    states, seen = [(0, 0)], {(0, 0)}
    for value, content in states:
        for bit in range(len(letters)):
            reached = (multiply(value, bit + 2), content | (1 << bit))
            if reached not in seen:
                seen.add(reached)
                states.append(reached)
                _guard(len(states), limits.contents if limits else None)
    # The complete reachable image is closed under products by construction.
    n = len(nodes)
    multiplication = [[multiply(i, j) for j in range(n)] for i in range(n)]
    if n != len(nodes):
        raise RuntimeError("incomplete well-formed-word transition monoid")
    good = [set() for _ in range(4)]
    for i, (l, t, r) in enumerate(nodes[2:], 2):
        if l == r == boundary:
            for j, accepted in enumerate(acceptance[t]):
                if accepted:
                    good[j].add(i)
    return multiplication, states, good


def noncovering(domains, limits=CoverLimits()):
    """Enriched Sigma_3 noncoverability. None removes the finite resource guards."""
    if len(domains) != 4 or any(d.alphabet != domains[0].alphabet for d in domains):
        raise ValueError("expected a source and three targets over one alphabet")
    try:
        table, positive, acceptance, _ = _semigroup(domains, limits)
        table, states, good = _well_formed(table, positive, acceptance, limits)
    except _Limit:
        return Answer.UNKNOWN
    return _joint_ratings(table, states, good, limits)


def lower_star(domains, limits=CoverLimits()):
    """Pure-order Sigma_3 star with one source and any positive number of targets."""
    if len(domains) < 2 or any(d.alphabet != domains[0].alphabet for d in domains):
        raise ValueError("expected a source and one or more targets on the same alphabet")
    immediate = _simple(domains)
    if immediate is not Answer.UNKNOWN:
        return immediate
    try:
        table, _, acceptance, generators = _semigroup(domains, limits)
        states, seen = [(0, 0)], {(0, 0)}
        for state, contents in states:
            for bit, generator in enumerate(generators):
                target = table[state][generator], contents | (1 << bit)
                if target not in seen:
                    seen.add(target)
                    states.append(target)
                    _guard(len(states), limits.contents if limits else None)
    except _Limit:
        return Answer.UNKNOWN
    good = [{s for s, mask in enumerate(acceptance) if mask[i]} for i in range(len(domains))]
    return _joint_ratings(table, states, good, limits)


def _joint_ratings(table, states, good, limits):
    if not all(good):
        return Answer.NO
    allowed = set(product(range(len(table)), repeat=2))
    bound = limits or CoverLimits()
    while True:
        try:
            result = sigma3(table, states, allowed, cap=bound.table, roundcap=bound.rounds,
                            subset_cap=bound.subsets, cache_size=4096)
        except OverflowError:
            result = None
        if result is not None:
            target_masks = [sum(1 << t for t in accepted) for accepted in good[1:]]
            for (source, _), ratings in result["S"].items():
                if source in good[0] and any(all(mask & f for mask in target_masks) for f in ratings):
                    return Answer.YES
            if result["stable"] and result["subset_exhaustive"]:
                return Answer.NO
        if limits is not None:
            return Answer.UNKNOWN
        bound = CoverLimits(table=2 * bound.table, rounds=2 * bound.rounds,
                            subsets=min(len(table), 2 * bound.subsets))


def binary_mixed(domains: Domains, cover=noncovering) -> Answer:
    """One shared tuple w<=3 u, u<=4 v1,v2. All four DFAs use identical symbol order."""
    if len(domains.w.alphabet) > 2 or any(d.alphabet != domains.w.alphabet for d in domains):
        raise ValueError("zone domains must have the same binary (or smaller) alphabet")
    immediate = _simple(domains)
    if immediate is not Answer.UNKNOWN:
        return immediate
    cap = _run_cap(domains)
    answer = Answer.NO
    for p, q in product(range(cap + 1), repeat=2):
        skeletons = Domains(*(_capped(d, cap, p, q) for d in domains))
        outcome = _simple(skeletons)
        if outcome is Answer.UNKNOWN:
            outcome = cover(_token_cover(skeletons))
        if outcome is Answer.YES:
            return Answer.YES
        if outcome is Answer.UNKNOWN:
            answer = Answer.UNKNOWN
    return answer


def binary_binder(limits=CoverLimits()):
    """Cache regular domain decisions during one finite boundary-state search."""
    @lru_cache(maxsize=4096)
    def decide(domains):
        return binary_mixed(domains, lambda instance: noncovering(instance, limits))
    return decide

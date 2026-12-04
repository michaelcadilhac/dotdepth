"""Finite comparison closure on an explicit DAG of shared witness ports."""

from dataclasses import dataclass
from itertools import product

from sigma4_joint_zones import Answer, DFA, Domains, automaton
from sigma4_zone_cover import CoverLimits, binary_binder, lower_star


def compose(left, right):
    return tuple(right[q] for q in left)


def omega(value):
    # The factorial sequence reaches the unique idempotent power. Use
    # successive powers instead so the calculation also handles groups.
    result = value
    while compose(result, result) != result:
        result = compose(result, value)
    return result


@dataclass(frozen=True, eq=False)
class Port:
    index: int
    op: str
    value: tuple[int, ...]
    args: tuple = ()
    # A bound variable may have unknown content.
    content: frozenset | None = None


@dataclass(frozen=True)
class Domain:
    language: DFA
    image: tuple[int, ...]


def _concatenate(factors):
    def close(states):
        reached = set(states)
        for i, d in enumerate(factors[:-1]):
            if any((i, q) in reached for q in d.final):
                reached.add((i + 1, factors[i + 1].start))
        return frozenset(reached)

    def step(states, letter):
        return close((i, factors[i].step(q, letter)) for i, q in states)

    def accepting(states):
        return any((len(factors) - 1, q) in states for q in factors[-1].final)

    return automaton(factors[0].alphabet, close([(0, factors[0].start)]), step, accepting)


class Registers:
    """One run binds fresh variables, builds exact equations, then closes facts."""

    def __init__(self, observer, limits=CoverLimits()):
        self.observer = observer
        self.identity = tuple(range(len(observer.rows)))
        self.limits = limits
        self.nodes = []
        self.equations = {}
        self.seeds = []
        self.guards = []
        self.relation = None

    def _check(self, *ports):
        for p in ports:
            if not isinstance(p, Port) or not 0 <= p.index < len(self.nodes) or self.nodes[p.index] is not p:
                raise ValueError("port was not created in this run")

    def _node(self, op, value, args=(), content=None):
        p = Port(len(self.nodes), op, value, args, content)
        self.nodes.append(p)
        if op != "variable":
            self.equations[op, args] = p
        self.relation = None
        return p

    def literal(self, a):
        existing = self.equations.get(("literal", (a,)))
        if existing is not None:
            return existing
        action = tuple(self.observer.step(q, a) for q in self.identity)
        return self._node("literal", action, (a,), frozenset([a]))

    def mul(self, *factors):
        self._check(*factors)
        if not factors:
            return self.equations.get(("empty", ())) or self._node("empty", self.identity, content=frozenset())
        value = factors[0]
        for p in factors[1:]:
            args = value, p
            if ("mul", args) not in self.equations:
                known = value.content is not None and p.content is not None
                content = value.content | p.content if known else None
                self._node("mul", compose(value.value, p.value), args, content)
            value = self.equations["mul", args]
        return value

    def power(self, term):
        self._check(term)
        if ("power", (term,)) not in self.equations:
            self._node("power", omega(term.value), (term,), term.content)
        return self.equations["power", (term,)]

    def _restrict(self, spec):
        language = spec.language
        if not set(language.alphabet).issubset(self.observer.alphabet):
            raise ValueError("domain alphabet is outside the observer")
        if len(spec.image) != len(self.identity) or any(q not in self.identity for q in spec.image):
            raise ValueError("invalid action in a binding domain")
        actions = {a: tuple(self.observer.step(q, a) for q in self.identity) for a in language.alphabet}
        return automaton(language.alphabet, (language.start, self.identity),
                         lambda state, a: (language.step(state[0], a), compose(state[1], actions[a])),
                         lambda state: state[0] in language.final and state[1] == spec.image)

    def bind_star(self, source, *targets):
        """Each argument is a nonempty tuple of fresh factor domains."""
        groups = (source, *targets)
        if not targets or any(not group for group in groups):
            raise ValueError("a star needs a nonempty source and target factorization")
        alphabet = source[0].language.alphabet
        if any(s.language.alphabet != alphabet for group in groups for s in group):
            raise ValueError("use the same alphabet on all factors")
        inputs = [_concatenate(tuple(self._restrict(s) for s in group)) for group in groups]
        answer = lower_star(inputs, self.limits)
        if answer is not Answer.YES:
            return answer, ()
        groups = tuple(tuple(self._node("variable", tuple(s.image)) for s in group) for group in groups)
        roots = [self.mul(*group) for group in groups]
        self.seeds.extend((3, roots[0], target) for target in roots[1:])
        return answer, groups

    def bind_binary(self, w, u, first, second):
        specs = (w, u, first, second)
        answer = binary_binder(self.limits)(Domains(*(self._restrict(s) for s in specs)))
        if answer is not Answer.YES:
            return answer, ()
        ports = tuple(self._node("variable", tuple(s.image)) for s in specs)
        z, x, y, t = ports
        self.seeds.extend(((3, z, x), (4, x, y), (4, x, t)))
        return answer, ports

    def _rule(self, prerequisites, conclusion):
        self.guards.append((tuple(prerequisites), conclusion))
        self.relation = None

    def rotation(self, neutral, first, second):
        """Neutral-padding lemma at level two for two rotated blocks."""
        self._check(neutral, first, second)
        if neutral.op != "power":
            raise ValueError("neutral port must be a displayed power")
        for block in (first, second):
            if (block.op != "mul" or block.args[1] is not neutral or block.args[0].op != "mul"
                    or block.args[0].args[0] is not neutral):
                raise ValueError("missing the exact neutral flanks")
        premises = [(1, x, y) for block in (first, second)
                    for x, y in ((block, neutral), (neutral, block))]
        x = self.power(self.mul(first, second))
        y = self.power(self.mul(second, first))
        self._rule(premises, (2, x, y))
        self._rule(premises, (2, y, x))
        return x, y

    def uniform_insert(self, period, middle):
        """The common BΣ₂ type of all displayed factors is a required premise."""
        if not period:
            raise ValueError("empty period")
        base = period[0]
        all_factors = (*period, *middle)
        self._check(*all_factors)
        premises = [(2, x, y) for t in all_factors for x, y in ((t, base), (base, t))]
        anchor = self.power(self.mul(*period))
        target = self.mul(anchor, self.mul(*middle), anchor)
        self._rule(premises, (3, anchor, target))
        return anchor, target

    def periodic_insert(self, period, blocks, middle):
        """Compute required comparisons of exact ports from the phase residues."""
        if not period:
            raise ValueError("empty period")
        self._check(*period, *blocks, middle)
        k = len(period)
        profiles = {}
        for p in self.nodes:
            if p in blocks:
                profiles[p] = (1 % k, {(0, p)})
            elif p.op == "empty":
                profiles[p] = (0, set())
            elif p.op == "mul" and all(t in profiles for t in p.args):
                (a, left), (b, right) = map(profiles.get, p.args)
                profiles[p] = ((a + b) % k, left | {((a + i) % k, t) for i, t in right})
            elif p.op == "power" and p.args[0] in profiles:
                a, hits = profiles[p.args[0]]
                profiles[p] = (0, {((i + shift*a) % k, t) for i, t in hits for shift in range(k)})
        if middle not in profiles or profiles[middle][0]:
            raise ValueError("middle has no whole-period decomposition over the listed blocks")
        premises = [(2, t, period[i]) for i, t in profiles[middle][1]]
        anchor = self.power(self.mul(*period))
        target = self.mul(anchor, middle, anchor)
        self._rule(premises, (3, anchor, target))
        return anchor, target

    def saturate(self):
        """Least closure on the current ports. No term is allocated here."""
        n = len(self.nodes)
        rows = [[1 << i for i in range(n)] for _ in range(5)]
        for level, x, y in self.seeds:
            rows[level][x.index] |= 1 << y.index
        # PosPow[p] contains all displayed bases b for which the product
        # tree certifies p = b^r with some positive integer r.
        pospow = {}
        def mul(x, y):
            return self.equations.get(("mul", (x, y)))

        def power(x):
            return self.equations.get(("power", (x,)))

        def equal(x, y):
            if x is not None and y is not None:
                rows[4][x.index] |= 1 << y.index
                rows[4][y.index] |= 1 << x.index

        for p in self.nodes:
            pospow[p] = {p}
            if p.op == "empty":
                rows[1][p.index] = (1 << n) - 1
                equal(p, power(p))
            elif p.op == "mul":
                x, y = p.args
                pospow[p].update(pospow[x] & pospow[y])
                for child in (x, y):
                    rows[1][child.index] |= 1 << p.index
                if x.op == "empty":
                    equal(p, y)
                if y.op == "empty":
                    equal(p, x)
                if x.op == "mul":
                    a, b = x.args
                    equal(p, mul(a, mul(b, y)))
                if x.op == "power" and x.args[0].op == "mul":
                    a, b = x.args[0].args
                    if y is a:
                        equal(p, mul(a, power(mul(b, a))))
            elif p.op == "power":
                x, = p.args
                if p.content is not None:
                    for q in self.nodes:
                        if q.content is not None and q.content <= p.content:
                            rows[1][q.index] |= 1 << p.index
                if x.op == "power":
                    equal(p, x)
                for base in pospow[x]:
                    equal(p, power(base))
                for q in (mul(p, x), mul(x, p), mul(p, p)):
                    equal(p, q)
        rules = list(self.guards)
        for op in ("mul", "power"):
            terms = [p for p in self.nodes if p.op == op]
            for x, y in product(terms, repeat=2):
                for j in range(1, 5):
                    rules.append(([(j, a, b) for a, b in zip(x.args, y.args)], (j, x, y)))
        for e in (p for p in self.nodes if p.op == "power"):
            x = e.args[0]
            for y in self.nodes:
                prefix = self.equations.get(("mul", (e, y)))
                target = self.equations.get(("mul", (prefix, e)))
                if target is not None:
                    for j in range(1, 4):
                        rules.append(([(j, y, x)], (j + 1, e, target)))
        while True:
            old = [row[:] for row in rows]
            for j in range(4, 0, -1):
                for k, successors in enumerate(rows[j]):
                    for i in range(n):
                        if rows[j][i] & (1 << k):
                            rows[j][i] |= successors
                if j > 1:
                    for i, upper in enumerate(rows[j]):
                        rows[j-1][i] |= upper
                        for k in range(n):
                            if upper & (1 << k):
                                rows[j-1][k] |= 1 << i
            for premises, (level, x, y) in rules:
                if all(rows[j][a.index] & (1 << b.index) for j, a, b in premises):
                    rows[level][x.index] |= 1 << y.index
            if rows == old:
                self.relation = rows
                return

    def proves(self, level, x, y):
        self._check(x, y)
        if not 1 <= level <= 4:
            raise ValueError("unknown comparison level")
        if self.relation is None:
            self.saturate()
        return bool(self.relation[level][x.index] & (1 << y.index))

    def release(self, w, u, v1, v2):
        """Check an unabsorbed join only against equations already present."""
        self._check(w, u, v1, v2)
        if not (self.proves(3, w, u) and self.proves(4, u, v1) and self.proves(4, u, v2)):
            raise ValueError("missing a joint premise on the same ports")
        try:
            e, a, b = (self.equations["power", (p,)] for p in (u, v1, v2))
            def sandwich(left, right):
                return self.equations["mul", (self.equations["mul", (left, w)], right)]
            middle, target = sandwich(e, e), sandwich(a, b)
        except KeyError as err:
            raise ValueError("missing an exact power or product equation") from err
        if not self.proves(4, e, middle) or not self.proves(4, middle, target):
            raise ValueError("unverified intermediate comparison")
        return e, target


@dataclass(frozen=True)
class SearchResult:
    diagrams: int
    witnessed: dict
    unknown: frozenset

    @property
    def exhaustive(self):
        """Exhaustive only for the fixed menu, budget and diagram rules."""
        return not self.unknown


def _branch(run):
    child = Registers(run.observer, run.limits)
    # All existing ports and their arguments are immutable. Each branch gets
    # its own index and its own tuple of chosen fresh variables.
    child.nodes = run.nodes.copy()
    child.equations = run.equations.copy()
    child.seeds = run.seeds.copy()
    child.guards = run.guards.copy()
    return child


def generate(observer, budget, level=4, stars=(), binary=(), limits=CoverLimits()):
    """All core diagrams with at most budget historical ports, no forgetting.

    Each item of stars is an argument tuple for bind_star. Likewise binary
    for bind_binary. No optional insertion/rotation macros are enumerated.
    A witness maps a pair of observer actions to (diagram, source, target).
    """
    if not 1 <= level <= 4 or budget < 0:
        raise ValueError("invalid level or historical port budget")
    menu = []
    for args in stars:
        if len(args) < 2 or any(not group for group in args):
            raise ValueError("invalid star menu")
        menu.append(("bind_star", args, sum(2 * len(group) - 1 for group in args)))
    for args in binary:
        if len(args) != 4:
            raise ValueError("invalid binary menu")
        menu.append(("bind_binary", args, 4))
    witnessed, unknown = {}, set()
    count = 0

    def visit(run):
        nonlocal count
        count += 1
        run.saturate()
        for p in run.nodes:
            bits = run.relation[level][p.index]
            while bits:
                bit = bits & -bits
                bits -= bit
                q = run.nodes[bit.bit_length() - 1]
                witnessed.setdefault((p.value, q.value), (run, p, q))

    # Normal form: independent bindings in menu order, then a subset of
    # constants in alphabet order, then equations ordered by the index of
    # their latest operand. Every finite acyclic diagram can be so ordered.
    todo = [(Registers(observer, limits), 0)]
    while todo:
        base, start = todo.pop()
        for i in range(start, len(menu)):
            method, args, cost = menu[i]
            if len(base.nodes) + cost > budget or i in unknown:
                continue
            child = _branch(base)
            answer, _ = getattr(child, method)(*args)
            if answer is Answer.YES:
                todo.append((child, i))
            elif answer is Answer.UNKNOWN:
                unknown.add(i)
        constants = [(base, 0)]
        while constants:
            run, begin = constants.pop()
            if len(run.nodes) < budget:
                for i in range(begin, len(observer.alphabet) + 1):
                    child = _branch(run)
                    child.literal(observer.alphabet[i - 1]) if i else child.mul()
                    constants.append((child, i + 1))
            pending = [(run, ())]
            while pending:
                state, last = pending.pop()
                visit(state)
                if len(state.nodes) == budget:
                    continue
                for x in state.nodes:
                    key = (x.index, 0, x.index)
                    if key > last and ("power", (x,)) not in state.equations:
                        child = _branch(state)
                        child.power(x)
                        pending.append((child, key))
                    for y in state.nodes:
                        key = (max(x.index, y.index), 1, x.index, y.index)
                        if key > last and ("mul", (x, y)) not in state.equations:
                            child = _branch(state)
                            child.mul(x, y)
                            pending.append((child, key))
    return SearchResult(count, witnessed, frozenset(unknown))

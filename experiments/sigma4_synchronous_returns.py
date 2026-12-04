"""Construct common ground replacements by synchronous return wrapping.

The grouped words and their modified powers are shared expression DAGs.
No enumeration of the positions of the full expansion is needed.
"""

from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True, eq=False, slots=True)
class Expr:
    op: str
    args: tuple
    length: int | None
    support: frozenset


def prod(items):
    items = tuple(t for t in items if t.length != 0)
    if len(items) == 1:
        return items[0]
    length = None if any(t.length is None for t in items) else sum(t.length for t in items)
    return Expr("mul", items, length, frozenset().union(*(t.support for t in items)))


def power(x):
    return Expr("power", (x,), None, x.support)


def universal_exponent(initial, step):
    state, seen = initial, {}
    while state not in seen:
        seen[state] = len(seen)
        state = step(state)
    start = seen[state]
    period = len(seen) - start
    return max(1, (start + period - 1) // period) * period


def topological(roots):
    seen, order = set(), []
    todo = [(node, False) for node in roots]
    while todo:
        node, ready = todo.pop()
        if node in seen:
            continue
        if not ready and node.op != "token":
            todo.append((node, True))
            todo.extend((c, False) for c in node.args)
        else:
            order.append(node)
            seen.add(node)
    return order


def substitute(table, values, mul, omega):
    mapped = {}
    for node in topological(table.values()):
        if node.op == "token":
            mapped[node] = values[node.args[0]]
        elif node.op == "mul":
            mapped[node] = mul(tuple(mapped[c] for c in node.args))
        else:
            mapped[node] = omega(mapped[node.args[0]])
    return {i: mapped[root] for i, root in table.items()}


def section(node, lo, hi):
    """Half-open interval of a finite word, retaining all wholly internal nodes."""
    if not 0 <= lo <= hi <= node.length:
        raise ValueError("invalid cut")
    if lo == hi:
        return prod(())
    if lo == 0 and hi == node.length:
        return node
    pieces = []
    for child in node.args:
        if hi <= 0:
            break
        if lo < child.length:
            pieces.append(section(child, max(lo, 0), min(hi, child.length)))
        lo -= child.length
        hi -= child.length
    return prod(pieces)


def extreme(node, component, last):
    start = 0
    while node.op != "token":
        offset = node.length if last else 0
        for child in (reversed(node.args) if last else node.args):
            if last:
                offset -= child.length
            if component & child.support:
                node = child
                start += offset
                break
            if not last:
                offset += child.length
        else:
            raise ValueError("missing recurrent child")
    return start, node.args[0]


def at(node, pos):
    while node.op != "token":
        for child in node.args:
            if pos < child.length:
                node = child
                break
            pos -= child.length
        else:
            raise ValueError("offset outside a grouped column")
    return node.args[0]


def wrap(root, intervals):
    """Apply powers to a laminar collection of intervals in the unmodified DAG."""
    cuts = sorted(set((i, j) for i, j in intervals if i < j), key=lambda t: (t[0], -t[1]))
    pos = 0

    def inner(start, end):
        nonlocal pos
        parts = []
        while pos < len(cuts) and cuts[pos][0] < end:
            a, b = cuts[pos]
            if a < start or b > end:
                raise ValueError("nonlaminar marked bands")
            pos += 1
            parts.extend((section(root, start, a), power(inner(a, b))))
            start = b
        parts.append(section(root, start, end))
        return prod(parts)

    return inner(0, root.length)


@dataclass
class Compilation:
    ports: dict
    grouping: int
    depth: int
    rounds: int
    marks: tuple
    g: dict
    modified: dict


def compile_returns(system, cert):
    """Compile one verified system using the synchronous-return theorem.

    This function returns constructed terms, never new premises for saturation.
    A seed with unknown support is outside this ground implementation.
    """
    system.verify(cert)
    k, h = system.run, system.h
    if any(p.content is None for p in system.seeds.values()):
        raise ValueError("expected ground seed words")
    names = tuple(sorted(h))
    live = set(names)
    while True:
        after = {i for i in live if live.intersection(h[i])}
        if after == live:
            break
        live = after
    if not live:
        return Compilation({i: k.mul() for i in names}, len(names), 0, 0, (), {}, {})

    def step(state):
        table = dict(zip(names, state))
        out = []
        for i in names:
            v = k.identity
            alphabet, incidence = set(), set()
            for j in h[i]:
                val, support, letters = table[j]
                v = tuple(val[q] for q in v)
                alphabet.update(support)
                incidence.update(letters)
            out.append((v, frozenset(alphabet), frozenset(incidence)))
        return tuple(out)

    initial = tuple((system.seeds[i].value, system.seeds[i].content, frozenset(i)) for i in names)
    n = universal_exponent(initial, step)
    leaves = {i: Expr("token", (i,), 1, frozenset(i)) for i in sorted(live)}

    def grouped(exponent):
        current = leaves
        for _ in range(exponent):
            current = {i: prod(current[j] for j in h[i] if j in live) for i in leaves}
        return current

    g = grouped(n)
    components = {i: frozenset(j for j in g[i].support if i in g[j].support) for i in g}
    rays = [(i, last) for i, c in components.items() if c for last in (False, True)]
    successors = {(i, last): (extreme(g[i], components[i], last)[1], last) for i, last in rays}
    multiplier = universal_exponent(tuple(rays), lambda state: tuple(successors[t] for t in state))
    if multiplier != 1:
        n *= multiplier
        g = grouped(n)
    beta = dict(system.seeds)
    for _ in range(n):
        beta = {i: k.mul(*(beta[j] for j in h[i])) for i in names}

    classes = {i: frozenset(i) for i in g}
    for _, i, j in system.permanent:
        if i in live:
            merged = classes[i] | classes[j]
            for x in merged:
                classes[x] = merged

    marks, used = [], {}
    for i, last in rays:
        owner = tuple(sorted(classes[i]))
        col, path, seen = owner, [], {}
        while True:
            if len(path) > used.get(owner, 0):
                if col in seen:
                    break
                seen[col] = len(path)
            focus = col[owner.index(i)]
            offset = extreme(g[focus], components[i], last)[0]
            col = tuple(at(g[t], offset) for t in col)
            path.append(offset)
        marks.append((owner, seen[col], tuple(path)))
        used[owner] = len(path)
    depth = max(used.values(), default=0) + 2
    powers = [leaves]
    for _ in range(depth):
        powers.append(substitute(g, powers[-1], prod, power))

    @lru_cache(None)
    def expanded_length(node, levels):
        if node.op == "token":
            return powers[levels][node.args[0]].length
        return sum(expanded_length(c, levels) for c in node.args)

    def address(i, path):
        start = 0
        for d, offset in enumerate(path, 1):
            start += expanded_length(section(g[i], 0, offset), depth-d)
            i = at(g[i], offset)
        return start, start + powers[depth-len(path)][i].length

    cuts = {i: [] for i in g}
    for owner, begin, path in marks:
        for i in owner:
            a, b = address(i, path[:begin])
            c, d = address(i, path)
            cuts[i].extend(((a, c), (d, b)))
    modified = {i: wrap(powers[-1][i], cuts[i]) for i in g}

    # One step for scattered words, 3 * (one cut + four rich rounds),
    # and two final steps for stationarity on each branching component.
    @lru_cache(None)
    def cost(i):
        c = components[i]
        lower = max((cost(t) for t in g[i].support - c), default=0)
        if not c:
            return lower + 1
        first = extreme(g[i], c, False)[0]
        last = extreme(g[i], c, True)[0]
        return lower + (18 if first != last else 2)
    rounds = max(map(cost, g))
    ports = {i: beta[i] for i in g}
    expected = system.actions()
    for _ in range(rounds):
        ports = substitute(modified, ports, lambda xs: k.mul(*xs), k.power)
        if any(ports[i].value != expected[i] or ports[i].content != beta[i].content for i in g):
            raise RuntimeError("modified expansion changed an observation")
    ports.update((i, k.mul()) for i in names if i not in live)
    if any(ports[i].value != expected[i] for i in names):
        raise RuntimeError("incorrect final action")
    return Compilation(ports, n, depth, rounds, tuple(marks), g, modified)

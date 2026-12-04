"""Finite profile tests for removing a ranked binder from an equation diagram."""

from itertools import product

from sigma4_equation_registers import compose


def unbounded(h, pair):
    """Does any h^n(i) have unboundedly many occurrences of this adjacency?"""
    tokens = tuple(h)
    bounds = {i: (i, i) for i in tokens}
    counts = dict.fromkeys(tokens, 0)
    history = {}

    def linear(vector):
        return {i: sum(vector[j] for j in h[i]) for i in tokens}

    while True:
        state = tuple(bounds.values())
        previous = history.setdefault(state, [])
        for old in previous:
            if all(old[i] <= counts[i] for i in tokens):
                diff = {i: counts[i] - old[i] for i in tokens}
                for _ in tokens:
                    diff = linear(diff)
                return any(diff.values())
        previous.append(counts)
        counts = linear(counts)
        new = {}
        for i in tokens:
            pieces = [bounds[j] for j in h[i] if bounds[j] is not None]
            counts[i] += sum((a[1], b[0]) == pair for a, b in zip(pieces, pieces[1:]))
            new[i] = (pieces[0][0], pieces[-1][1]) if pieces else None
        bounds = new


def profile(system):
    """Return recurrent seams, forced components and failed rectangular checks."""
    h, values = system.h, system.actions()
    frequent = {(i, j) for i, j in product(h, repeat=2) if unbounded(h, (i, j))}
    groups = {i: frozenset([i]) for i in h}
    links = frequent | {(i, j) for level, i, j in system.permanent if level >= 2}
    for i, j in links:
        component = groups[i] | groups[j]
        for t in component:
            groups[t] = component
    compressed = {groups[i] for i, _ in frequent}
    failed = set()
    for group in compressed:
        elems = {values[i] for i in group}
        if (any(compose(x, x) != x for x in elems)
                or any(compose(compose(x, y), z) != compose(x, z)
                       for x, y, z in product(elems, repeat=3))):
            failed.add(group)
    return frequent, compressed, failed


def verify_connectors(system, representatives, label, plans):
    """Check action-level connector hypotheses. No comparison is inferred here.

    representatives maps actions to actual words in the observer alphabet.
    label maps each token to its matching class. Each plan is
    (anchor, {class: (u,v)}, set of directed class pairs).
    Return whether absorbability is transitive, sufficient for mixed transfer.
    """
    actions = system.actions()
    observer, one = system.run.observer, system.run.identity

    def mul(*xs):
        value = one
        for x in xs:
            value = compose(value, x)
        return value

    if set(label) != set(actions) or any(label[i] != label[j]
            for level, i, j in system.permanent if level >= 2):
        raise ValueError("bad permanent coloring")
    for action, word in representatives.items():
        if mul(*(tuple(observer.step(q, a) for q in one) for a in word)) != action:
            raise ValueError("incorrect representative")
    colors = set(label.values())
    covered, allowed = set(), set()
    for e, connectors, good in plans:
        if not connectors.keys() <= colors or covered.intersection(connectors):
            raise ValueError("unknown or duplicate component")
        if e not in representatives or mul(e, e) != e:
            raise ValueError("invalid anchor")
        covered.update(connectors)
        for i, x in actions.items():
            if label[i] in connectors:
                u, v = connectors[label[i]]
                if u not in representatives or v not in representatives or mul(x, u, e, v, x) != x:
                    raise ValueError("invalid outer action")
        for c, d in good:
            if c not in connectors or d not in connectors:
                raise ValueError("cross-component seam")
            for i, j in product(actions, repeat=2):
                if (label[i], label[j]) == (c, d):
                    if mul(e, connectors[c][1], actions[i], actions[j], connectors[d][0], e) != e:
                        raise ValueError("invalid inner action")
            allowed.add((c, d))
    for i, j in product(actions, repeat=2):
        if (label[i], label[j]) not in allowed and unbounded(system.h, (i, j)):
            raise ValueError("unbounded unabsorbed seam")
    return all((i, k) in allowed for i, j in allowed for l, k in allowed if j == l)

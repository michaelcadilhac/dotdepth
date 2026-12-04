"""Check the hypotheses of hierarchical rank elimination on a supplied proof."""

from sigma4_equation_registers import compose


def check_hierarchy(system, cert, order, base):
    """Return the checked strata. The theorem constructs the (possibly huge) terms.

    The base is a mapping to independently displayed ground ports of the
    original register diagram. This reference checker uses explicit reversed
    permanent edges as a sufficient condition on any permanent seed axioms.
    """
    system.verify(cert)
    k, h = system.run, system.h
    if any(not word for word in h.values()):
        raise ValueError("erasing expansion")
    actions = {i: p.value for i, p in system.seeds.items()}

    def value(word):
        x = k.identity
        for i in word:
            x = compose(x, actions[i])
        return x

    if any(value(h[i]) != actions[i] for i in h):
        raise ValueError("unstable initial actions")
    if any(j > 1 and (j-1, b, a) not in system.permanent for j, a, b in system.permanent):
        raise ValueError("missing explicit reverse of permanent edge")

    live = set(h)
    rules = system.obligations | system.permanent
    strata = []
    for x in order:
        if (x not in live or x in system.growth
                or any(x in a+b for _, a, b in system.permanent)):
            raise ValueError("ineligible token")
        live.remove(x)
        parts = h[x].split(x)
        if len(parts) < 3 or parts[0] or parts[-1] or any(x in h[i] for i in live):
            raise ValueError("not a protected branching token")
        e = actions[x]
        if compose(e, e) != e or any(compose(compose(e, value(g)), e) != e for g in parts[1:-1]):
            raise ValueError("incompatible internal action")
        descendants = {x}
        while True:
            more = set("".join(h[i] for i in descendants)) - descendants
            if not more:
                break
            descendants.update(more)
        incident = {(j, a, b) for j, a, b in rules if x in a+b}
        for j, a, b in incident:
            if j >= 2 and (x in a) != (x in b):
                raise ValueError("presence is not invariant")
            if j <= 2 and set(a+b) - descendants:
                raise ValueError("lower letter outside reachable support")
        strata.append((x, len(parts) - 2, len(incident)))
        rules = rules - incident

    if live != set(base):
        raise ValueError("incomplete restricted base")
    k._check(*base.values())
    if any(p.content is None or p.value != actions[i] for i, p in base.items()):
        raise ValueError("incorrect ground base action")

    def ground(word):
        return k.mul(*(base[i] for i in word))

    edges = [(j, ground(a), ground(b)) for j, a, b in rules]
    if system.growth:
        anchor = k.power(ground(sorted(system.growth)))
        for i in system.growth:
            edges.extend(((1, base[i], anchor), (1, anchor, base[i])))
    if any(not k.proves(j, p, q) for j, p, q in edges):
        raise ValueError("missing comparison proof in the ground base")
    return tuple(strata)

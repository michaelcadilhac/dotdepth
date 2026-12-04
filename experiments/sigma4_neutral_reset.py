"""Sufficient check for stationary ground replacement with neutral reset contexts."""

from sigma4_equation_registers import compose, omega


def reset_terms(system, certificate, neutral):
    """Return ground ports after checking the neutral reset theorem hypotheses.

    The program constructs terms. It does not insert unverified register facts.
    Ground comparisons not rederived by the core register closure use the
    neutral-padding and stationary-seed lemmas, as proved in the linked note.
    """
    system.verify(certificate)
    k, h, seeds = system.run, system.h, system.seeds
    neutral = frozenset(neutral)
    if not neutral or not neutral <= h.keys():
        raise ValueError("invalid neutral alphabet")
    if any(p.content is None for p in seeds.values()):
        raise ValueError("not a ground seed")
    for i, word in h.items():
        active = "".join(c for c in word if c not in neutral)
        if not word or active != ("" if i in neutral else i):
            raise ValueError("non-neutral residual expansion")
    m = system.actions()
    if any(p.value != m[i] for i, p in seeds.items()):
        raise ValueError("advance the seeds first")
    e = omega(seeds[min(neutral)].value)
    if any(omega(seeds[i].value) != e for i in neutral):
        raise ValueError("inconsistent neutral group")
    if any(compose(compose(e, x), e) != x for x in m.values()):
        raise ValueError("outside the neutral local monoid")
    library = [seeds[i] for i in sorted(neutral)]
    pad = k.power(k.mul(*library))
    for _ in range(3):
        pad = k.power(k.mul(pad, *(k.mul(pad, z, pad) for z in library)))
    result = {i: k.mul(pad, x, pad) for i, x in seeds.items()}
    if any(result[i].value != m[i] for i in m):
        raise RuntimeError("failed to preserve the observer")
    return result

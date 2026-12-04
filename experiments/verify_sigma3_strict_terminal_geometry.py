"""Finite geometric certificates used in the all-stage strict selector induction."""
from collections import defaultdict
import json
import pickle
import numpy as np

from sigma3_strict_guarded_selector347 import OUT
from sigma3_late_selector347 import OUT as LATE_OUT
from verify_sigma3_selector_first_gap import reach
from verify_sigma3_selector_second_gap import monitor


def profile_machine(alphabet):
    p = alphabet.index('p')
    primitive = [(0, 1, 2)]
    primitive_step = []
    for z in primitive:
        row = []
        for g in ((1, 2, 2), (2, 0, 2)):
            y = tuple(g[i] for i in z)
            if y not in primitive:
                primitive.append(y)
            row.append(primitive.index(y))
        primitive_step.append(row)
    # First gate, work action before it, last gate, trailing work action,
    # and status of the first q block. Gate indices are physical letters.
    profiles = [(-1, 0, -1, 0, 0)]
    index = {profiles[0]: 0}
    transitions = []
    for first, prefix, last, suffix, qstate in profiles:
        row = []
        for a, letter in enumerate(alphabet):
            qnext = monitor(qstate, a, alphabet, first=True)
            if a >= p:
                value = first if first >= 0 else a, prefix, a, 0, qnext
            else:
                marker_letters = 'uv' if 'u' in alphabet else 'ab'
                if letter in marker_letters:
                    trailing = primitive_step[suffix][marker_letters.index(letter)]
                elif 'u' in alphabet:
                    trailing = suffix
                else:
                    trailing = primitive.index((2, 2, 2))
                value = first, prefix if first >= 0 else trailing, last, trailing, qnext
            if value not in index:
                index[value] = len(profiles)
                profiles.append(value)
            row.append(index[value])
        transitions.append(row)
    return profiles, transitions


def check(folder):
    data = pickle.loads((folder / 'input.pkl').read_bytes())
    values = np.asarray(data['elements'], dtype=np.int16)
    table = np.asarray(data['table'], dtype=np.int16)
    alpha, gens, ids = data['original_alphabet'], data['generators'], data['generator_indices']
    right = table[:, ids]
    n, degree = values.shape
    moves = [{g[i] for g in gens if g[i] >= 0} for i in range(degree)]
    reverse = [{i for i in range(degree) if j in moves[i]} for j in range(degree)]
    c0, c1, c2 = [sorted(reach(i, moves) & reach(i, reverse)) for i in range(3)]
    corridor = reach(1, moves) & reach(2, reverse)
    transit = corridor - set(c1) - set(c2)
    roots = {s for s, v in enumerate(values) if any(v[j] in c0 for j in c0)}
    crossings = {s for s, v in enumerate(values) if any(v[j] in c2 for j in c1)}
    assert roots.isdisjoint(crossings)
    live = roots | {s for s, v in enumerate(values) if any(v[j] in corridor for j in c1)}
    prefixes = {(v[0], v[1]) for v in values if v[0] in c0 and v[1] in c1}
    suffixes = {(i, j) for i in c0 for j in c2 if any((v[i], v[j]) == (0, 2) for v in values)}
    contextual = {(s, t) for s in roots for t in crossings
                  if any((values[s, i], values[t, j]) in suffixes for i, j in prefixes)}
    profiles, trans = profile_machine(alpha)
    points = [(0, 0)]
    seen = set(points)
    by_profile = defaultdict(set)
    for s, pr in points:
        by_profile[pr].add(s)
        for a in range(len(ids)):
            t = int(right[s, a])
            if t not in live:
                continue
            y = t, trans[pr][a]
            if y not in seen:
                points.append(y)
                seen.add(y)
    for hits in by_profile.values():
        assert all((s, t) in contextual for s in hits & roots for t in hits & crossings)

    # Every square-idempotent scalar containing a gate has no fixed point
    # anywhere on the transient corridor. A fully accepted q block leaves no
    # state in C0 alive. The unique successful central h exit is followed by
    # either the final q workspace or arrival in C2.
    pure = {0}
    todo = [0]
    for s in todo:
        for a in range(alpha.index('p')):
            t = int(right[s, a])
            if t not in pure:
                pure.add(t)
                todo.append(t)
    gate_idempotents = [s for s in range(n) if s not in pure and table[s, s] == s]
    assert all(values[s, j] != j for s in gate_idempotents for j in transit)
    h, q, o = [ids[alpha.index(let)] for let in 'hqo']
    hstart, qstart = int(values[h, 3]), int(values[q, 4])
    tail = reach(qstart, moves) & transit
    assert {3, 4, hstart, qstart} <= transit
    opened = {hstart}
    todo = [hstart]
    for z in todo:
        for g in gens[:alpha.index('p')]:
            t = g[z]
            if t >= 0 and t not in opened:
                todo.append(t)
                opened.add(t)
    assert (opened & corridor) <= transit
    assert {int(values[o, i]) for i in opened} == {-1, 4}
    # All gate-free work scalars are represented in the explicit pure part.
    # Check every accepting q macro on the pre/post corridor.
    accepted_q = {int(table[table[q, w], o]) for w in pure if values[table[table[q, w], o], 4] == 2}
    assert accepted_q and all(values[s, j] < 0 for s in accepted_q for j in c0)
    # Literal descent after the central h's exit has no choice before the
    # required accepted q. Failed work paths simply remain undefined.
    assert [(a, g[4]) for a, g in enumerate(gens) if g[4] >= 0] == [(alpha.index('q'), qstart)]
    assert all(g[j] < 0 for j in tail for a, g in enumerate(gens)
               if a >= alpha.index('p') and a != alpha.index('o'))
    assert {int(values[o, j]) for j in tail} <= {-1, 2}
    report = dict(verified=True, monoid_size=n, monoid_degree=degree,
                  local_root_actions=len(roots), local_crossing_actions=len(crossings),
                  diagonal_local_crossings=0,
                  scalar_candidates=len(roots)*len(crossings), contextual_pairs=len(contextual),
                  noncontextual_pairs=len(roots)*len(crossings)-len(contextual),
                  profile_states=len(profiles), live_scalar_profile_states=len(points),
                  realized_profiles=len(by_profile), common_profile_noncontextual_pairs=0,
                  common_prefix_states=len(prefixes), common_suffix_states=len(suffixes),
                  gate_idempotents=len(gate_idempotents), transient_states=len(transit),
                  gate_idempotents_fixing_transit=0, accepted_q_macro_values=sorted(accepted_q),
                  accepted_q_live_C0_starts=0, terminal_q_workspace=sorted(tail))
    (folder / 'terminal-geometry-verification.json').write_text(json.dumps(report, indent=2) + '\n')
    return report


if __name__ == '__main__':
    print(json.dumps([check(OUT), check(LATE_OUT / 'conditional')]))

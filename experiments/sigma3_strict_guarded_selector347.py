"""Generate the guarded old-160-only variant and test its pure central cuts."""
import json
import gzip
import pickle
from pathlib import Path

from full_expansion_fast_search import monoid
from full_expansion_sigma1 import Expansion
from sigma3_three_round_selector347 import ALPHABET, BASE, build
from verify_sigma3_selector_second_gap import check as verify_second_gap
from verify_sigma3_three_round_old_core import update


OUT = Path('proof-search/_archive/research-cache/347-strict-guarded-selector')


def main():
    old = pickle.loads(BASE.read_bytes())
    base = old['input']
    gs = build(base['generators'], strict_bridge=True)
    elements, table, ids, words, omega = monoid(gs, limit=5000)
    old_ids = {0: 0}
    old_part = [0]
    for s in old_part:
        for g, og in zip(ids[:6], base['generator_indices'], strict=True):
            t, ot = table[s][g], base['table'][old_ids[s]][og]
            if t not in old_ids:
                old_ids[t] = ot
                old_part.append(t)
            assert old_ids[t] == ot
    assert len(set(old_ids.values())) == len(old_part) == 347
    outside = set(range(len(elements))) - set(old_part)
    assert set(ids[6:]) <= outside
    assert all(table[s][g] in outside and table[g][s] in outside for s in outside for g in ids)
    work = {0: 0}
    positions = [0]
    for s in positions:
        for g, og in zip(ids[:8], base['generator_indices'] + [28, 28], strict=True):
            t, ot = table[s][g], base['table'][work[s]][og]
            if t not in work:
                work[t] = ot
                positions.append(t)
            assert work[t] == ot
    to_new = {ot: s for s, ot in old_ids.items()}
    assert {s for s, ot in work.items() if ot == 160} == {to_new[160]}
    u, v, p, q, h, o = ids[6:]

    def product(*factors):
        x = 0
        for t in factors:
            x = table[x][t]
        return x

    def action(x):
        return {s: t for s, t in enumerate(elements[x]) if t >= 0}

    for s, ot in work.items():
        macro = elements[product(h, s, o)]
        assert (macro[3] == 4) == (ot == 160)
        assert (macro[1] == 1) == (base['elements'][ot][2] == 2)
        assert (macro[2] == 2) == (ot == 160)
    left = omega[product(u, v)]
    right = product(left, u, left)
    core = {i: product(h, to_new[i], o) for i in [28, 151, 160, 166]}
    source = product(p, right, o, core[28], q, right, o)
    target = product(p, left, o, core[160], q, left, o)
    f = product(p, right, o, core[151], q, right, o)
    g = product(p, right, o, core[160], q, right, o)
    assert action(source) == {0: 0} and action(target) == {1: 2}
    assert action(f) == {0: 0, 1: 1} and action(g) == {0: 0, 2: 2}
    assert product(f, target, g) == target
    assert not action(product(p, left, o, core[166], q, left, o))
    assert 0 == elements[source][0] and 2 == elements[target][1]
    terminal = old['source']
    with gzip.open('proof-search/_archive/sigma3-347-positive.json.gz', 'rt') as stream:
        old_positive = json.load(stream)
    old_rows = [0] * len(terminal)
    for i in old_positive['maximal_roots']:
        root, _, members = old_positive['proofs'][i][:3]
        for member in members:
            old_rows[member] |= 1 << root
    assert old_rows == old['projected_pi2_rows']
    assert update(Expansion(base['table']), terminal, old_rows) == terminal
    old_A = [i for i, t in enumerate(base['elements']) if t[2] == 2]
    joint = [i for i, (_, rating) in enumerate(terminal)
             if rating >> 160 & 1 and any(rating >> a & 1 for a in old_A)]
    assert joint == [98, 192, 277, 444, 493, 495]
    assert all(not (old_rows[i] >> 160 & 1) for i in joint)
    terms = {'X': source, 'Y': target, 'f_left': f, 'g_right': g, 'core': core}
    OUT.mkdir(exist_ok=True, parents=True)
    data = dict(generators=gs, elements=elements, table=table, generator_indices=ids, words=words,
                omega=omega, original_alphabet=ALPHABET, witness=terms)
    (OUT / 'input.pkl').write_bytes(pickle.dumps(data))
    report = dict(size=len(table), degree=len(gs[0]), table_entries=len(table)**2,
                  old_part=len(old_part), work_part=len(work), unique_work_connector=to_new[160],
                  old_terminal_joint_indices=joint, old_joint_rows_admitting_B=[],
                  old_terminal_element_set_exactly_fixed=True, witness=terms)
    (OUT / 'design-verification.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report), flush=True)
    print(json.dumps(verify_second_gap(OUT)))


if __name__ == '__main__':
    main()

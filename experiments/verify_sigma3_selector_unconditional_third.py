"""Rebind the unrestricted selector's third-round member through its work face."""
import json
import pickle
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from full_expansion_fast_search import monoid
from full_expansion_sigma1 import Expansion
from sigma3_211_first_embedding import expansion
from sigma3_late_selector347 import OUT
from verify_projected_sigma2_positive import verify


def verify_oracle(folder, name, table, generators, projection, root, temporary):
    status, relation = map(json.loads, (folder / (name + ".jsonl")).read_text().splitlines())
    assert status["complete"]
    certificate = json.loads((folder / (name + "-positive.json")).read_text())
    lower = verify(table, generators, projection, root, certificate, relation)
    nt, pt, upper = [temporary / (name + suffix) for suffix in ("-n", "-p", "-upper")]
    with nt.open("w") as stream:
        print(len(table), len(generators), file=stream)
        print(*generators, file=stream)
        for row in table:
            print(*row, file=stream)
    with pt.open("w") as stream:
        print(len(root), file=stream)
        print(*projection, file=stream)
        for row in root:
            print(*row, file=stream)
    with upper.open("w") as stream:
        points = relation["maximal_pointed_ratings"]
        print(len(points), file=stream)
        for source, mask, members in points:
            print(source, mask, len(members), *members, file=stream)
    upper_checker = Path("proof-search/_archive/research-cache/bin/verify-projected-upper")
    checked = json.loads(subprocess.check_output([upper_checker, nt, pt, upper]))
    assert checked["verified_upper"]
    return relation["projected_sigma2_pairs"], dict(lower=lower, upper=checked)


def main():
    folder = OUT / "pure355"
    data = pickle.loads((OUT / "input.pkl").read_bytes())
    gs, outer, outer_table, ids = [data[k] for k in ("generators", "elements", "table", "generator_indices")]
    work, table, work_gens, _, _ = monoid(gs[:6], limit=355)
    assert len(work) == 355
    work_rank = min(len({p for p in s if p >= 0}) for s in work)
    gate_rank = max(len({p for p in s if p >= 0}) for s in gs[6:])
    assert work_rank > gate_rank
    with TemporaryDirectory() as temp:
        temporary = Path(temp)
        pairs, verified_base = verify_oracle(folder, "base", table, work_gens, list(range(len(work))),
                                              table, temporary)
        ex, _, first, first_gens, _ = expansion(dict(table=table), pairs)
        first_index = {x: i for i, x in enumerate(first)}
        first_table = [[first_index[ex.multiply(x, y)] for y in first] for x in first]
        pairs, verified_first = verify_oracle(folder, "E1", first_table, [first_index[x] for x in first_gens],
                                               [s for s, _ in first], table, temporary)
    rows = [0] * len(first)
    for r, i in pairs:
        rows[i] |= 1 << r
    updates = []
    for i, (s, rating) in enumerate(first):
        middle = ex.product(ex.product(rating, rows[i]), rating) if first_table[i][i] == i else 0
        updates.append((s, rating | middle))
    second, _, _ = ex.generate(updates)
    s, rating = second[98]
    assert s == 28 and set(ex.members(rating)) == {28, 151, 160}
    outer_index = {t: i for i, t in enumerate(outer)}
    for scalar in (ids[0], ids[1], *ids[6:]):
        assert outer_table[scalar][scalar] != scalar

    def product(*scalars):
        value = 0
        for scalar in scalars:
            value = outer_table[value][scalar]
        return value

    a, b = ids[:2]
    p, q, h, o = ids[6:]
    L = data["omega"][product(a, b)]
    R = product(L, a, L)

    def macro(control, core):
        return product(p, control, o, h, outer_index[work[core]], o, q, control, o)

    x = macro(R, s)
    f = macro(R, 151)
    g = macro(R, 160)
    y = macro(L, s)
    full = {macro(R, member) for member in ex.members(rating)}
    assert (x, y) == (594, 870)
    assert full == {x, f, g} and {product(i, j) for i in full for j in full} == full
    assert outer_table[x][x] == x and product(f, y, g) == y
    report = dict(pair=[x, y], work_size=len(work), first_size=len(first), second_size=len(second),
                  work_rank_min=work_rank, gate_rank_max=gate_rank, core_index=98,
                  core=[s, sorted(ex.members(rating))], expanded_source=[x, sorted(full)],
                  sandwich=[f, y, g], verified_third_graph_member=True,
                  base_certification=verified_base, first_certification=verified_first)
    out = OUT / "third-unconditional-verification.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()

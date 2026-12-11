"""Verify the new rated-partner sandwich on the accepted strict-selector table."""
import json
import pickle
from pathlib import Path


def main():
    folder = Path("proof-search/_archive/research-cache/347-strict-guarded-selector")
    data = pickle.loads((folder / "input.pkl").read_bytes())
    table, ids = data["table"], data["generator_indices"]

    def product(*values):
        state = 0
        for value in values:
            state = table[state][value]
        return state

    u, v, p, q, h, o = ids[6:]
    l = data["omega"][product(u, v)]
    r = product(l, u, l)

    def macro(control, h_interval):
        return product(p, control, o, h_interval, q, control, o)

    # The domination argument guarantees these three old alternatives.
    cores = data["witness"]["core"]
    forced = (28, 151, 160)
    accepting = {macro(l, cores[k]) for k in forced}
    rejecting = {macro(r, cores[k]) for k in forced}
    # Extra alternative work values in a dominating revised state cannot change
    # these sets. Its anchor is old and the old-letter condition is clopen.
    old = {0}
    pending = [0]
    for s in pending:
        for letter in ids[:6]:
            target = table[s][letter]
            if target not in old:
                old.add(target)
                pending.append(target)
    assert len(old) == 347
    assert {macro(l, product(h, s, o)) for s in old} == accepting
    assert {macro(r, product(h, s, o)) for s in old} == rejecting
    e, target = 154, 2129
    old_middle = macro(l, cores[28])
    assert old_middle == 19 and accepting == {19, 2129}
    assert e == macro(r, cores[28]) and rejecting == {59, 154, 1820}
    assert {product(i, j) for i in rejecting for j in rejecting} == rejecting
    assert product(59, target, 1820) == target
    assert all(product(i, old_middle, j) != target for i in rejecting for j in rejecting)
    report = dict(ordinary_core_seed_index=98, forced_old_work_alternatives=list(forced),
                  checked_extra_old_values=len(old), upper_scalar=e, upper_rating=sorted(rejecting),
                  lower_scalar=old_middle, lower_rating=sorted(accepting),
                  sandwich=[59, target, 1820], resulting_pair=[e, target], update_at_most=3)
    (folder / "rated-partner-repair.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()

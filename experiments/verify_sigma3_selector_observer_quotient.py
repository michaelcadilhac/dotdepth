"""Quotient the strict selector by the two live path languages and work-bit."""
import json
import pickle

from verify_sigma3_strict_context_independent import OUT, closure


def minimize(generators, states, accepting):
    states = sorted(states | {-1})
    blocks = {s: int(s == accepting) for s in states}
    while True:
        identifiers = {}
        nxt = {}
        for s in states:
            dest = tuple(blocks.get(g[s], blocks[-1]) if s >= 0 else blocks[-1] for g in generators)
            kind = blocks[s], dest
            nxt[s] = identifiers.setdefault(kind, len(identifiers))
        if nxt == blocks:
            break
        blocks = nxt
    representatives = [min(s for s in states if blocks[s] == i) for i in sorted(set(blocks.values()))]
    return blocks, representatives


def main():
    d = pickle.loads((OUT / "input.pkl").read_bytes())
    alph, gs, ids, table, elements = [d[k] for k in ("original_alphabet", "generators", "generator_indices",
                                                       "table", "elements")]
    edges = [{g[s] for g in gs if g[s] >= 0} for s in range(len(gs[0]))]
    reverse = [{s for s, neighbors in enumerate(edges) if t in neighbors} for t in range(len(gs[0]))]
    downstream = lambda s: closure([s], edges.__getitem__)
    upstream = lambda s: closure([s], reverse.__getitem__)
    c0, c1, c2 = [downstream(i) & upstream(i) for i in range(3)]
    corridor = downstream(1) & upstream(2)
    tail = (downstream(gs[alph.index("q")][4]) & corridor) - c1 - c2
    front = corridor - c1 - c2 - tail
    phase = {p: i for i, area in enumerate((c0, c1, c2, tail, front)) for p in area}
    partition = [minimize(gs, c0, 0), minimize(gs, corridor, 2)]
    merged = []
    for blocks, _ in partition:
        for number in set(blocks.values()):
            cell = sorted(s for s in blocks if blocks[s] == number)
            if len(cell) > 1:
                merged.append(cell)
            assert len({phase.get(s, -1) for s in cell}) == 1
        assert blocks[-1] not in {blocks[s] for s in blocks if s >= 0}
    old = closure([0], lambda i: (table[i][g] for g in ids[:6]))
    work = closure([0], lambda i: (table[i][g] for g in ids[:8]))

    def image(action, tag):
        types = []
        for blocks, reps in partition:
            types.append(tuple(blocks.get(action[s], blocks[-1]) if s >= 0 else blocks[-1] for s in reps))
        return tuple(types), tag

    def mul(left, right):
        x, a = left
        y, b = right
        return tuple(tuple(r[p] for p in l) for l, r in zip(x, y, strict=True)), a or b

    n = len(elements)
    images = [image(s, i not in work) for i, s in enumerate(elements)]
    idx = {}
    proj = [idx.setdefault(s, len(idx)) for s in images]
    assert all(mul(images[i], images[g]) == images[table[i][g]] for i in range(n) for g in ids)
    assert len({proj[s] for s in old}) == len(old) == 347
    assert len({proj[s] for s in work}) == len(work) == 352
    assert {proj[s] for s in old}.isdisjoint(proj[s] for s in range(n) if s not in old)
    assert {proj[s] for s in work}.isdisjoint(proj[s] for s in range(n) if s not in work)
    assert all(proj[g] != proj[table[g][g]] for g in ids[6:])
    x, y = [d["witness"][key] for key in ("X", "Y")]
    assert all((s[0] == 0) == (elements[x][0] == 0) for i, s in enumerate(elements) if proj[i] == proj[x])
    assert all((s[1] == 2) == (elements[y][1] == 2) for i, s in enumerate(elements) if proj[i] == proj[y])
    by_action_only = {state for state, tag in images}
    assert len(by_action_only) == 2289 and len(idx) == 2290
    out = dict(original_size=n, quotient_size=len(idx), size_without_work_bit=len(by_action_only),
               alphabet=alph, old_face=347, work_face=352, verified_generator_edges=n*len(ids),
               live_source_classes=len(partition[0][1])-1, live_corridor_classes=len(partition[1][1])-1,
               phase_respecting_merged_cells=merged, projected_pair=[proj[x], proj[y]],
               original_pair=[x, y], quotient_generator_ids=[proj[g] for g in ids],
               generators=[images[g] for g in ids], initial_states=[partition[0][0][0], partition[1][0][1]],
               accepting_states=[partition[0][0][0], partition[1][0][2]],
               cropped_sink_states=[partition[0][0][-1], partition[1][0][-1]])
    (OUT / "observer-quotient.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "generators"}))


if __name__ == "__main__":
    main()

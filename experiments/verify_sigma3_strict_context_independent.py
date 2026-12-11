"""Independently verify that live M3201 crossing pairs admit literal outer contexts."""
from collections import defaultdict, deque
import json
import pickle
from pathlib import Path


OUT = Path("proof-search/_archive/research-cache/347-strict-guarded-selector")
EMPTY = ("", "", False)


def closure(seeds, successors):
    seen = set(seeds)
    work = deque(seen)
    while work:
        for nxt in successors(work.popleft()):
            if nxt not in seen:
                seen.add(nxt)
                work.append(nxt)
    return seen


def add_uv(signature, letter):
    first, last, repeated = signature
    return first or letter, letter, repeated or last == letter


def advance(profile, letter):
    # The first/last gate and first/last work runs concern the erased gate/u/v word.
    # The q run starts immediately after the first q and ends at the next gate.
    first_gate, last_gate, head, tail, q_state, q_run = profile
    if letter in "abcdef":
        return profile
    if letter in "uv":
        tail = add_uv(tail, letter)
        if not first_gate:
            head = tail
        if q_state == "open":
            q_run = add_uv(q_run, letter)
        return first_gate, last_gate, head, tail, q_state, q_run
    assert letter in "pqho"
    if q_state == "open":
        q_state = letter
    elif q_state == "absent" and letter == "q":
        q_state = "open"
    return first_gate or letter, letter, head, EMPTY, q_state, q_run


def main():
    d = pickle.loads((OUT / "input.pkl").read_bytes())
    alph, gs, actions = d["original_alphabet"], d["generators"], d["elements"]
    table, ids = d["table"], d["generator_indices"]
    neighbors = [{g[s] for g in gs if g[s] >= 0} for s in range(len(gs[0]))]
    reverse = [{s for s, edges in enumerate(neighbors) if t in edges} for t in range(len(gs[0]))]
    ends = lambda s: closure([s], neighbors.__getitem__)
    starts = lambda s: closure([s], reverse.__getitem__)
    c0, c1, c2 = [ends(s) & starts(s) for s in (0, 1, 2)]
    corridor = ends(1) & starts(2)
    transit = corridor - c1 - c2
    sources = {i for i, t in enumerate(actions) if any(t[p] in c0 for p in c0)}
    crossings = {i for i, t in enumerate(actions) if any(t[p] in c2 for p in c1)}
    live = sources | {i for i, t in enumerate(actions) if any(t[p] in corridor for p in c1)}
    prefix = {(t[0], t[1]) for t in actions if t[0] in c0 and t[1] in c1}
    suffix = {(p, q) for p in c0 for q in c2 if any((t[p], t[q]) == (0, 2) for t in actions)}
    initial = ("", "", EMPTY, EMPTY, "absent", EMPTY)

    def successors(pair):
        state, pr = pair
        for letter, generator in zip(alph, ids, strict=True):
            target = table[state][generator]
            if target in live:
                yield target, advance(pr, letter)

    states = closure([(0, initial)], successors)
    signature_images = defaultdict(set)
    for scalar, pr in states:
        signature_images[pr].add(scalar)
    assert set.union(*signature_images.values()) >= sources | crossings
    contextual = set()
    for s in sources:
        source = actions[s]
        for t in crossings:
            target = actions[t]
            if any((source[p], target[q]) in suffix for p, q in prefix):
                contextual.add((s, t))
    joint = {(s, t) for vals in signature_images.values() for s in vals & sources for t in vals & crossings}
    assert joint <= contextual
    reduced_images = defaultdict(set)
    for (first_gate, last_gate, _, _, q_state, q_run), vals in signature_images.items():
        reduced_images[first_gate, last_gate, q_state, q_run].update(vals)
    reduced_pairs = {(s, t) for vals in reduced_images.values() for s in vals & sources for t in vals & crossings}
    assert reduced_pairs <= contextual
    assert len(sources) * len(crossings) == 777024
    assert len(sources) * len(crossings) - len(contextual) == 197980
    pure = closure([0], lambda i: (table[i][g] for g in ids[:8]))
    gated_fixed = [(i, s) for i, t in enumerate(actions) if i not in pure and table[i][i] == i
                   for s in transit if t[s] == s]
    assert len(transit) == 16 and not gated_fixed
    out = dict(size=len(actions), sources=len(sources), crossings=len(crossings), transient=len(transit),
               literal_context_pairs=len(contextual), other_pairs=len(sources)*len(crossings)-len(contextual),
               live_scalar_signatures=len(states), reachable_signatures=len(signature_images),
               pairs_sharing_signature=len(joint), noncontextual_pairs_sharing_signature=0,
               reduced_signatures=len(reduced_images), reduced_pairs_sharing_signature=len(reduced_pairs),
               reduced_noncontextual_pairs_sharing_signature=0,
               gated_idempotent_transient_fixed_points=0)
    (OUT / "independent-context-profile.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()

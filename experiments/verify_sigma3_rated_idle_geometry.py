"""Verify the finite path and rigidity claims for the uncoded M777 counterexample."""
from collections import defaultdict
import json
import pickle

from sigma3_rated_idle_selector import ALPHABET, OUT, Table, build
from verify_sigma3_selector_second_gap import monitor_states
from verify_sigma3_strict_context_independent import EMPTY, advance, closure


def main():
    d = pickle.loads((OUT / "input.pkl").read_bytes())
    gs, phases = build()
    m = Table(gs)
    assert m.gen == d["generators"] and m.states == d["elements"] and m.right == d["right"]
    assert phases == d["phases"] and m.ids == d["generator_indices"]
    for i in range(len(m.states)):
        m.omega(i)
    actions = m.states
    degree = len(gs[0])
    edges = [{g[i] for g in gs if g[i] >= 0} for i in range(degree)]
    reverse = [{i for i in range(degree) if t in edges[i]} for t in range(degree)]
    forward = lambda i: closure([i], edges.__getitem__)
    backward = lambda i: closure([i], reverse.__getitem__)
    c0, c1, c2 = [forward(i) & backward(i) for i in (0, 1, 2)]
    corridor = forward(1) & backward(2)
    transit = corridor-c1-c2
    tail = forward(gs[ALPHABET.index("q")][4]) & transit
    front = transit-tail
    guards = [monitor_states(gs, ALPHABET, *args) for args in
              [([0], c0, False), ([1], transit, False), (c0, {0}, True), (front, {2}, True)]]
    assert all(guards[i][0] <= allowed for i, allowed in
               enumerate(({0, 1, 2, 3, 5}, {4}, {0, 5}, {4})))

    # No path staying in the transient corridor can traverse four gates.
    budget = 4
    transient_steps = closure([(p, 0) for p in transit],
        lambda state: ((t, min(budget, state[1]+int(letter in "pqho")))
                       for letter, g in zip(ALPHABET, gs, strict=True)
                       if (t := g[state[0]]) in transit))
    assert max(n for _, n in transient_steps) == 3
    assert forward(next(iter(tail))) & front == set()
    work = closure([0], lambda i: (m.right[i][a] for a in range(ALPHABET.index("p"))))
    for s, action in enumerate(actions):
        if s not in work:
            assert all(action[p] not in tail for p in tail)
        else:
            assert all(action[p] not in c2|tail for p in c1)

    # The ideal marking was added as an explicit two-state component.
    assert all((s in work) == (action[-2] == degree-2) for s, action in enumerate(actions))
    assert all((t in work) == (s in work and letter not in "pqho")
               for s, row in enumerate(m.right) for letter, t in zip(ALPHABET, row, strict=True))

    liveness = {s for s, a in enumerate(actions) if any(a[p] in c0 for p in c0)}
    crossings = {s for s, a in enumerate(actions) if any(a[p] in c2 for p in c1)}
    live = liveness | {s for s, a in enumerate(actions) if any(a[p] in corridor for p in c1)}
    left = {(a[0], a[1]) for a in actions if a[0] in c0 and a[1] in c1}
    right = {(p, q) for p in c0 for q in c2 if any((a[p], a[q]) == (0, 2) for a in actions)}
    globalized = {(s, t) for s in liveness for t in crossings
                  if any((actions[s][p], actions[t][q]) in right for p, q in left)}
    assert not any(a[0] == 0 and a[1] == 2 for a in actions)
    initial = ("", "", EMPTY, EMPTY, "absent", EMPTY)
    signatures = closure([(0, initial)],
        lambda pair: ((t, advance(pair[1], letter))
                      for letter, t in zip(ALPHABET, m.right[pair[0]], strict=True) if t in live))
    images = defaultdict(set)
    for scalar, sig in signatures:
        images[sig].add(scalar)
    common = {(s, t) for vals in images.values() for s in vals & liveness for t in vals & crossings}
    assert common <= globalized

    # Exact word language for live-to-live bridge-work paths.
    cycle = phases["h3"][:4]
    assert gs[ALPHABET.index("h")][3] == cycle[0]
    assert gs[ALPHABET.index("o")][cycle[0]] == 4
    assert all(gs[ALPHABET.index("o")][p] < 0 for p in cycle[1:])
    for i, p in enumerate(cycle):
        for letter, action in zip(ALPHABET, gs, strict=True):
            if letter == "caab"[i]:
                assert action[p] == cycle[(i+1) % 4]
            elif action[p] >= 0:
                # Leaving the viable cycle cannot return to it later.
                assert forward(action[p]).isdisjoint(cycle)
    rigid = {s for s, action in enumerate(actions) if any(action[p] in cycle for p in cycle)}
    # Directly identify a finite local signature for each of these scalar fibers.
    period = "caab"
    ids = {letter: m.ids[a] for a, letter in enumerate(ALPHABET)}
    short_signatures, endpoint_signatures = {}, {}
    cutoff = 12
    for phase in range(4):
        value = 0
        spelling = ""
        visited = set()
        while (value, len(spelling) % 4, len(spelling) >= cutoff) not in visited or len(spelling) < cutoff:
            visited.add((value, len(spelling) % 4, len(spelling) >= cutoff))
            if len(spelling) < cutoff:
                assert short_signatures.setdefault(spelling, value) == value
            else:
                key = spelling[:4], spelling[-4:]
                assert endpoint_signatures.setdefault(key, value) == value
            next_letter = period[(phase+len(spelling)) % 4]
            value = m.product(value, ids[next_letter])
            spelling += next_letter
    assert set(short_signatures.values()) | set(endpoint_signatures.values()) == rigid
    x, y = d["terms"]["X"], d["terms"]["Y"]
    assert actions[x][0] == 0 and actions[y][1] == 2
    report = dict(size=len(actions), degree=degree, pair=[x, y], work_size=len(work),
        component_sizes=list(map(len, (c0, c1, c2))), transient=sorted(transit), q_tail=sorted(tail),
        maximal_gates_in_transient=3, normalized_padding=budget,
        path_guard_products=[n for _, n in guards], local_sources=len(liveness), local_targets=len(crossings),
        local_pairs=len(liveness)*len(crossings), common_literal_contexts=len(globalized),
        without_literal_context=len(liveness)*len(crossings)-len(globalized),
        original_profile_states=len(signatures), distinct_profiles=len(images),
        shared_profile_pairs=len(common), incompatible_pairs_with_shared_profile=0,
        rigid_scalar_fibers=len(rigid), rigid_short_length_cutoff=cutoff,
        short_fragment_signatures=len(short_signatures), long_endpoint_signatures=len(endpoint_signatures))
    (OUT / "geometry.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()

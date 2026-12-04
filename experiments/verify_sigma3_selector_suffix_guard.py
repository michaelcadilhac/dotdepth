"""Verify the first-q suffix guard on both late M347 selectors."""
import json
import pickle

from verify_sigma3_selector_first_gap import OUT, reach


def first_q(state, letter):
    # 0 before q, 1/2/3 are the (ab)* DFA, and 4/5/6 are completed outcomes.
    if state == 0:
        return 1 if letter == 7 else 0
    if state in (1, 2, 3):
        if letter < 6:
            if (state, letter) == (1, 0):
                return 2
            if (state, letter) == (2, 1):
                return 1
            return 3
        if letter == 9:
            return 4 if state == 1 else 5
        return 6
    return state


def terminals(generators, starts, end):
    pairs = [(point, 0) for point in starts]
    seen = set(pairs)
    for point, state in pairs:
        for letter, action in enumerate(generators):
            target = action[point]
            if target < 0:
                continue
            pair = target, first_q(state, letter)
            if pair not in seen:
                seen.add(pair)
                pairs.append(pair)
    return sorted(state for point, state in seen if point == end), len(seen)


def verify(folder):
    data = pickle.loads((folder / "input.pkl").read_bytes())
    generators = data["generators"]
    degree = len(generators[0])
    edges = [{action[s] for action in generators if action[s] >= 0} for s in range(degree)]
    reverse = [{s for s in range(degree) if t in edges[s]} for t in range(degree)]
    c0, c1, c2 = [reach(s, edges) & reach(s, reverse) for s in (0, 1, 2)]
    transient = (reach(1, edges) & reach(2, reverse)) - c1 - c2
    q_workspace = reach(generators[7][4], edges) & transient
    before_q = transient - q_workspace
    assert q_workspace == {23, 24}
    live_states, live_product = terminals(generators, c0, 0)
    before_states, before_product = terminals(generators, before_q, 2)
    assert set(live_states) == {0, 5} and set(before_states) == {4}
    # At both exceptional states an actual single word can complete both paths.
    overlap = {}
    for state in sorted(q_workspace):
        for action, word in zip(data["elements"], data["words"], strict=True):
            if action[state] == 2 and any(action[s] == 0 for s in c0):
                overlap[state] = "".join(data["original_alphabet"][j] for j in word)
                break
    assert overlap == {23: "o", 24: "bo"}
    return dict(size=len(data["elements"]), guarded_states=sorted(before_q),
                exceptional_states=sorted(q_workspace), exceptional_witnesses=overlap,
                source_suffix_statuses=live_states, target_suffix_statuses=before_states,
                source_product_states=live_product, target_product_states=before_product)


if __name__ == "__main__":
    reports = [verify(OUT), verify(OUT / "conditional")]
    output = OUT / "both-suffix-guards.json"
    output.write_text(json.dumps(reports, indent=2) + "\n")
    print(json.dumps(reports))

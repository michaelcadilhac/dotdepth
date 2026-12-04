"""Screen a proposed Σ₃ graph for a genuinely missing, two-sided stabilized target."""
from collections import defaultdict


def linked_defects(table, graph, base_ratings, upper=None):
    """Return one joint base point and two stabilizers per unresolved pair."""
    rows = defaultdict(set)
    for source, target in graph:
        rows[source].add(target)
    idempotents = {s for s, row in enumerate(table) if row[s] == s}
    defects = {}
    for target, content, members in base_ratings:
        local_idempotents = idempotents.intersection(members)
        left = {f for f in local_idempotents if table[f][target] == target}
        right = {g for g in local_idempotents if table[target][g] == target}
        if not left or not right:
            continue
        for source in local_idempotents:
            pair = source, target
            if target in rows[source] or (upper is not None and pair not in upper):
                continue
            possible_left = left & rows[source]
            possible_right = right & rows[source]
            if possible_left and possible_right:
                defects.setdefault(pair, (content, min(possible_left), min(possible_right)))
    return defects

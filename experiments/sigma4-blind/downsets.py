"""Exact inclusion of the regular scattered-subword downsets of omega terms."""

from collections import deque


class ResourceExhausted(Exception):
    """A bounded operation did not finish."""


def _automaton(nodes, support, root, state_limit):
    # Expand products into successive factors, leaving each omega as one loop.
    outgoing = [{}]
    epsilon = []
    stack = [root]
    while stack:
        node_id = stack.pop()
        if not support[node_id]:
            continue
        node = nodes[node_id]
        match node.kind:
            case "mul":
                stack.extend(reversed(node.args))
                continue
            case "letter":
                outgoing[-1][node.letter] = 1 << len(outgoing)
            case "omega":
                for letter in support[node_id]:
                    outgoing[-1][letter] = 1 << (len(outgoing) - 1)
        epsilon.append(1 << len(outgoing))
        outgoing.append({})
        if len(outgoing) > state_limit:
            raise ResourceExhausted("downset NFA state limit")
    epsilon.append(0)
    accepting = 1 << (len(outgoing) - 1)

    def closure(states):
        result = states
        while states:
            bit = states & -states
            states ^= bit
            additional = epsilon[bit.bit_length() - 1] & ~result
            result |= additional
            states |= additional
        return result

    def step(states, letter):
        result = 0
        while states:
            bit = states & -states
            states ^= bit
            result |= outgoing[bit.bit_length() - 1].get(letter, 0)
        return closure(result)

    return closure(1), accepting, step


def included(nodes, support, source, target, state_limit=4096, pair_limit=65536):
    if source == target or not support[source]:
        return True
    if support[source] - support[target]:
        return False
    lstart, lfinal, lstep = _automaton(nodes, support, source, state_limit)
    rstart, rfinal, rstep = _automaton(nodes, support, target, state_limit)
    start = (lstart, rstart)
    seen = {start}
    queue = deque([start])
    alphabet = support[source]
    while queue:
        left, right = queue.popleft()
        if left & lfinal and not (right & rfinal):
            return False
        for letter in alphabet:
            next_left = lstep(left, letter)
            if not next_left:
                continue
            pair = (next_left, rstep(right, letter))
            if pair not in seen:
                seen.add(pair)
                if len(seen) > pair_limit:
                    raise ResourceExhausted("downset product state limit")
                queue.append(pair)
    return True

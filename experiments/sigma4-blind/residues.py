"""Exact phase profiles used by period synthesis."""


def phase_profile(graph, root, modulus):
    profiles = []
    for node in graph.nodes[:root + 1]:
        occupied = [set() for _ in range(modulus)]
        match node.kind:
            case "one":
                length = 0
            case "letter":
                length = 1 % modulus
                occupied[0].add(node.letter)
            case "mul":
                left, right = node.args
                left_len, left_slots = profiles[left]
                right_len, right_slots = profiles[right]
                length = (left_len + right_len) % modulus
                for phase, letters in enumerate(left_slots):
                    occupied[phase].update(letters)
                for phase, letters in enumerate(right_slots):
                    occupied[(phase + left_len) % modulus].update(letters)
            case "omega":
                length = 0
                delta, slots = profiles[node.args[0]]
                offset = 0
                while True:
                    for phase, letters in enumerate(slots):
                        occupied[(phase + offset) % modulus].update(letters)
                    offset = (offset + delta) % modulus
                    if offset == 0:
                        break
        profiles.append((length, tuple(map(frozenset, occupied))))
    return profiles[root]


def period_options(profile, letters, replacements):
    length, occupied = profile
    if length:
        return ()
    return tuple(
        tuple(target for target in letters if all((letter, target) in replacements for letter in seen))
        for seen in occupied
    )

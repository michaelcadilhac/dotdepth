"""Build a two-block Boolean Sigma_2 profile from two named comparisons."""

from collections import defaultdict
from itertools import permutations

from finite_terms import _compose
from proof_replay import Proof


def _sandwich(frame, middle):
    return _compose(_compose(frame, middle), frame)


def _columns(search, shared, first, second):
    if shared == "target":
        return first, second
    u0 = search.checker.judgments[first].right
    u1 = search.checker.judgments[second].right
    r0 = search.add(Proof("refl", (u0,), level=2))
    r1 = search.add(Proof("refl", (u1,), level=2))
    return search.add(Proof("product", (first, r1))), search.add(Proof("product", (r0, second)))


def _release(search, shared, first, second, marker, prefix):
    small, large = _columns(search, shared, first, second)
    # Both columns have the very same named upper H by construction.
    # EL1E <= E <= EL0E, where E = H^omega.
    back = search.add(Proof("sandwich_return", (large,)))
    weakened = search.add(Proof("weaken", (small,), level=1))
    forward = search.add(Proof("sandwich", (weakened,)))
    comparison = search.add(Proof("trans", (back, forward)))
    lower = search.add(Proof("sandwich", (comparison,)))
    reflection = search.add(Proof("refl", (search.pool.letter(marker),), level=3))
    args = (reflection, lower) if prefix else (lower, reflection)
    return search.add(Proof("sandwich", (search.add(Proof("product", args)),)))


def profile_forks(search):
    """One bounded scratch pass. Restrictions affect synthesis only."""
    cap = search.limits.fork_trials
    release_cap = search.limits.fork_releases
    if cap == 0 or release_cap == 0:
        return
    by_source, by_target = defaultdict(list), defaultdict(list)
    for index, claim in enumerate(search.checker.judgments):
        if claim.level == 2 and search.action(claim.left) != search.action(claim.right):
            by_source[claim.left].append(index)
            by_target[claim.right].append(index)
    trials = releases = 0
    known = {i for i, c in enumerate(search.checker.judgments) if c.level == 4}
    for shared, groups in (("source", by_source), ("target", by_target)):
        for members in groups.values():
            for first, second in permutations(members, 2):
                search.budget()
                if trials == cap:
                    search.stats["fork_trial_cap_reached"] = 1
                    return
                trials += 1
                search.stats["fork_" + shared + "_trials"] += 1
                left, right = search.checker.judgments[first], search.checker.judgments[second]
                l0, h0 = search.action(left.left), search.action(left.right)
                l1, h1 = search.action(right.left), search.action(right.right)
                if shared == "source":
                    frame = search.omega_action(_compose(h0, h1))
                    l0, l1 = _compose(l0, h1), _compose(h0, l1)
                else:
                    frame = search.omega_action(h0)
                a, b = _sandwich(frame, l0), _sandwich(frame, l1)
                if a == b:
                    continue
                search.stats["fork_distinct_profile_actions"] += 1
                g = search.omega_action(a)
                d = _sandwich(g, b)
                if g == d:
                    continue
                search.stats["fork_distinct_level_3_actions"] += 1
                for marker, action in search.morphism.images.items():
                    for prefix in (True, False):
                        search.budget()
                        before, after = ((_compose(action, g), _compose(action, d)) if prefix
                                         else (_compose(g, action), _compose(d, action)))
                        root = search.omega_action(after)
                        target = _sandwich(root, before)
                        if root == target:
                            continue
                        proof = _release(search, shared, first, second, marker, prefix)
                        claim = search.checker.judgments[proof]
                        if (search.action(claim.left), search.action(claim.right)) != (root, target):
                            raise RuntimeError("fork scratch calculation disagrees with its named proof")
                        if proof in known:
                            continue
                        known.add(proof)
                        releases += 1
                        search.stats["fork_released_level_4"] += 1
                        if search.check_root(proof):
                            return
                        if releases == release_cap:
                            search.stats["fork_release_cap_reached"] = 1
                            return
    search.completed.append("profile_forks")

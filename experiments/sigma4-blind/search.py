"""Run the bounded raw, period and paired-transition queues on a blind query."""

import argparse
import json
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from itertools import product
from math import isfinite
from pathlib import Path
from resource import RUSAGE_SELF, getrusage

from certificate_io import to_jsonable
from downsets import ResourceExhausted
from finite_input import load_query
from finite_terms import TermNode, _compose, _omega
from proof_replay import AlignmentPath, Certificate, Checker, Period, Proof, TermPool, Tokens, verify
from profile_forks import profile_forks
from residues import period_options, phase_profile


@dataclass(frozen=True)
class Limits:
    word_length: int = 2
    local_constructors: int = 2
    period_length: int = 4
    term_limit: int = 150_000
    proof_limit: int = 60_000
    time_seconds: float = 25.0
    memory_mb: int = 200
    arm_prefix_length: int = 1
    arm_suffix_length: int = 0
    arm_trials_per_level: int = 40_000
    arm_proofs_per_level: int = 512
    fork_trials: int = 0
    fork_releases: int = 128
    unabsorbed_trials: int = 0


def _local_terms(alphabet, constructors, budget=None):
    pool = TermPool()
    pool.one()
    sizes = [tuple(pool.letter(letter) for letter in alphabet)]
    for size in range(1, constructors + 1):
        layer = []
        for term in sizes[size - 1]:
            if budget is not None:
                budget(len(pool.nodes))
            layer.append(pool.omega(term))
        for split in range(size):
            for left, right in product(sizes[split], sizes[size - split - 1]):
                if budget is not None:
                    budget(len(pool.nodes))
                layer.append(pool.mul(left, right))
        sizes.append(tuple(layer))
    return pool.graph()


def _dependencies(proof):
    if proof.rule in ("refl", "power_shift", "scattered"):
        return ()
    if proof.rule == "period":
        return tuple(parent for _, _, parent in proof.data.tokens.replacements)
    if proof.rule == "align_path":
        data = proof.data
        return (
            *(parent for _, _, parent in data.tokens.replacements),
            data.to_projection,
            data.from_projection,
        )
    return proof.args


def _compact(alphabet, pool, proofs, judgments, root):
    needed = set()
    todo = [root]
    while todo:
        index = todo.pop()
        if index not in needed:
            needed.add(index)
            todo.extend(_dependencies(proofs[index]))
    order = sorted(needed)
    proof_map = {index: i for i, index in enumerate(order)}
    raw = set()
    todo = []
    for index in order:
        proof = proofs[index]
        conclusion = judgments[index]
        todo.extend((conclusion.left, conclusion.right))
        if proof.rule in ("refl", "power_shift"):
            todo.append(proof.args[0])
        if proof.rule == "scattered":
            todo.extend(proof.args)
        if proof.rule == "substitution":
            todo.extend(proof.data)
        if proof.rule in ("period", "align_path"):
            todo.extend(proof.data.tokens.images)
        if proof.rule == "align_path":
            todo.extend((proof.data.tracked, proof.data.frame))
    while todo:
        node = todo.pop()
        if node not in raw:
            raw.add(node)
            todo.extend(pool.nodes[node].args)
    terms = TermPool()
    term_map = {}
    for index in sorted(raw):
        node = pool.nodes[index]
        term_map[index] = terms.intern(replace(node, args=tuple(term_map[x] for x in node.args)))

    compacted = []
    for index in order:
        proof = proofs[index]
        args, data = proof.args, proof.data
        if proof.rule == "refl":
            args = (term_map[args[0]],)
        elif proof.rule == "power_shift":
            args = (term_map[args[0]], args[1])
        elif proof.rule == "scattered":
            args = tuple(term_map[x] for x in args)
        else:
            args = tuple(proof_map[x] for x in args)
        if proof.rule == "substitution":
            data = tuple(term_map[x] for x in data)
        if proof.rule in ("period", "align_path"):
            tokens = data.tokens
            tokens = replace(
                tokens,
                images=tuple(term_map[x] for x in tokens.images),
                replacements=tuple((i, j, proof_map[parent]) for i, j, parent in tokens.replacements),
            )
            data = replace(data, tokens=tokens)
        if proof.rule == "align_path":
            data = replace(
                data, tracked=term_map[data.tracked], frame=term_map[data.frame],
                to_projection=proof_map[data.to_projection], from_projection=proof_map[data.from_projection],
            )
        compacted.append(replace(proof, args=args, data=data))
    return Certificate(alphabet, terms.graph(), tuple(compacted), proof_map[root], "blind-staged-v1")


class Search:
    def __init__(self, morphism, query, limits, *, upper_arms=True):
        self.morphism = morphism
        self.query = query
        self.limits = limits
        self.alphabet = tuple(morphism.images)
        self.pool = TermPool()
        self.checker = Checker(self.alphabet, self.pool)
        self.proofs = []
        self.index = {}
        self.actions = []
        self.omega_cache = {}
        self.matching_contexts = {}
        self.source_contexts = {}
        self.upper_arms = upper_arms
        self.arms_by_source = defaultdict(dict)
        self.stats = Counter({f"distinct_action_judgments_level_{j}": 0 for j in (2, 3, 4)})
        self.start = time.monotonic()
        self.completed = []
        self.root = None
        self.contexts = ()

    def budget(self, local_terms=0):
        if time.monotonic() - self.start > self.limits.time_seconds:
            raise ResourceExhausted("time limit")
        if len(self.pool.nodes) + local_terms >= self.limits.term_limit:
            raise ResourceExhausted("term limit")
        if len(self.proofs) >= self.limits.proof_limit:
            raise ResourceExhausted("checked proof limit")
        if getrusage(RUSAGE_SELF).ru_maxrss >= self.limits.memory_mb * 1024:
            raise ResourceExhausted("memory limit")

    def action(self, term):
        while len(self.actions) <= term:
            node = self.pool.nodes[len(self.actions)]
            match node.kind:
                case "one":
                    value = self.morphism.identity
                case "letter":
                    value = self.morphism.images[node.letter]
                case "mul":
                    left, right = node.args
                    value = _compose(self.actions[left], self.actions[right])
                case "omega":
                    value = self.omega_action(self.actions[node.args[0]])
            self.actions.append(value)
        return self.actions[term]

    def omega_action(self, action):
        if action not in self.omega_cache:
            self.omega_cache[action] = _omega(action)
        return self.omega_cache[action]

    def add(self, proof):
        self.budget()
        judgment = self.checker.derive(proof)
        if judgment in self.index:
            return self.index[judgment]
        index = len(self.proofs)
        self.index[judgment] = index
        self.proofs.append(proof)
        self.checker.judgments.append(judgment)
        self.stats["proofs_" + proof.rule] += 1
        if judgment.level >= 2 and self.action(judgment.left) != self.action(judgment.right):
            self.stats[f"distinct_action_judgments_level_{judgment.level}"] += 1
        return index

    def _matches(self, left, right):
        return left == self.query.source and right == self.query.target

    def check_root(self, proof):
        claim = self.checker.judgments[proof]
        left, right = self.action(claim.left), self.action(claim.right)
        if self._matches(left, right):
            self.root = proof
            return True
        context = self._matching_context(left, right)
        if context is None:
            return False
        pre, post = context
        if self.pool.nodes[pre].kind != "one":
            reflection = self.add(Proof("refl", (pre,), level=4))
            proof = self.add(Proof("product", (reflection, proof)))
        if self.pool.nodes[post].kind != "one":
            reflection = self.add(Proof("refl", (post,), level=4))
            proof = self.add(Proof("product", (proof, reflection)))
        self.root = proof
        return True

    def raw_queue(self):
        one = self.pool.one()
        words = [one]
        for length in range(1, self.limits.word_length + 1):
            for word in product(self.alphabet, repeat=length):
                self.budget()
                words.append(self.pool.nonempty_word(word))
        by_action = {}
        for term in words:
            by_action.setdefault(self.action(term), term)
        self.contexts = tuple(by_action.values())
        parameters = words + [self.pool.omega(term) for term in words[1:]]
        for term in parameters:
            for direction in (0, 1):
                self.add(Proof("power_shift", (term, direction), level=2))
                proof = self.add(Proof("power_shift", (term, direction), level=4))
                if self.check_root(proof):
                    return
        for left, right in product(parameters, repeat=2):
            self.budget()
            self.stats["scattered_tests"] += 1
            try:
                proof = self.add(Proof("scattered", (left, right)))
            except ValueError:
                if self.checker.downsets.get((left, right)) is not False:
                    raise
                continue
            for _ in range(3):
                proof = self.add(Proof("sandwich", (proof,)))
            if self.check_root(proof):
                return
        self.completed.append("raw")

    def replacement_seeds(self):
        return tuple(
            (proof, claim) for proof, claim in enumerate(self.checker.judgments)
            if claim.level == 2 and claim.left != claim.right
        )

    def context_lifts(self):
        """Release strict intermediate judgments with finite common prefixes/suffixes."""
        limit = self.limits
        if not (limit.arm_prefix_length or limit.arm_suffix_length):
            return
        if not limit.arm_trials_per_level or not limit.arm_proofs_per_level:
            return

        # Enumerate by total context length to give the shortest contexts first.
        # Recreate the lazy iterator for each length split; trial limits also
        # bound work when the user requests long words on a large alphabet.
        def contexts():
            for total in range(1, limit.arm_prefix_length + limit.arm_suffix_length + 1):
                first = max(0, total - limit.arm_suffix_length)
                last = min(total, limit.arm_prefix_length)
                for n in range(first, last + 1):
                    for pre in product(self.alphabet, repeat=n):
                        pre_action = self.morphism.word(pre)
                        for post in product(self.alphabet, repeat=total - n):
                            yield pre, pre_action, post, self.morphism.word(post)

        for level in (2, 3):
            prefix = f"context_level_{level + 1}_"
            seeds = [(i, self.action(claim.left), self.action(claim.right))
                     for i, claim in enumerate(self.checker.judgments)
                     if claim.level == level and self.action(claim.left) != self.action(claim.right)]
            self.stats[prefix + "seed_judgments"] = len(seeds)
            if not seeds:
                continue
            exhausted = False
            for pre, pre_action, post, post_action in contexts():
                for parent, left_action, right_action in seeds:
                    self.budget()
                    if self.stats[prefix + "trials"] >= limit.arm_trials_per_level:
                        self.stats[prefix + "trial_cap_reached"] = 1
                        exhausted = True
                        break
                    self.stats[prefix + "trials"] += 1
                    left = _compose(_compose(pre_action, left_action), post_action)
                    right = _compose(_compose(pre_action, right_action), post_action)
                    frame = self.omega_action(right)
                    target = _compose(_compose(frame, left), frame)
                    if frame == target:
                        continue
                    proof = parent
                    if pre:
                        reflection = self.add(Proof("refl", (self.pool.nonempty_word(pre),), level=level))
                        proof = self.add(Proof("product", (reflection, proof)))
                    if post:
                        reflection = self.add(Proof("refl", (self.pool.nonempty_word(post),), level=level))
                        proof = self.add(Proof("product", (proof, reflection)))
                    previous = len(self.proofs)
                    proof = self.add(Proof("sandwich", (proof,)))
                    if len(self.proofs) == previous:
                        continue
                    self.stats[prefix + "released"] += 1
                    if level == 3 and self.check_root(proof):
                        return
                    if self.stats[prefix + "released"] >= limit.arm_proofs_per_level:
                        self.stats[prefix + "proof_cap_reached"] = 1
                        exhausted = True
                        break
                if exhausted:
                    break
        self.completed.append("bounded_context_lifts")

    def index_upper_arms(self):
        """Terminal one-step joins may share a target action at one exact source."""
        for proof, claim in enumerate(self.checker.judgments):
            if claim.level == 4 and self.action(claim.left) != self.action(claim.right):
                self.arms_by_source[claim.left].setdefault(self.action(claim.right), proof)
        self.stats["indexed_arm_sources"] = len(self.arms_by_source)
        self.stats["indexed_arm_actions"] = sum(map(len, self.arms_by_source.values()))

    def unabsorbed_join(self):
        """Use w ≤₃ u and two upper arms at that exact u, with the actual middle w."""
        if not self.limits.unabsorbed_trials:
            return
        predecessors = defaultdict(dict)
        for lower, claim in enumerate(self.checker.judgments):
            if claim.level == 3 and claim.right in self.arms_by_source:
                predecessors[claim.right].setdefault(self.action(claim.left), lower)
        self.stats["unabsorbed_common_sources"] = len(predecessors)
        self.stats["unabsorbed_predecessor_actions"] = sum(map(len, predecessors.values()))
        for source, lowers in predecessors.items():
            e = self.omega_action(self.action(source))
            flanks = {e: None}
            for upper, proof in self.arms_by_source[source].items():
                flanks.setdefault(self.omega_action(upper), proof)
            if len(flanks) < 2:
                continue
            self.stats["unabsorbed_distinct_power_sources"] += 1
            contexts = self._source_contexts(e)
            if not contexts:
                continue
            for middle, lower in lowers.items():
                for (a, left), (b, right) in product(flanks.items(), repeat=2):
                    if left is None and right is None:
                        continue
                    self.budget()
                    if self.stats["unabsorbed_trials"] >= self.limits.unabsorbed_trials:
                        self.stats["unabsorbed_trial_cap_reached"] = 1
                        return
                    self.stats["unabsorbed_trials"] += 1
                    target = _compose(_compose(a, middle), b)
                    if target == _compose(a, b):
                        continue  # The same scalar conclusion is the product of the two powered arms.
                    self.stats["unabsorbed_changed_targets"] += 1
                    if not any(_compose(_compose(pre, target), post) == self.query.target
                               for pre, post in contexts):
                        continue
                    seed = self.add(Proof("sandwich", (lower,)))
                    base = self.checker.judgments[seed].left
                    mid = self.checker.judgments[lower].left
                    def power_arm(proof):
                        if proof is None:
                            return self.add(Proof("refl", (base,), level=4))
                        return self.add(Proof("power", (proof,)))
                    a_proof, b_proof = map(power_arm, (left, right))
                    stay = self.add(Proof("refl", (mid,), level=4))
                    part = self.add(Proof("product", (a_proof, stay)))
                    both = self.add(Proof("product", (part, b_proof)))
                    root = self.add(Proof("trans", (seed, both)))
                    if not self.check_root(root):
                        raise RuntimeError("unabsorbed join disagrees with its scratch endpoint actions")
                    self.stats["unabsorbed_matches"] += 1
                    return
        self.completed.append("unabsorbed_join")

    def scratch_projection(self, graph, images):
        """Project to full actions and resolve already interned terms, without interning."""
        actions, existing = [], []
        for node in graph.nodes:
            if node.kind == "letter":
                term = images[node.letter]
                action = self.action(term)
            elif node.kind == "one":
                term = self.pool.indices.get(node)
                action = self.morphism.identity
            else:
                children = tuple(existing[ref] for ref in node.args)
                term = self.pool.indices.get(TermNode(node.kind, children)) if None not in children else None
                if node.kind == "omega":
                    action = self.omega_action(actions[node.args[0]])
                else:
                    left, right = node.args
                    action = _compose(actions[left], actions[right])
            actions.append(action)
            existing.append(term)
        return actions, existing

    def _source_contexts(self, action):
        if action not in self.source_contexts:
            matches = []
            for pre in self.contexts:
                self.budget()
                prefix = _compose(self.action(pre), action)
                for post in self.contexts:
                    if _compose(prefix, self.action(post)) == self.query.source:
                        matches.append((self.action(pre), self.action(post)))
            self.source_contexts[action] = matches
        return self.source_contexts[action]

    def match_arms(self, z, middle_action, middle_id):
        """Return two proof references (None means reflexivity) for a matching root."""
        padded = _compose(_compose(z, middle_action), z)
        base = self.omega_action(padded)
        if self._possibly_matches(base, base):
            return None, None
        arms = self.arms_by_source.get(middle_id)
        if not arms:
            return None
        contexts = self._source_contexts(base)
        if not contexts:
            return None
        choices = {base: None}
        for upper, proof in arms.items():
            flank = self.omega_action(_compose(_compose(z, upper), z))
            choices.setdefault(flank, proof)
        if len(choices) == 1:
            return None
        self.stats["arm_joins_with_distinct_flanks"] += 1
        for pre, post in contexts:
            for left, left_proof in choices.items():
                self.budget()
                prefix = _compose(_compose(pre, left), z)
                for right, right_proof in choices.items():
                    self.stats["arm_target_action_tests"] += 1
                    if _compose(_compose(prefix, right), post) == self.query.target:
                        return left_proof, right_proof
        return None

    def finish_alignment(self, lower, arms):
        root = self.add(Proof("sandwich", (lower,)))
        if arms != (None, None):
            z = self.checker.judgments[lower].left
            base = self.checker.judgments[root].left
            flank = self.add(Proof("refl", (z,), level=4))

            def transport(proof):
                if proof is None:
                    return self.add(Proof("refl", (base,), level=4))
                padded = self.add(Proof("product", (flank, proof)))
                padded = self.add(Proof("product", (padded, flank)))
                return self.add(Proof("power", (padded,)))

            left, right = map(transport, arms)
            left_middle = self.add(Proof("product", (left, flank)))
            upper = self.add(Proof("product", (left_middle, right)))
            root = self.add(Proof("trans", (root, upper)))
            self.stats["nontrivial_arm_matches"] += 1
        if not self.check_root(root):
            raise RuntimeError("named-arm replay disagrees with the scratch endpoint match")

    def period_queue(self, seeds):
        tokens = ("i", "j")
        graph = _local_terms(tokens, self.limits.local_constructors, self.budget)
        supports = graph.support()
        replacements = {(tokens[0], tokens[0]), (tokens[1], tokens[1]), tokens}
        for k in range(1, self.limits.period_length + 1):
            periods_by_middle = tuple(
                period_options(phase_profile(graph, middle, k), tokens, replacements)
                for middle in range(len(graph.nodes))
            )
            for parent, claim in seeds:
                self.stats["period_substitutions"] += 1
                scope = Tokens(tokens, (claim.left, claim.right), ((tokens[0], tokens[1], parent),))
                images = dict(zip(tokens, scope.images))
                middle_actions, middle_ids = self.scratch_projection(graph, images)
                frame_actions = {}
                for middle, options in enumerate(periods_by_middle):
                    self.budget()
                    self.stats["tracked_period_terms"] += 1
                    self.stats["periods_before_masks"] += len(tokens) ** k
                    if not options:
                        continue
                    for period in product(*options):
                        self.stats["periods_after_masks"] += 1
                        if period not in frame_actions:
                            frame_action = self.morphism.identity
                            for token in period:
                                frame_action = _compose(frame_action, self.action(images[token]))
                            frame_support = frozenset().union(*(self.pool.support[images[token]] for token in period))
                            frame_actions[period] = self.omega_action(frame_action), frame_support
                        z_action, frame_support = frame_actions[period]
                        if any(self.pool.support[images[token]] - frame_support for token in supports[middle]):
                            continue
                        self.stats["periods_after_support"] += 1
                        arms = self.match_arms(z_action, middle_actions[middle], middle_ids[middle])
                        if arms is None:
                            continue
                        proof = self.add(Proof("period", data=Period(scope, period, graph, middle)))
                        self.finish_alignment(proof, arms)
                        return
            self.stats["largest_completed_period"] = k
        self.completed.append("period")

    def _possibly_matches(self, left, right):
        if self._matches(left, right):
            return True
        return self._matching_context(left, right) is not None

    def _matching_context(self, left, right):
        if left == right and self.query.source != self.query.target:
            return None
        key = (left, right)
        if key not in self.matching_contexts:
            match = None
            for pre in self.contexts:
                self.budget()
                pre_action = self.action(pre)
                prefixed_left = _compose(pre_action, left)
                prefixed_right = _compose(pre_action, right)
                for post in self.contexts:
                    post_action = self.action(post)
                    if self._matches(
                        _compose(prefixed_left, post_action), _compose(prefixed_right, post_action)
                    ):
                        match = (pre, post)
                        break
                if match is not None:
                    break
            self.matching_contexts[key] = match
        return self.matching_contexts[key]

    def path_queue(self, seeds):
        graph = _local_terms(("same_i", "same_j", "forward"), self.limits.local_constructors, self.budget)
        transitions = (("same_i", "i", "i"), ("same_j", "j", "j"), ("forward", "i", "j"))
        for parent, claim in seeds:
            images = {"i": claim.left, "j": claim.right}
            left = {edge: images[i] for edge, i, _ in transitions}
            right = {edge: images[j] for edge, _, j in transitions}
            scope = Tokens(("i", "j"), (claim.left, claim.right), (("i", "j", parent),))
            left_actions, left_ids = self.scratch_projection(graph, left)
            right_actions, _ = self.scratch_projection(graph, right)
            self.stats["path_substitutions"] += 1
            for path, node in enumerate(graph.nodes):
                self.budget()
                self.stats["tracked_path_terms"] += 1
                if node.kind != "omega":
                    continue
                arms = self.match_arms(right_actions[path], left_actions[path], left_ids[path])
                if arms is None:
                    continue
                tracked = self.pool.project(graph, left, path)
                frame = self.pool.project(graph, right, path)
                first = self.add(Proof("refl", (tracked,), level=2))
                second = self.add(Proof("refl", (frame,), level=2))
                data = AlignmentPath(scope, transitions, graph, path, tracked, frame, first, second)
                proof = self.add(Proof("align_path", data=data))
                self.finish_alignment(proof, arms)
                return
        self.completed.append("align_path")

    def run(self):
        stop = "declared bounds completed"
        try:
            self.raw_queue()
            if self.root is None and self.upper_arms:
                self.context_lifts()
                if self.root is None:
                    profile_forks(self)
            if self.root is None:
                seeds = self.replacement_seeds()
                if self.upper_arms:
                    self.index_upper_arms()
                    self.unabsorbed_join()
                self.stats["replacement_seeds"] = len(seeds)
                if self.root is None:
                    self.period_queue(seeds)
                if self.root is None:
                    self.path_queue(seeds)
        except ResourceExhausted as error:
            stop = str(error)
        result = {
            "status": "resource_exhausted",
            "reason": stop,
            "alignment_upper_arms": "indexed" if self.upper_arms else "reflexive",
            "limits": asdict(self.limits),
            "completed_queues": self.completed,
            "counters": dict(sorted(self.stats.items())),
            "terms": len(self.pool.nodes),
            "proofs": len(self.proofs),
            "elapsed_seconds": round(time.monotonic() - self.start, 3),
        }
        if self.root is not None:
            cert = _compact(self.alphabet, self.pool, self.proofs, self.checker.judgments, self.root)
            replay = verify(self.morphism, self.query, cert)
            if replay.status == "resource_exhausted":
                result["reason"] = f"certificate replay: {replay.reason}"
                return result
            if replay.status == "invalid":
                raise RuntimeError(f"generated candidate failed independent replay: {replay.reason}")
            result.update(status="verified_pair", certificate=cert)
            result["certificate_rules"] = dict(sorted(Counter(p.rule for p in cert.proofs).items()))
            result["certificate_terms"] = len(cert.terms.nodes)
            result.pop("reason")
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("--seconds", type=float, default=Limits.time_seconds)
    parser.add_argument("--word-length", type=int, default=Limits.word_length)
    parser.add_argument("--local-constructors", type=int, default=Limits.local_constructors)
    parser.add_argument("--period-length", type=int, default=Limits.period_length)
    parser.add_argument("--legacy-alignment", action="store_true",
                        help="use only reflexive upper arms in the alignment queues")
    parser.add_argument("--arm-prefix-length", type=int, default=Limits.arm_prefix_length)
    parser.add_argument("--arm-suffix-length", type=int, default=Limits.arm_suffix_length)
    parser.add_argument("--arm-trials-per-level", type=int, default=Limits.arm_trials_per_level)
    parser.add_argument("--arm-proofs-per-level", type=int, default=Limits.arm_proofs_per_level)
    parser.add_argument("--fork-trials", type=int, default=Limits.fork_trials,
                        help="named two-arm profile trials (zero disables the lane)")
    parser.add_argument("--fork-releases", type=int, default=Limits.fork_releases)
    parser.add_argument("--unabsorbed-trials", type=int, default=Limits.unabsorbed_trials,
                        help="matching lower-predecessor / powered upper-arm trials; zero disables")
    args = parser.parse_args()
    if min(args.word_length, args.local_constructors) < 0 or args.period_length < 1:
        parser.error("word and constructor bounds must be nonnegative; period length must be positive")
    if min(args.arm_prefix_length, args.arm_suffix_length,
           args.arm_trials_per_level, args.arm_proofs_per_level, args.fork_trials, args.fork_releases,
           args.unabsorbed_trials) < 0:
        parser.error("arm search bounds must be nonnegative")
    if not isfinite(args.seconds) or args.seconds < 0:
        parser.error("time bound must be finite and nonnegative")
    limits = Limits(
        time_seconds=args.seconds, word_length=args.word_length,
        local_constructors=args.local_constructors, period_length=args.period_length,
        arm_prefix_length=args.arm_prefix_length, arm_suffix_length=args.arm_suffix_length,
        arm_trials_per_level=args.arm_trials_per_level, arm_proofs_per_level=args.arm_proofs_per_level,
        fork_trials=args.fork_trials, fork_releases=args.fork_releases,
        unabsorbed_trials=args.unabsorbed_trials,
    )
    result = Search(*load_query(args.fixture), limits, upper_arms=not args.legacy_alignment).run()
    print(json.dumps(to_jsonable(result), indent=2))


if __name__ == "__main__":
    main()

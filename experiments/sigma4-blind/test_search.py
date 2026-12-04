import itertools
import json
import unittest
from dataclasses import replace

from certificate_io import parse_certificate, to_jsonable
from finite_input import OrderedQuery
from finite_terms import FiniteMorphism, _compose, _omega, phase_morphism_for_positions
from proof_replay import Period, Proof, TermPool, Tokens, verify
from residues import period_options, phase_profile
from search import Limits, Search, _compact, _local_terms


class SynthesisTests(unittest.TestCase):
    def test_unabsorbed_middle_with_supplied_named_premises(self):
        morphism = FiniteMorphism(4, {"x": (0, 0, 3, 2), "y": (1, 2, 1, 0)})
        query = OrderedQuery((2, 2, 2, 2), (1, 1, 1, 1))
        search = Search(morphism, query, Limits(unabsorbed_trials=16))
        search.contexts = (search.pool.one(),)
        x, y = search.pool.letter("x"), search.pool.letter("y")
        X, Y = search.pool.omega(x), search.pool.omega(y)
        # w=X(Yy) ≤₃ XY=u, while u ≤₄ (Xx)Y=v. Replacing w by u
        # would miss this endpoint. One independent flank remains reflexive.
        shift_y = search.add(Proof("power_shift", (y, 1), level=3))
        keep_x = search.add(Proof("refl", (X,), level=3))
        lower = search.add(Proof("product", (keep_x, shift_y)))
        shift_x = search.add(Proof("power_shift", (x, 0), level=4))
        keep_y = search.add(Proof("refl", (Y,), level=4))
        upper = search.add(Proof("product", (shift_x, keep_y)))
        lc, uc = (search.checker.judgments[k] for k in (lower, upper))
        self.assertEqual(lc.right, uc.left)
        self.assertNotEqual(search.action(lc.left), search.action(lc.right))
        a = _omega(search.action(uc.left))
        b = _omega(search.action(uc.right))
        self.assertNotEqual(_compose(a, b), query.target)
        search.index_upper_arms()
        search.unabsorbed_join()
        self.assertEqual(search.stats["unabsorbed_matches"], 1)
        cert = _compact(search.alphabet, search.pool, search.proofs, search.checker.judgments, search.root)
        self.assertEqual(verify(morphism, query, cert).status, "accepted")
        self.assertEqual(verify(morphism, OrderedQuery(query.target, query.source), cert).status, "invalid")

    def test_shared_fork_recovers_nested_event_pair(self):
        # First two observers detect c gaps missing a second-stage a/b defect:
        # emit adjacent equal raw letters, then adjacent equals of that output.
        # Last two observers record literal factors bbb and bbc.
        first = {"a": (0, 2, 4, 3, 0), "b": (0, 1, 1, 3, 2), "c": (1, 3, 3, 3, 3)}
        second = {"a": first["b"], "b": first["a"], "c": first["c"]}
        third = {"a": (0, 0, 0, 3), "b": (1, 2, 3, 3), "c": (0, 0, 0, 3)}
        fourth = {"a": (0, 0, 0, 3), "b": (1, 2, 2, 3), "c": (0, 0, 3, 3)}
        observers = ((0, first), (5, second), (10, third), (14, fourth))
        morphism = FiniteMorphism(18, {
            a: tuple(offset + state for offset, obs in observers for state in obs[a])
            for a in "abc"
        })
        source = (0, 3, 3, 3, 3, 5, 8, 8, 8, 8, 11, 11, 11, 13, 15, 15, 17, 17)
        target = (3,) + source[1:]
        query = OrderedQuery(source, target)
        limits = Limits(word_length=2, period_length=1, local_constructors=0, arm_suffix_length=1)
        self.assertEqual(Search(morphism, query, limits).run()["status"], "resource_exhausted")
        report = Search(morphism, query, replace(limits, fork_trials=1000)).run()
        self.assertEqual(report["status"], "verified_pair")
        self.assertGreater(report["counters"]["fork_distinct_profile_actions"], 0)
        self.assertIn("sandwich_return", report["certificate_rules"])
        cert = parse_certificate(json.loads(json.dumps(to_jsonable(report["certificate"]))))
        self.assertEqual(verify(morphism, query, cert).status, "accepted")
        self.assertEqual(verify(morphism, OrderedQuery(source, source), cert).status, "invalid")

    def test_residue_candidates_agree_with_independent_phase_dfa(self):
        letters = ("i", "j")
        replacements = {("i", "i"), ("j", "j"), ("i", "j")}
        graph = _local_terms(letters, 2)
        for size in range(1, 5):
            predicted = []
            for term in range(len(graph.nodes)):
                options = period_options(phase_profile(graph, term, size), letters, replacements)
                predicted.append(set(itertools.product(*options)) if options else set())
            for period in itertools.product(letters, repeat=size):
                allowed = tuple({i for i in letters if (i, j) in replacements} for j in period)
                guard = phase_morphism_for_positions(letters, allowed)
                for term, image in enumerate(guard.evaluate(graph)):
                    self.assertEqual(
                        period in predicted[term],
                        guard.phase_sandwich(period, image)[0] == 0,
                    )

    def test_search_certificate_survives_serialization(self):
        morphism = FiniteMorphism(3, {"a": (1, 2, 0)})
        query = OrderedQuery((0, 1, 2), (1, 2, 0))
        report = Search(morphism, query, Limits()).run()
        self.assertEqual(report["status"], "verified_pair")
        raw = json.loads(json.dumps(to_jsonable(report["certificate"])))
        certificate = parse_certificate(raw)
        self.assertEqual(verify(morphism, query, certificate).status, "accepted")

    def test_search_with_no_time_reports_exhaustion(self):
        morphism = FiniteMorphism(2, {"a": (1, 0)})
        query = OrderedQuery(morphism.identity, morphism.images["a"])
        report = Search(morphism, query, Limits(time_seconds=0)).run()
        self.assertEqual(report["status"], "resource_exhausted")
        self.assertEqual(report["reason"], "time limit")

    def test_named_arm_recovers_a_pair_missed_at_the_same_bounds(self):
        morphism = FiniteMorphism(4, {"a": (0, 1, 3, 3), "b": (2, 0, 0, 1)})
        query = OrderedQuery((0, 2, 2, 2), (2, 2, 2, 2))
        limits = Limits(word_length=2, period_length=2, local_constructors=1, arm_prefix_length=0)
        historical = Search(morphism, query, limits, upper_arms=False)
        historical.raw_queue()
        before = (len(historical.pool.nodes), len(historical.proofs))
        seeds = historical.replacement_seeds()
        historical.period_queue(seeds)
        historical.path_queue(seeds)
        self.assertEqual(historical.completed, ["raw", "period", "align_path"])
        self.assertIsNone(historical.root)
        self.assertEqual((len(historical.pool.nodes), len(historical.proofs)), before)

        report = Search(morphism, query, limits).run()
        self.assertEqual(report["status"], "verified_pair")
        self.assertEqual(report["counters"]["nontrivial_arm_matches"], 1)
        self.assertGreater(report["certificate_rules"]["power_shift"], 0)
        self.assertGreater(report["certificate_rules"]["trans"], 0)
        cert = parse_certificate(json.loads(json.dumps(to_jsonable(report["certificate"]))))
        self.assertEqual(verify(morphism, query, cert).status, "accepted")
        altered = OrderedQuery(query.source, (0, 2, 2, 2))
        self.assertEqual(verify(morphism, altered, cert).status, "invalid")

    def test_aperiodic_supplied_arm_preserves_its_exact_source(self):
        # Between d's, test for two consecutive c's enclosing an aa-free gap.
        morphism = FiniteMorphism(7, {
            "a": (0, 1, 3, 4, 4, 5, 6), "b": (0, 1, 2, 2, 4, 5, 6),
            "c": (0, 2, 5, 5, 2, 5, 6), "d": (1, 6, 6, 6, 6, 1, 6),
        })
        reachable = {morphism.identity}
        pending = [morphism.identity]
        while pending:
            current = pending.pop()
            for image in morphism.images.values():
                successor = _compose(current, image)
                if successor not in reachable:
                    reachable.add(successor)
                    pending.append(successor)
        self.assertEqual(len(reachable), 37)
        self.assertTrue(all(_compose(_omega(g), g) == _omega(g) for g in reachable))

        query = OrderedQuery((5, 6, 6, 6, 6, 5, 6), (6,) * 7)
        search = Search(morphism, query, Limits())
        search.contexts = (search.pool.one(),)
        a, ab = search.pool.letter("a"), search.pool.nonempty_word("ab")
        subword = search.add(Proof("scattered", (a, ab)))
        proof = search.add(Proof("sandwich", (subword,)))
        for level, marker in [(2, "c"), (3, "d")]:
            context = search.add(Proof("refl", (search.pool.letter(marker),), level=level))
            marked = search.add(Proof("product", (context, proof)))
            proof = search.add(Proof("sandwich", (marked,)))
        arm = search.checker.judgments[proof]
        self.assertEqual((search.action(arm.left), search.action(arm.right)), (query.source, query.target))
        search.index_upper_arms()
        alias = search.pool.mul(arm.left, search.pool.one())
        self.assertEqual(search.action(alias), search.action(arm.left))
        self.assertIsNone(search.match_arms(query.source, query.source, alias))

        local = TermPool()
        token = local.letter("i")
        scope = Tokens(("i",), (arm.left,))
        lower = search.add(Proof("period", data=Period(scope, ("i",), local.graph(), token)))
        arms = search.match_arms(query.source, query.source, arm.left)
        self.assertIsNotNone(arms)
        search.finish_alignment(lower, arms)
        cert = _compact(search.alphabet, search.pool, search.proofs, search.checker.judgments, search.root)
        self.assertEqual(verify(morphism, query, cert).status, "accepted")
        self.assertFalse(any(proof.rule == "power_shift" for proof in cert.proofs))

        # Now synthesize the aperiodic arm from the raw alphabet at fixed word bounds.
        limits = Limits(word_length=2, period_length=1, local_constructors=0)
        controls = Search(morphism, query, replace(limits, arm_prefix_length=0)).run()
        self.assertEqual(controls["status"], "resource_exhausted")
        self.assertEqual(controls["counters"]["distinct_action_judgments_level_4"], 0)
        generated = Search(morphism, query, limits).run()
        self.assertEqual(generated["status"], "verified_pair")
        self.assertGreater(generated["counters"]["context_level_3_released"], 0)
        self.assertGreater(generated["counters"]["context_level_4_released"], 0)
        self.assertNotIn("power_shift", generated["certificate_rules"])
        self.assertEqual(verify(morphism, query, generated["certificate"]).status, "accepted")

        # Per-stage exhaustion must leave the other bounded queues available.
        bounded = Search(morphism, query, replace(
            limits, arm_prefix_length=0, arm_suffix_length=2, arm_trials_per_level=1,
        )).run()
        self.assertEqual(bounded["counters"]["context_level_3_trials"], 1)
        self.assertEqual(bounded["counters"]["context_level_3_trial_cap_reached"], 1)
        self.assertIn("align_path", bounded["completed_queues"])


if __name__ == "__main__":
    unittest.main()

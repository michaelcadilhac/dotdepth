import itertools
import json
import math
import tempfile
import unittest
from pathlib import Path

from finite_input import OrderedQuery, load_query, replay_endpoints, replay_phase_guard
from finite_terms import FiniteMorphism, TermGraph, TermNode, phase_morphism


class FiniteReplayTests(unittest.TestCase):
    def test_load_blind_fixtures(self):
        fixtures = Path(__file__).with_name("fixtures")
        for name in ("query-01.json", "query-02.json", "query-03.json"):
            path = fixtures / name
            with self.subTest(name=name):
                morphism, query = load_query(path)
                original = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(morphism.degree, original["state_count"])
                self.assertEqual(query.source, tuple(original["query"]["source"]))
                self.assertEqual(query.target, tuple(original["query"]["target"]))
                first = original["generators"][0]
                letter_graph = TermGraph((TermNode("letter", letter=first["letter"]),))
                self.assertEqual(morphism.evaluate(letter_graph)[0], tuple(first["action"]))

    def test_load_partial_actions(self):
        raw = {
            "format": "transformation-generators",
            "composition": "left_to_right",
            "state_count": 2,
            "undefined": -1,
            "generators": [{"letter": "a", "action": [1, -1]}],
            "query": {"source": [1, -1], "target": [-1, -1]},
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.json"
            path.write_text(json.dumps(raw), encoding="utf-8")
            morphism, query = load_query(path)
        graph = TermGraph((
            TermNode("letter", letter="a"),
            TermNode("mul", (0, 0)),
        ))
        self.assertEqual(query.source, (1, 2, 2))
        self.assertEqual(query.target, (2, 2, 2))
        replay_endpoints(morphism, query, graph, 0, 1)
        with self.assertRaisesRegex(ValueError, "source term image"):
            replay_endpoints(morphism, query, graph, 1, 0)

    def test_noncommuting_products(self):
        morphism = FiniteMorphism(2, {"a": (1, 0), "b": (0, 0)})
        graph = TermGraph((
            TermNode("letter", letter="a"),
            TermNode("letter", letter="b"),
            TermNode("mul", (0, 1)),
            TermNode("mul", (1, 0)),
        ))
        replay_endpoints(morphism, OrderedQuery((0, 0), (1, 1)), graph, 2, 3)

    def test_omega_matches_factorial_power(self):
        graph = TermGraph((TermNode("letter", letter="a"), TermNode("omega", (0,))))
        for degree in range(1, 5):
            for action in itertools.product(range(degree), repeat=degree):
                morphism = FiniteMorphism(degree, {"a": action})
                expected = morphism.word(itertools.repeat("a", math.factorial(degree)))
                self.assertEqual(morphism.evaluate(graph)[1], expected)

    def test_phase_membership_and_support(self):
        alphabet = ("a", "b", "c")
        period = ("a", "b")
        allowed = (frozenset(("a", "b", "c")), frozenset(("b",)))
        graph = TermGraph((
            TermNode("one"),
            TermNode("letter", letter="a"),
            TermNode("letter", letter="b"),
            TermNode("letter", letter="c"),
            TermNode("mul", (2, 2)),
            TermNode("omega", (4,)),
            TermNode("mul", (1, 1)),
            TermNode("mul", (3, 2)),
        ))
        replay_phase_guard(alphabet, graph, period, 0, allowed)
        replay_phase_guard(alphabet, graph, period, 5, allowed)
        for root in (1, 6):
            with self.assertRaisesRegex(ValueError, "violates the phase guard"):
                replay_phase_guard(alphabet, graph, period, root, allowed)
        with self.assertRaisesRegex(ValueError, "outside the period support"):
            replay_phase_guard(alphabet, graph, period, 7, allowed)

    def test_template_replacements(self):
        morphism = phase_morphism(("a", "b"), ("a", "b"), {"a": ("a", "b")})
        self.assertEqual(morphism.word(("b", "b"))[0], 0)
        self.assertNotEqual(morphism.word(("b", "a"))[0], 0)
        self.assertNotEqual(morphism.word(("a",))[0], 0)

    def test_graph_rejects_self_reference(self):
        with self.assertRaisesRegex(ValueError, "references to earlier terms"):
            TermGraph((TermNode("omega", (0,)),))


if __name__ == "__main__":
    unittest.main()

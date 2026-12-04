"""Load an ordered transformation query and replay its finite obligations."""

import json
from dataclasses import dataclass
from pathlib import Path

from finite_terms import (
    FiniteMorphism,
    TermGraph,
    Transformation,
    phase_morphism_for_positions,
)


def _unique_keys(pairs: list[tuple[str, object]]) -> dict:
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate JSON key {key!r}")
        obj[key] = value
    return obj


def _object(value: object, keys: set[str], label: str) -> dict:
    if not isinstance(value, dict) or value.keys() != keys:
        raise ValueError(f"invalid {label} fields")
    return value


def _array(value: object, label: str) -> list:
    if not isinstance(value, list):
        raise ValueError(f"{label} must be an array")
    return value


@dataclass(frozen=True)
class OrderedQuery:
    source: Transformation
    target: Transformation


def load_query(path: Path) -> tuple[FiniteMorphism, OrderedQuery]:
    obj = _object(
        json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_keys),
        {"format", "composition", "state_count", "undefined", "generators", "query"},
        "presentation",
    )
    if obj["format"] != "transformation-generators" or obj["composition"] != "left_to_right":
        raise ValueError("expected left-to-right transformation generators")
    states = obj["state_count"]
    if type(states) is not int or states < 1:
        raise ValueError("state_count must be a positive integer")
    if type(obj["undefined"]) is not int or obj["undefined"] != -1:
        raise ValueError("the undefined state marker must be -1")

    actions = {}
    for value in _array(obj["generators"], "generators"):
        generator = _object(value, {"letter", "action"}, "generator")
        letter = generator["letter"]
        if not isinstance(letter, str) or not letter or letter in actions:
            raise ValueError(f"invalid or duplicated generator letter {letter!r}")
        actions[letter] = _array(generator["action"], f"{letter!r} action")
    endpoints = _object(obj["query"], {"source", "target"}, "ordered query")
    source = _array(endpoints["source"], "source endpoint")
    target = _array(endpoints["target"], "target endpoint")

    partial = any(-1 in image for image in (*actions.values(), source, target))
    degree = states + int(partial)

    def totalize(image: list, name: str) -> Transformation:
        if len(image) != states or any(
            type(point) is not int or not -1 <= point < states for point in image
        ):
            raise ValueError(f"invalid transformation for {name}")
        if partial:
            image = [states if point == -1 else point for point in image] + [states]
        return tuple(image)

    morphism = FiniteMorphism(
        degree, {letter: totalize(image, repr(letter)) for letter, image in actions.items()}
    )
    query = OrderedQuery(totalize(source, "source"), totalize(target, "target"))
    return morphism, query


def replay_endpoints(
    morphism: FiniteMorphism,
    query: OrderedQuery,
    graph: TermGraph,
    source: int,
    target: int,
) -> None:
    """Raise ValueError unless the supplied term roots have the ordered images."""
    if any(type(root) is not int or not 0 <= root < len(graph.nodes) for root in (source, target)):
        raise ValueError("invalid endpoint term root")
    try:
        values = morphism.evaluate(graph)
    except KeyError as error:
        raise ValueError(f"unknown term letter {error.args[0]!r}") from error
    if values[source] != query.source:
        raise ValueError("source term image differs from the query source")
    if values[target] != query.target:
        raise ValueError("target term image differs from the query target")


def replay_phase_guard(
    alphabet: tuple[str, ...],
    graph: TermGraph,
    period: tuple[str, ...],
    middle: int,
    allowed: tuple[frozenset[str], ...],
) -> None:
    """Check support inclusion and membership of P^omega v P^omega in K(P)."""
    if type(middle) is not int or not 0 <= middle < len(graph.nodes):
        raise ValueError("invalid phase guard middle term root")
    if len(period) != len(allowed):
        raise ValueError("the period and allowed phase sets must have the same length")
    if set(period) - set(alphabet):
        raise ValueError("the period contains a letter outside the alphabet")
    if graph.support()[middle] - set(period):
        raise ValueError("the middle term uses a letter outside the period support")
    guard = phase_morphism_for_positions(alphabet, allowed)
    try:
        middle_image = guard.evaluate(graph)[middle]
    except KeyError as error:
        raise ValueError(f"unknown term letter {error.args[0]!r}") from error
    if guard.phase_sandwich(period, middle_image)[0] != 0:
        raise ValueError("the sandwiched term violates the phase guard")

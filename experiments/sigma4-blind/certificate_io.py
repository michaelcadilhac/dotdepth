"""Read or write the versioned JSON encoding of blind proof certificates."""

import argparse
import json
from collections.abc import Mapping
from dataclasses import asdict, fields, is_dataclass
from pathlib import Path

from finite_input import _array, _object, _unique_keys, load_query
from finite_terms import FiniteMorphism, TermGraph, TermNode
from proof_replay import (
    AlignmentPath, Certificate, PathGuard, Period, Proof, ReplayResult, Tokens, verify,
)


def to_jsonable(value):
    if is_dataclass(value):
        return {field.name: to_jsonable(getattr(value, field.name)) for field in fields(value)}
    if isinstance(value, Mapping):
        return {key: to_jsonable(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [to_jsonable(item) for item in value]
    return value


def _fields(value, cls):
    return _object(value, {field.name for field in fields(cls)}, cls.__name__)


def _tuple(value, label):
    return tuple(_array(value, label))


def _tuples(value, label):
    return tuple(_tuple(item, label + " entry") for item in _array(value, label))


def _graph(value):
    value = _fields(value, TermGraph)
    nodes = []
    for entry in _array(value["nodes"], "terms"):
        entry = _fields(entry, TermNode)
        nodes.append(TermNode(entry["kind"], _tuple(entry["args"], "term arguments"), entry["letter"]))
    return TermGraph(tuple(nodes))


def _tokens(value):
    value = _fields(value, Tokens)
    return Tokens(
        _tuple(value["names"], "token names"),
        _tuple(value["images"], "token images"),
        _tuples(value["replacements"], "replacements"),
    )


def _guard(value):
    value = _fields(value, PathGuard)
    morphism = _fields(value["morphism"], FiniteMorphism)
    images = morphism["images"]
    if not isinstance(images, dict):
        raise ValueError("guard letter actions must be an object")
    degree = morphism["degree"]
    finite_guard = FiniteMorphism(
        degree, {letter: _tuple(image, "guard letter action") for letter, image in images.items()}
    )
    return PathGuard(finite_guard, value["start"], _tuple(value["accepting"], "accepting states"))


def _proof(value):
    value = _fields(value, Proof)
    data, rule = value["data"], value["rule"]
    match rule:
        case "substitution":
            data = _tuple(data, "substitution images")
        case "period":
            data = _fields(data, Period)
            data = Period(
                _tokens(data["tokens"]), _tuple(data["period"], "period"), _graph(data["graph"]),
                data["middle"],
            )
        case "align_path":
            data = _fields(data, AlignmentPath)
            data = AlignmentPath(
                _tokens(data["tokens"]), _tuples(data["transitions"], "transitions"),
                _graph(data["graph"]), data["path"], data["tracked"], data["frame"],
                data["to_projection"], data["from_projection"],
                _guard(data["guard"]) if data["guard"] is not None else None,
            )
    return Proof(rule, _tuple(value["args"], "proof arguments"), value["level"], data)


def parse_certificate(raw):
    raw = _fields(raw, Certificate)
    return Certificate(
        _tuple(raw["alphabet"], "raw alphabet"),
        _graph(raw["terms"]),
        tuple(_proof(proof) for proof in _array(raw["proofs"], "proofs")),
        raw["root"], raw["engine"], raw["format"], raw["direction"],
    )


def load_certificate(path: Path) -> Certificate:
    raw = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_keys)
    if isinstance(raw, dict) and "certificate" in raw:
        raw = raw["certificate"]
    return parse_certificate(raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        morphism, query = load_query(args.fixture)
        result = verify(morphism, query, load_certificate(args.certificate))
    except (OSError, ValueError, TypeError) as error:
        result = ReplayResult("invalid", str(error))
    print(json.dumps(asdict(result)))
    return {"accepted": 0, "invalid": 1, "resource_exhausted": 2}[result.status]


if __name__ == "__main__":
    raise SystemExit(main())

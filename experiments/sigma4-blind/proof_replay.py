"""Inference rules for named pure-order omega-term comparisons."""

from dataclasses import dataclass
from typing import Literal

from downsets import ResourceExhausted, included
from finite_input import OrderedQuery, replay_endpoints
from finite_terms import FiniteMorphism, TermGraph, TermNode, phase_morphism_for_positions


class TermPool:
    """Shared raw terms indexed by structural identity."""

    def __init__(self, graph=None):
        self.nodes = []
        self.support = []
        self.indices = {}
        if graph is not None:
            for index, node in enumerate(graph.nodes):
                if self.intern(node) != index:
                    raise ValueError("duplicate structural term")

    def intern(self, node):
        if node in self.indices:
            return self.indices[node]
        index = len(self.nodes)
        self.indices[node] = index
        self.nodes.append(node)
        if node.kind == "letter":
            content = frozenset((node.letter,))
        else:
            content = frozenset().union(*(self.support[child] for child in node.args))
        self.support.append(content)
        return index

    def one(self):
        return self.intern(TermNode("one"))

    def letter(self, letter):
        return self.intern(TermNode("letter", letter=letter))

    def mul(self, left, right):
        return self.intern(TermNode("mul", (left, right)))

    def omega(self, term):
        return self.intern(TermNode("omega", (term,)))

    def sandwich(self, frame, middle):
        return self.mul(self.mul(frame, middle), frame)

    def nonempty_word(self, letters):
        iterator = iter(letters)
        result = self.letter(next(iterator))
        for letter in iterator:
            result = self.mul(result, self.letter(letter))
        return result

    def project(self, graph, images, root):
        values = []
        for node in graph.nodes[:root + 1]:
            match node.kind:
                case "one":
                    value = self.one()
                case "letter":
                    value = images[node.letter]
                case "mul":
                    left, right = node.args
                    value = self.mul(values[left], values[right])
                case "omega":
                    value = self.omega(values[node.args[0]])
            values.append(value)
        return values[root]

    def graph(self):
        return TermGraph(tuple(self.nodes))


@dataclass(frozen=True)
class Judgment:
    level: int
    left: int
    right: int


@dataclass(frozen=True)
class Tokens:
    names: tuple[str, ...]
    images: tuple[int, ...]
    replacements: tuple[tuple[str, str, int], ...] = ()


@dataclass(frozen=True)
class Period:
    tokens: Tokens
    period: tuple[str, ...]
    graph: TermGraph
    middle: int


@dataclass(frozen=True)
class PathGuard:
    morphism: FiniteMorphism
    start: int
    accepting: tuple[int, ...]


@dataclass(frozen=True)
class AlignmentPath:
    tokens: Tokens
    transitions: tuple[tuple[str, str, str], ...]
    graph: TermGraph
    path: int
    tracked: int
    frame: int
    to_projection: int
    from_projection: int
    guard: PathGuard | None = None


@dataclass(frozen=True)
class Proof:
    rule: Literal[
        "refl", "product", "power", "weaken", "trans", "power_shift",
        "scattered", "sandwich", "sandwich_return", "substitution", "period", "align_path",
    ]
    args: tuple[int, ...] = ()
    level: int | None = None
    data: tuple[int, ...] | Period | AlignmentPath | None = None


@dataclass(frozen=True)
class Certificate:
    alphabet: tuple[str, ...]
    terms: TermGraph
    proofs: tuple[Proof, ...]
    root: int
    engine: str
    format: str = "sigma4-alignment-v1"
    direction: str = "source_le_target"


@dataclass(frozen=True)
class ReplayResult:
    status: Literal["accepted", "invalid", "resource_exhausted"]
    reason: str | None = None


def _reference(value, count, label):
    if type(value) is not int or not 0 <= value < count:
        raise ValueError(f"invalid {label} reference")
    return value


def _check_scope(graph, alphabet):
    if any(node.kind == "letter" and node.letter not in alphabet for node in graph.nodes):
        raise ValueError("term uses a letter outside its alphabet scope")


class Checker:
    def __init__(self, alphabet, terms, *, state_limit=4096, pair_limit=65536):
        self.alphabet = tuple(alphabet)
        self.terms = terms
        self.judgments = []
        self.state_limit = state_limit
        self.pair_limit = pair_limit
        self.downsets = {}

    def term(self, value):
        return _reference(value, len(self.terms.nodes), "term")

    def premise(self, value):
        return self.judgments[_reference(value, len(self.judgments), "premise")]

    def tokens(self, data):
        names = data.names
        if len(names) != len(data.images) or len(set(names)) != len(names):
            raise ValueError("malformed token scope")
        if any(not isinstance(name, str) or not name for name in names):
            raise ValueError("invalid token name")
        images = {name: self.term(image) for name, image in zip(names, data.images)}
        allowed = {(name, name) for name in names}
        for left, right, proof in data.replacements:
            if left not in images or right not in images:
                raise ValueError("replacement outside its token scope")
            if self.premise(proof) != Judgment(2, images[left], images[right]):
                raise ValueError("replacement proof has a different named judgment")
            allowed.add((left, right))
        return images, allowed

    def period(self, data):
        terms = self.terms
        images, replacements = self.tokens(data.tokens)
        if not data.period or set(data.period) - images.keys():
            raise ValueError("period must use its local tokens and be nonempty")
        _check_scope(data.graph, images)
        root = _reference(data.middle, len(data.graph.nodes), "middle term")
        allowed = tuple(
            frozenset(left for left, right in replacements if right == expected)
            for expected in data.period
        )
        guard = phase_morphism_for_positions(images, allowed)
        middle_action = guard.evaluate(data.graph)[root]
        if guard.phase_sandwich(data.period, middle_action)[0] != 0:
            raise ValueError("middle term violates the period guard")
        period = self.project_word(data.period, images)
        middle = terms.project(data.graph, images, root)
        if terms.support[middle] - terms.support[period]:
            raise ValueError("projected middle uses a letter outside the period support")
        frame = terms.omega(period)
        return Judgment(3, frame, terms.sandwich(frame, middle))

    def project_word(self, word, images):
        result = images[word[0]]
        for letter in word[1:]:
            result = self.terms.mul(result, images[letter])
        return result

    def path(self, data):
        terms = self.terms
        images, replacements = self.tokens(data.tokens)
        left, right = {}, {}
        for letter, i, j in data.transitions:
            if not isinstance(letter, str) or not letter or letter in left:
                raise ValueError("invalid path transition letter")
            if (i, j) not in replacements:
                raise ValueError("path transition lacks a directed replacement proof")
            left[letter], right[letter] = images[i], images[j]

        _check_scope(data.graph, left)
        root = _reference(data.path, len(data.graph.nodes), "path term")
        frame = self.term(data.frame)
        tracked = self.term(data.tracked)
        if terms.nodes[frame].kind != "omega":
            raise ValueError("path frame must display its idempotent omega-power")
        if data.guard is not None:
            guard = data.guard
            degree = guard.morphism.degree
            start = _reference(guard.start, degree, "initial state")
            accepting = {_reference(q, degree, "accepting state") for q in guard.accepting}
            if guard.morphism.images.keys() != left.keys():
                raise ValueError("path control alphabet differs from transition alphabet")
            if guard.morphism.evaluate(data.graph)[root][start] not in accepting:
                raise ValueError("path violates its regular constraint")
        projected_left = terms.project(data.graph, left, root)
        projected_right = terms.project(data.graph, right, root)
        if self.premise(data.to_projection) != Judgment(2, tracked, projected_left):
            raise ValueError("first path bridge has a different named judgment")
        if self.premise(data.from_projection) != Judgment(2, projected_right, frame):
            raise ValueError("second path bridge has a different named judgment")
        return Judgment(3, frame, terms.sandwich(frame, tracked))

    def _require_shape(self, proof, args, level=False, data=None):
        if not isinstance(proof.args, tuple) or len(proof.args) != args:
            raise ValueError(f"wrong arguments for {proof.rule}")
        if level:
            if type(proof.level) is not int or not 1 <= proof.level <= 4:
                raise ValueError("judgment level must be 1 through 4")
        elif proof.level is not None:
            raise ValueError(f"unexpected level for {proof.rule}")
        if type(proof.data) is not (type(None) if data is None else data):
            raise ValueError(f"wrong payload for {proof.rule}")

    def derive(self, proof):
        terms = self.terms
        match proof.rule:
            case "refl":
                self._require_shape(proof, 1, level=True)
                term = self.term(proof.args[0])
                return Judgment(proof.level, term, term)
            case "product" | "trans":
                self._require_shape(proof, 2)
                left, right = map(self.premise, proof.args)
                if left.level != right.level:
                    raise ValueError("premise levels differ")
                if proof.rule == "trans":
                    if left.right != right.left:
                        raise ValueError("transitivity requires one common named term")
                    return Judgment(left.level, left.left, right.right)
                return Judgment(
                    left.level, terms.mul(left.left, right.left), terms.mul(left.right, right.right)
                )
            case "power":
                self._require_shape(proof, 1)
                claim = self.premise(proof.args[0])
                return Judgment(claim.level, terms.omega(claim.left), terms.omega(claim.right))
            case "weaken":
                self._require_shape(proof, 1, level=True)
                claim = self.premise(proof.args[0])
                if proof.level > claim.level:
                    raise ValueError("weakening raises the level")
                return Judgment(proof.level, claim.left, claim.right)
            case "power_shift":
                self._require_shape(proof, 2, level=True)
                term = self.term(proof.args[0])
                direction = proof.args[1]
                if type(direction) is not int or direction not in (0, 1):
                    raise ValueError("power shift direction must be 0 or 1")
                power = terms.omega(term)
                extended = terms.mul(power, term)
                sides = (power, extended) if direction == 0 else (extended, power)
                return Judgment(proof.level, *sides)
            case "scattered":
                self._require_shape(proof, 2)
                left, right = map(self.term, proof.args)
                key = (left, right)
                if key not in self.downsets:
                    self.downsets[key] = included(
                        terms.nodes, terms.support, left, right, self.state_limit, self.pair_limit
                    )
                if not self.downsets[key]:
                    raise ValueError("scattered-subword downsets are not included")
                return Judgment(1, left, right)
            case "sandwich":
                self._require_shape(proof, 1)
                claim = self.premise(proof.args[0])
                if claim.level >= 4:
                    raise ValueError("polynomial sandwich exceeds level four")
                frame = terms.omega(claim.right)
                return Judgment(claim.level + 1, frame, terms.sandwich(frame, claim.left))
            case "sandwich_return":
                self._require_shape(proof, 1)
                claim = self.premise(proof.args[0])
                frame = terms.omega(claim.right)
                # E l E ≤ E h E by product, and h^ω h h^ω is FO-equivalent to h^ω.
                return Judgment(claim.level, terms.sandwich(frame, claim.left), frame)
            case "substitution":
                self._require_shape(proof, 1, data=tuple)
                claim = self.premise(proof.args[0])
                if len(proof.data) != len(self.alphabet):
                    raise ValueError("raw substitution must cover the full alphabet")
                images = dict(zip(self.alphabet, map(self.term, proof.data)))
                graph = terms.graph()
                left = terms.project(graph, images, claim.left)
                right = terms.project(graph, images, claim.right)
                return Judgment(claim.level, left, right)
            case "period":
                self._require_shape(proof, 0, data=Period)
                return self.period(proof.data)
            case "align_path":
                self._require_shape(proof, 0, data=AlignmentPath)
                return self.path(proof.data)
            case _:
                raise ValueError(f"unknown proof rule {proof.rule!r}")

    def append(self, proof):
        claim = self.derive(proof)
        self.judgments.append(claim)
        return claim


def verify(
    morphism: FiniteMorphism,
    query: OrderedQuery,
    certificate: Certificate,
    *,
    state_limit=4096,
    pair_limit=65536,
) -> ReplayResult:
    try:
        if certificate.format != "sigma4-alignment-v1":
            raise ValueError("unrecognized certificate format")
        if certificate.direction != "source_le_target":
            raise ValueError("wrong comparison direction")
        if certificate.alphabet != tuple(morphism.images):
            raise ValueError("certificate alphabet differs from presentation")
        if not isinstance(certificate.engine, str) or not certificate.engine:
            raise ValueError("missing certificate engine")
        _check_scope(certificate.terms, morphism.images)
        terms = TermPool(certificate.terms)
        checker = Checker(certificate.alphabet, terms, state_limit=state_limit, pair_limit=pair_limit)
        for index, proof in enumerate(certificate.proofs):
            try:
                checker.append(proof)
            except (KeyError, TypeError, ValueError) as error:
                raise ValueError(f"proof {index}: {error}") from error
        root = checker.judgments[_reference(certificate.root, len(checker.judgments), "proof root")]
        if root.level != 4:
            raise ValueError("root judgment must be at level four")
        replay_endpoints(morphism, query, terms.graph(), root.left, root.right)
    except ResourceExhausted as error:
        return ReplayResult("resource_exhausted", str(error))
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        return ReplayResult("invalid", str(error))
    return ReplayResult("accepted")

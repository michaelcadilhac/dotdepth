"""Finite evaluations of words and shared omega-terms."""

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from math import lcm
from types import MappingProxyType
from typing import Literal


Transformation = tuple[int, ...]


def _compose(left: Transformation, right: Transformation) -> Transformation:
    """Apply left first, then right."""
    return tuple(right[point] for point in left)


def _omega(transformation: Transformation) -> Transformation:
    # Every orbit has entered its cycle after at most degree - 1 steps.
    # A multiple of all cycle lengths at least that large fixes those cycles.
    degree = len(transformation)
    visited = set()
    period = 1
    for start in range(degree):
        depths = {}
        point = start
        while point not in visited:
            depths[point] = len(depths)
            visited.add(point)
            point = transformation[point]
        if point in depths:
            period = lcm(period, len(depths) - depths[point])

    minimum = max(1, degree - 1)
    exponent = ((minimum + period - 1) // period) * period
    result = tuple(range(degree))
    power = transformation
    while exponent:
        if exponent & 1:
            result = _compose(result, power)
        exponent >>= 1
        if exponent:
            power = _compose(power, power)
    return result


@dataclass(frozen=True)
class TermNode:
    kind: Literal["one", "letter", "mul", "omega"]
    args: tuple[int, ...] = ()
    letter: str | None = None


@dataclass(frozen=True)
class TermGraph:
    """In a topologically ordered term DAG, each child precedes its parent."""

    nodes: tuple[TermNode, ...]

    def __post_init__(self) -> None:
        nodes = tuple(self.nodes)
        object.__setattr__(self, "nodes", nodes)
        for index, node in enumerate(nodes):
            if not isinstance(node, TermNode) or not isinstance(node.args, tuple):
                raise ValueError(f"term {index}: expected a term node")
            if any(type(child) is not int or not 0 <= child < index for child in node.args):
                raise ValueError(f"term {index}: expected references to earlier terms")
            match node.kind:
                case "one":
                    valid = not node.args and node.letter is None
                case "letter":
                    valid = not node.args and isinstance(node.letter, str) and bool(node.letter)
                case "mul":
                    valid = len(node.args) == 2 and node.letter is None
                case "omega":
                    valid = len(node.args) == 1 and node.letter is None
                case _:
                    valid = False
            if not valid:
                raise ValueError(f"term {index}: invalid {node.kind!r} node")

    def support(self) -> tuple[frozenset[str], ...]:
        values = []
        for node in self.nodes:
            match node.kind:
                case "one":
                    value = frozenset()
                case "letter":
                    value = frozenset((node.letter,))
                case "mul":
                    left, right = node.args
                    value = values[left] | values[right]
                case "omega":
                    value = values[node.args[0]]
            values.append(value)
        return tuple(values)


def _validated_action(image: Iterable[int], degree: int, name: str) -> Transformation:
    normalized = tuple(image)
    if len(normalized) != degree or any(
        type(point) is not int or not 0 <= point < degree for point in normalized
    ):
        raise ValueError(f"invalid transformation for {name}")
    return normalized


@dataclass(frozen=True)
class FiniteMorphism:
    """Images of the alphabet in right-acting transformations on range(degree)."""

    degree: int
    images: Mapping[str, Transformation]

    def __post_init__(self) -> None:
        if type(self.degree) is not int or self.degree < 1:
            raise ValueError("the transformation degree must be a positive integer")
        frozen_images = {}
        for letter, image in self.images.items():
            if not isinstance(letter, str) or not letter:
                raise ValueError(f"invalid letter {letter!r}")
            frozen_images[letter] = _validated_action(image, self.degree, repr(letter))
        object.__setattr__(self, "images", MappingProxyType(frozen_images))

    @property
    def identity(self) -> Transformation:
        return tuple(range(self.degree))

    def word(self, letters: Iterable[str]) -> Transformation:
        result = self.identity
        for letter in letters:
            result = _compose(result, self.images[letter])
        return result

    def evaluate(self, graph: TermGraph) -> tuple[Transformation, ...]:
        values = []
        identity = self.identity
        omegas = {}
        for node in graph.nodes:
            match node.kind:
                case "one":
                    value = identity
                case "letter":
                    value = self.images[node.letter]
                case "mul":
                    left, right = node.args
                    value = _compose(values[left], values[right])
                case "omega":
                    base = values[node.args[0]]
                    if base not in omegas:
                        omegas[base] = _omega(base)
                    value = omegas[base]
            values.append(value)
        return tuple(values)

    def phase_sandwich(self, period: Sequence[str], middle: Transformation) -> Transformation:
        frame = _omega(self.word(period))
        return _compose(_compose(frame, middle), frame)


def phase_morphism(
    alphabet: Iterable[str],
    template: Sequence[str],
    replacements: Mapping[str, Iterable[str]],
) -> FiniteMorphism:
    """Build the DFA transition morphism for the periodic phase guard K(P).

    Each map entry gives the full set allowed for its template symbol. A
    template symbol absent from the map allows only itself. The empty word
    belongs to the guard. State 0 is initial and accepting.
    """
    alphabet = tuple(alphabet)
    template = tuple(template)
    if set(replacements) - set(template):
        raise ValueError("replacement sets must refer to template letters")
    allowed = tuple(frozenset(replacements.get(symbol, (symbol,))) for symbol in template)
    return phase_morphism_for_positions(alphabet, allowed)


def phase_morphism_for_positions(
    alphabet: Iterable[str],
    allowed: Sequence[Iterable[str]],
) -> FiniteMorphism:
    """Build a phase guard with explicit allowed sets, including empty sets."""
    alphabet = tuple(alphabet)
    if len(set(alphabet)) != len(alphabet):
        raise ValueError("the alphabet contains duplicate letters")
    allowed = tuple(map(frozenset, allowed))
    if not allowed:
        raise ValueError("the phase guard requires a nonempty template")
    if set().union(*allowed) - set(alphabet):
        raise ValueError("the phase guard allows a letter outside the alphabet")
    sink = len(allowed)
    images = {
        letter: tuple(
            (phase + 1) % sink if letter in symbols else sink
            for phase, symbols in enumerate(allowed)
        )
        + (sink,)
        for letter in alphabet
    }
    return FiniteMorphism(sink + 1, images)

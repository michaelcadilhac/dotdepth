"""Finite screens for inverse-merge selection and occurrence-aware residuals."""

from collections import Counter
from functools import cache
from itertools import combinations, product


def residual_room(source_lo, source_hi, target_lo, target_hi, reverse):
    """Every complete G in the target gap has a reply in the source gap."""
    gaps = (g for g in (2, 3) if target_lo <= g < target_hi)
    return all(
        any(g in reverse[i] for i in range(source_lo, source_hi)) for g in gaps
    )


def available_replies(attack, forward, reverse):
    """Actual reply indices, testing prefix, intervening gaps and suffix."""
    n = len(forward)
    source = (-1, *attack, n)
    for reply in combinations((0, 1, 4, 5), len(attack)):
        if not all(j in forward[i] for i, j in zip(attack, reply)):
            continue
        target = (-1, *reply, 6)
        if all(
            residual_room(source[t] + 1, source[t + 1],
                          target[t] + 1, target[t + 1], reverse)
            for t in range(len(attack) + 1)
        ):
            yield reply


def subsets(values):
    return tuple(
        frozenset(subset)
        for size in range(len(values) + 1)
        for subset in combinations(values, size)
    )


def check_thresholds():
    """Exhaust all Boolean threshold tables for up to three source tokens."""
    right = frozenset((4, 5))
    left = frozenset((0, 1))
    row = tuple(product(subsets((0, 1, 4, 5)), subsets((2, 3))))
    counts = Counter()
    for n in range(1, 4):
        singles = tuple(combinations(range(n), 1))
        pairs = tuple(combinations(range(n), 2))
        for rows in product(row, repeat=n):
            forward, reverse = tuple(zip(*rows))
            counts["tables"] += 1
            if not residual_room(0, n, 0, 6, reverse):
                continue
            if not all(any(available_replies(a, forward, reverse)) for a in singles):
                continue
            if not all(any(available_replies(a, forward, reverse)) for a in pairs):
                continue
            counts["admitted"] += 1
            selected = tuple(i for i, lower in enumerate(reverse) if lower)
            assert forward[selected[0]] & left
            assert forward[selected[-1]] & right
            for pair in zip(selected, selected[1:]):
                assert all(
                    not (reply[0] in left and reply[1] in right)
                    for reply in available_replies(pair, forward, reverse)
                )
            pivots = [i for i in selected if forward[i] & left and forward[i] & right]
            assert pivots
            if any(len(forward[i] & left) > 1 and len(forward[i] & right) > 1
                   and len(reverse[i]) > 1 for i in pivots):
                counts["competing on all three legs"] += 1
    assert counts["competing on all three legs"]

    # Two source occurrences can collectively supply all three legs while
    # failing the joint condition. The simultaneous two-token reply rejects it.
    forward = (frozenset((0, 1)), frozenset((4, 5)))
    reverse = (frozenset((2, 3)),) * 2
    assert all(any(available_replies((i,), forward, reverse)) for i in range(2))
    assert not any(available_replies((0, 1), forward, reverse))
    return counts


@cache
def game(source, target, level, rank):
    """Exact finite-word interval game with free lower-level switches."""
    if rank == 0 or source == target:
        return True
    if level > 1 and not game(target, source, level - 1, rank):
        return False
    return all(
        any(
            letter == other
            and game(source[:i], target[:j], level, rank - 1)
            and game(source[i + 1:], target[j + 1:], level, rank - 1)
            for j, other in enumerate(target)
        )
        for i, letter in enumerate(source)
    )


def intervals(word):
    return tuple((lo, hi) for lo in range(len(word) + 1) for hi in range(lo, len(word) + 1))


def extract(word, interval):
    lo, hi = interval
    return word[lo:hi]


def split(interval, seam):
    lo, hi = interval
    return (min(lo, seam), min(hi, seam)), (max(lo, seam), max(hi, seam))


@cache
def middle_options(word, span, seam, middle, level, rank, incoming):
    """A seam-aligned two-piece product link with one marked middle cut pair."""
    pieces = tuple(extract(word, part) for part in split(span, seam))
    options = set()
    for middle_span in intervals(middle):
        middle_pieces = tuple(extract(middle, part) for part in split(middle_span, 2))
        comparisons = zip(middle_pieces, pieces) if incoming else zip(pieces, middle_pieces)
        if all(game(left, right, level, rank) for left, right in comparisons):
            options.add(middle_span)
    return frozenset(options)

def check_residuals():
    """Derive interval comparisons through a product and a copied middle wire."""
    words = ("", "a", "aa", "aaa", "ab", "aab", "aba", "e", "ae", "aee", "aae")
    counts = Counter()
    # The left link can choose one interval of the copied middle and the
    # right link another. This mutant would derive the false a -> b claim.
    middle = "ab"
    left_options = {span for span in intervals(middle)
                    if game("a", extract(middle, span), 2, 1)}
    right_options = {span for span in intervals(middle)
                     if game(extract(middle, span), "b", 2, 1)}
    assert left_options and right_options and not left_options & right_options
    assert not game("a", "b", 2, 1)
    for a, b, c in product(words, repeat=3):
        # Two product pieces. The leading 'a' in the first piece may recur
        # in the second, but their local occurrence coordinates stay distinct.
        source, middle, target = "a" + a, "aa" + b, "aaa" + c
        source_spans, target_spans = map(intervals, (source, target))

        @cache
        def join(x, y, level, rank, reverse=False):
            # The two copies of the middle field are identified by the same
            # absolute interval index on the emitting wire.
            if reverse:
                x_word, y_word, x_seam, y_seam = target, source, 3, 1
            else:
                x_word, y_word, x_seam, y_seam = source, target, 1, 3
            left = middle_options(x_word, x, x_seam, middle, level, rank, False)
            right = middle_options(y_word, y, y_seam, middle, level, rank, True)
            return not left.isdisjoint(right)

        for level, rank in ((1, 2), (2, 2), (3, 2), (4, 3)):
            for reverse in (False, True):
                if reverse:
                    left, right, left_spans, right_spans = target, source, target_spans, source_spans
                else:
                    left, right, left_spans, right_spans = source, target, source_spans, target_spans
                for x, y in product(left_spans, right_spans):
                    if not join(x, y, level, rank, reverse):
                        continue
                    counts["derived comparisons"] += 1
                    xword, yword = extract(left, x), extract(right, y)
                    counts["unequal interval spellings"] += xword != yword
                    assert game(xword, yword, level, rank), (source, middle, target, x, y, level, rank, reverse)
                    assert game(xword.replace("e", ""), yword.replace("e", ""), level, rank)
                    if level > 1:
                        assert join(y, x, level - 1, rank, not reverse)
                        counts["switches"] += 1
                    for i in range(*x):
                        answers = tuple(
                            j for j in range(*y) if left[i] == right[j]
                            and join((x[0], i), (y[0], j), level, rank - 1, reverse)
                            and join((i + 1, x[1]), (j + 1, y[1]), level, rank - 1, reverse)
                        )
                        assert answers
                        counts["reverse cuts" if reverse else "forward cuts"] += 1
                        if left[i] != "e":
                            counts["retained cuts"] += 1
                            # The marked retained index must project inside
                            # the marked target field interval, not another copy.
                            for j in answers:
                                prefix = right[y[0]:j].replace("e", "")
                                assert yword.replace("e", "")[len(prefix)] == left[i]
        join.cache_clear()
    assert counts["unequal interval spellings"] and counts["reverse cuts"]
    return counts


if __name__ == "__main__":
    print("threshold selection", dict(check_thresholds()))
    print("occurrence-indexed residuals", dict(check_residuals()))

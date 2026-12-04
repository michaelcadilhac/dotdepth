"""Verify the complete-block separator on every M1250 joint base defect."""

import argparse
from collections import defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import pickle

from sigma3_lower_profile_parser import INNER, generators, monoid


START = (False, False, False, False, False, None)


def separator_step(state, letter):
    opened, closed_after_open, previous_p, last_close_p, accepted, field = state
    if letter == 3:  # [
        return True, closed_after_open, False, last_close_p, accepted, (
            (), 0, not opened or previous_p
        )
    if letter == 5:  # ]
        completed_p = False
        if field is not None:
            bits, _, first_or_adjacent = field
            if len(bits) == 2:
                completed_p, completed_q = bits
                accepted |= completed_q and first_or_adjacent
        return opened, closed_after_open or opened, completed_p, completed_p, accepted, None
    if field is not None:
        bits, inner, first_or_adjacent = field
        if letter < 3:  # a, b, #
            field = bits, INNER[inner][letter], first_or_adjacent
        elif len(bits) < 2:  # |
            field = bits + (inner == 4,), 0, first_or_adjacent
        else:
            field = None
    return opened, closed_after_open, False, last_close_p, accepted, field


def separator_accepts(state):
    _, closed_after_open, _, last_close_p, accepted, _ = state
    return not closed_after_open or last_close_p or accepted


def graph_rows(table, graph):
    rows = defaultdict(set)
    for left, right in graph:
        rows[left].add(right)
    for root, row in rows.items():
        assert root in row
    assert len(rows) == len(table)
    for source, targets in rows.items():
        for other, other_targets in rows.items():
            target_row = rows[table[source][other]]
            assert all(table[x][y] in target_row for x in targets for y in other_targets)
    return rows


def joint_defects(table, rows, base_ratings):
    tests = 0
    exceptions = set()
    for middle, _, members in base_ratings:
        for root in members:
            if table[root][root] != root:
                continue
            support = rows[root].intersection(members)
            while True:
                retained = {table[left][right] for left in support for right in support} & support
                if retained == support:
                    break
                support = retained
            for left in support:
                products = table[table[left][middle]]
                exceptions.update((root, products[right]) for right in support
                                  if products[right] not in rows[root])
            tests += 1
    return exceptions, tests


def primitive_defects(table, rows, sigma2_pairs):
    partners = defaultdict(set)
    for middle, source in sigma2_pairs:
        partners[source].add(middle)
    exceptions = set()
    tests = 0
    for source, targets in rows.items():
        if table[source][source] != source:
            continue
        left_products = {table[left][middle] for left in targets for middle in partners[source]}
        products = {table[left][right] for left in left_products for right in targets}
        exceptions.update((source, target) for target in products - targets)
        tests += len(left_products) * len(targets)
    return exceptions, tests


def verify(folder):
    base_report_path = folder / 'base-verification.json'
    base_report = json.loads(base_report_path.read_text())
    assert base_report['verified'] and base_report['base_upper']['verified_upper']
    for name in ('base.jsonl.gz', 'base-positive.json.gz', 'first.pkl.gz'):
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == base_report['sha256'][name]
    with gzip.open(folder / 'first.pkl.gz', 'rb') as stream:
        first = pickle.load(stream)
    with gzip.open(folder / 'base.jsonl.gz', 'rt') as stream:
        oracle = json.loads(stream.read().splitlines()[-1])

    table, graph = first['table'], first['pairs']
    assert len(graph) == base_report['first_graph_pairs']
    rows = graph_rows(table, graph)
    exceptions, tests = joint_defects(table, rows, oracle['maximal_pointed_ratings'])
    primitive, primitive_tests = primitive_defects(table, rows, oracle['projected_sigma2_pairs'])
    assert exceptions == primitive

    letters = generators()
    values, index, transitions = monoid(letters)
    assert len(values) == len(table)
    assert [index[letter] for letter in letters] == base_report['parser']['generator_indices']
    assert all(list(row) == [table[s][index[letter]] for letter in letters]
               for s, row in enumerate(transitions))
    states = [(0, START)]
    seen = set(states)
    profiles = [set() for _ in values]
    for source, state in states:
        profiles[source].add(separator_accepts(state))
        for letter, target in enumerate(transitions[source]):
            pair = target, separator_step(state, letter)
            if pair not in seen:
                states.append(pair)
                seen.add(pair)
    assert all(profiles[source] == {True} and profiles[target] == {False}
               for source, target in exceptions)
    return {
        'verified': True,
        'monoid_size': len(values),
        'first_graph_pairs': len(graph),
        'joint_checks': tests,
        'primitive_sandwich_checks_after_left_product_deduplication': primitive_tests,
        'reachable_product_states': len(states),
        'separated_primitive_defects': sorted(primitive),
        'separated_joint_defects': sorted(exceptions),
        'base_verification_sha256': hashlib.sha256(base_report_path.read_bytes()).hexdigest(),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    report = json.dumps(verify(args.folder), indent=2) + '\n'
    (args.folder / 'complete-block-separator-verification.json').write_text(report)
    print(report, end='')

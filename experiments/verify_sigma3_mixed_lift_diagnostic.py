"""Reconstruct the scalar section and sandwich obstruction for M157 and M347."""
import gzip
import json
import pickle
from pathlib import Path

from full_expansion_sigma1 import Expansion
from verify_sigma3_target_separator157 import certify_base, transforms
from verify_sigma3_target_separator347 import matrices


def check(size, elements, table, generators, base, source, target, left, right):
    expansion = Expansion(table)
    graph = expansion.graph(elements)
    row = {t for s, t in graph if s == source}
    for letter in generators:
        assert [(s, f) for s, f in elements if s == letter] == [(letter, 1 << letter)]
    assert left in row and right in row and target not in row
    assert table[left][left] == left and table[right][right] == right
    assert table[left][target] == target == table[target][right]
    assert base[source] & (1 << target) and base[target] & (1 << source)
    wrapped = table[table[source][target]][source]
    contexts = row | {0}
    assert all(table[table[l][wrapped]][r] != target for l in contexts for r in contexts)
    report = {
        'input': size, 'expansion': len(elements), 'graph': len(graph),
        'singleton_diagonal_generators': generators,
        'source': source, 'target': target, 'left': left, 'right': right,
        'scalar_sandwich': wrapped, 'external_contexts_checked': len(contexts) ** 2,
    }
    if size == 157:
        assert all(table[13][i] == 13 == table[i][13] for i in range(size))
        assert table[91][91] == 91 and (13, 91) in graph
        assert (87, 13) in graph and (87, 91) not in graph
        report['boolean_row_obstruction'] = {'row': 87, 'inside': 13, 'outside': 91}

        def image(word):
            s = 0
            for letter in word:
                s = table[s][generators['abcd'.index(letter)]]
            return s

        prefix, suffix = image('dacbaba'), image('ab')
        assert (prefix, suffix) == (89, 6)
        assert table[prefix][generators[0]] == prefix
        assert table[generators[0]][suffix] == suffix
        left_row = {t for s, t in graph if s == prefix}
        right_row = {t for s, t in graph if s == suffix}
        assert (left_row, right_row) == ({87, 89}, {6})
        assert {table[s][t] for s in left_row for t in right_row} == {source}
        report['long_literal_obstruction'] = {
            'prefix_image': prefix, 'suffix_image': suffix,
            'prefix_row': sorted(left_row), 'suffix_row': sorted(right_row),
            'product': [source],
        }
    if size == 347:
        zero = 28
        assert all(table[zero][i] == zero == table[i][zero] for i in range(size))
        witnesses = [(151, 313, 160), (151, 305, 225), (195, 311, 36), (195, 312, 240),
                     (315, 302, 218), (315, 301, 319), (331, 330, 233), (331, 327, 329)]
        for e, h, t in witnesses:
            assert (zero, h) in graph and table[h][h] == h and table[h][t] == t
            assert (e, zero) in graph and (e, t) not in graph
        report['boolean_row_obstructions'] = witnesses
    return report


def main():
    reports = []
    for size, source, target, left, right in [(157, 87, 91, 110, 110), (347, 151, 160, 313, 151)]:
        table, generators = transforms() if size == 157 else matrices()[1:]
        expansion = Expansion(table)
        with gzip.open(f'proof-search/_archive/sigma3-{size}-target-base-positive.json.gz', 'rt') as stream:
            base, _ = certify_base(table, generators, expansion, json.load(stream))
        if size == 157:
            seeds = []
            for s in range(size):
                rating = 1 << s
                if table[s][s] == s:
                    rating |= expansion.product(expansion.product(rating, base[s]), rating)
                seeds.append((s, rating))
            elements, _, _ = expansion.generate(seeds)
        else:
            with Path('proof-search/_archive/sigma3-347-invariant-data.pkl').open('rb') as stream:
                data = pickle.load(stream)
            assert table == data['input']['table']
            elements = data['expansions'][-1]
            assert set(elements) == set(data['next_elements'])
        reports.append(check(size, elements, table, generators, base, source, target, left, right))
    print(json.dumps({'verified': True, 'cases': reports}, indent=2))


if __name__ == '__main__':
    main()

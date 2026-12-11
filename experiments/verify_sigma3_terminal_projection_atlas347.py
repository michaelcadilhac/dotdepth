"""Check M347's extension-sandwich atlas against independently certified terminal rows."""
import gzip
import json
import pickle
from pathlib import Path

from full_expansion_sigma1 import Expansion
from sigma3_terminal_projection_atlas import build_atlas
from verify_sigma3_target_separator347 import matrices


def main():
    folder = Path('proof-search/_archive')
    binding = json.loads((folder / 'sigma3-rigid-package347-verification.json').read_text())
    assert binding['verified'] and binding['strong_to_downset_checks'] == 1611
    assert binding['checked_upper']['verified_upper'] and binding['checked_base']['verified']
    with (folder / 'sigma3-347-invariant-data.pkl').open('rb') as stream:
        data = pickle.load(stream)
    _, table, _ = matrices()
    assert table == data['input']['table']
    elements = data['source']
    rows = [0] * len(elements)
    with gzip.open(folder / 'sigma3-347-upper.txt.gz', 'rt') as stream:
        for _ in range(int(next(stream))):
            root, _, length, *members = map(int, next(stream).split())
            assert length == len(members)
            for q in members:
                rows[q] |= 1 << root
        assert not stream.read().strip()
    assert rows == data['projected_pi2_rows']
    ex = Expansion(table)
    atlas = build_atlas(table, elements, rows)
    graph = ex.graph(elements)
    quadruples = 0
    for (e, a, b), mids in atlas.items():
        for r in ex.members(mids):
            assert (e, table[table[a][r]][b]) in graph
            quadruples += 1
    beta = data['input']['sigma2_pairs']
    by_anchor = [set() for _ in table]
    for s, t in graph:
        by_anchor[s].add(t)
    forbidden = set()
    for r, e in beta:
        if table[e][e] != e:
            continue
        for a in by_anchor[e]:
            for b in by_anchor[e]:
                t = table[table[a][r]][b]
                if t not in by_anchor[e]:
                    forbidden.add((e, t))
                    assert not (atlas.get((e, a, b), 0) >> r) & 1
    assert len(forbidden) == 8
    for a, b in ((151, 305), (305, 151)):
        for r in (160, 225, 250, 305):
            assert not (atlas.get((28, a, b), 0) >> r) & 1
    print(json.dumps({'verified': True, 'input': len(table), 'terminal': len(elements),
                      'graph': len(graph), 'outside_triples': len(atlas),
                      'compatible_quadruples': quadruples,
                      'excluded_direct_defects': sorted(forbidden)}, indent=2))


if __name__ == '__main__':
    main()

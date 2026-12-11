"""Check a saved reference upper and bind it to a certified stopping graph."""

import argparse
import hashlib
import json
from pathlib import Path
import pickle

from full_expansion_sigma1 import Expansion
from verify_sigma3_upper_bound import verify


def check(reference_input, upper_path, stop_report, product_checker):
    with reference_input.open('rb') as stream:
        reference = pickle.load(stream)
    lower_path = Path(reference['source_path'])
    with lower_path.open('rb') as stream:
        stopping_lower = pickle.load(stream)
    with upper_path.open('rb') as stream:
        result = pickle.load(stream)
    stop = json.loads(stop_report.read_text())
    table = reference['input']['table']
    generators = reference['input']['generator_indices']
    assert stop['verified'] and stop['algorithm_halts_no_later_than_third_update']
    assert stop['input_size'] == len(table)
    assert stopping_lower['input']['table'] == table
    assert stopping_lower['input']['generator_indices'] == generators
    assert len(stopping_lower['elements']) == stop['second_expansion_downward_cover_size']
    stopped_graph = Expansion(table).graph(stopping_lower['elements'])
    assert len(stopped_graph) == stop['returned_pair_count']
    assert stopped_graph == stopping_lower['pairs'] == reference['allowed'] == result['pairs']
    report = verify(table, generators, result, product_checker=product_checker,
                    use_subset_majorants=True)
    assert report['upper_pair_count'] == len(stopped_graph)
    return dict(report, exact_stopped_graph=True, stop_report=str(stop_report),
                sha256={str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                        for path in (reference_input, lower_path, upper_path, stop_report)})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference_input', type=Path)
    parser.add_argument('upper', type=Path)
    parser.add_argument('stop_report', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--product-checker', type=Path,
                        default=Path('proof-search/_archive/research-cache/bin/verify-sigma3-upper-products'))
    args = parser.parse_args()
    report = json.dumps(check(args.reference_input, args.upper, args.stop_report,
                              args.product_checker), indent=2) + '\n'
    args.output.write_text(report)
    print(report, end='')

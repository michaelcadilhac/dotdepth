#!/usr/bin/env python3
"""Export active S/U points for the C++ engine; retain the proof pickle.

When verifying the resumed result, pass this pickle through --prior. The
verifier splices the seed nodes into its prior derivations and checks the
combined proof, so exporting points alone does not assert their soundness.
"""
import argparse
import json
from pathlib import Path
import pickle


def members(mask):
    values = []
    while mask:
        bit = mask & -mask
        values.append(bit.bit_length()-1)
        mask ^= bit
    return values


def export(result, prefix, primitives=False):
    if primitives:
        points_s = [key for key, reason in result['S_proofs'].items()
                    if reason[0] in ('pbpol', 'certified_seed')]
        points_u = [key for key, reason in result['U_proofs'].items()
                    if reason[0] in ('nested', 'certified_inner_seed')]
    else:
        points_s = [(s, b, f) for (s, b), row in result['S'].items() for f in row]
        points_u = [(s, b, f) for (s, b), row in result['U'].items() for f in row]
    with prefix.with_suffix('.S.txt').open('w') as stream:
        stream.write(str(len(points_s))+'\n')
        for s, b, f in points_s:
            values = members(f)
            stream.write(' '.join(map(str, [s, b, len(values), *values]))+'\n')
    with prefix.with_suffix('.U.txt').open('w') as stream:
        stream.write(str(len(points_u))+'\n')
        for s, b, inner in points_u:
            values = [s, b, len(inner)]
            for t, f in sorted(inner):
                rating = members(f)
                values.extend([t, len(rating), *rating])
            stream.write(' '.join(map(str, values))+'\n')
    return {'S': len(points_s), 'U': len(points_u)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('proof_pickle', type=Path)
    parser.add_argument('output_prefix', type=Path)
    parser.add_argument('--primitives', action='store_true',
                        help='Import historical PBPol/nested generators instead of all active points')
    args = parser.parse_args()
    result = pickle.load(args.proof_pickle.open('rb'))
    print(json.dumps(export(result, args.output_prefix, args.primitives)))

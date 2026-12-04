"""Serialize an upper family and run the independent C++ product checker."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile


def verify_products(table, generators, result, executable):
    s_points = sorted((s, b, f) for (s, b), row in result['S'].items() for f in row)
    u_points = sorted((s, b, tuple(sorted(f)))
                      for (s, b), row in result['U'].items() for f in row)
    ratings = sorted({1 << s for s in range(len(table))}
                     | {f for s, b, f in s_points}
                     | {f for s, b, inner in u_points for t, f in inner})
    index = {f: i for i, f in enumerate(ratings)}
    lines = [' '.join(map(str, (len(table), len(generators), len(ratings),
                               len(s_points), len(u_points)))),
             ' '.join(map(str, generators))]
    lines.extend(' '.join(map(str, row)) for row in table)
    for f in ratings:
        members = []
        while f:
            bit = f & -f
            members.append(bit.bit_length()-1)
            f ^= bit
        lines.append(' '.join(map(str, [len(members), *members])))
    lines.extend(f'{s} {b} {index[f]}' for s, b, f in s_points)
    for s, b, inner in u_points:
        values = [s, b, len(inner)]
        for t, f in inner:
            values.extend((t, index[f]))
        lines.append(' '.join(map(str, values)))
    encoded = ('\n'.join(lines)+'\n').encode()
    with tempfile.TemporaryDirectory(prefix='dotdepth-upper-products-') as folder:
        path = Path(folder)/'certificate.txt'
        path.write_bytes(encoded)
        process = subprocess.run([str(executable), str(path)],
                                 text=True, capture_output=True, check=True)
    report = json.loads(process.stdout)
    assert report['verified_products']
    assert report['monoid_size'] == len(table)
    assert report['S_ratings'] == len(s_points) and report['U_ratings'] == len(u_points)
    report['certificate_sha256'] = hashlib.sha256(encoded).hexdigest()
    report['checker_sha256'] = hashlib.sha256(Path(executable).read_bytes()).hexdigest()
    return report

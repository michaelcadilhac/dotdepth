"""Generate and inspect the capped b-loop extension of the six M211 letters."""
import argparse
import json
from pathlib import Path
import pickle


def construct(old, cap):
    scale = cap + 1
    identity = tuple(scale * q for q in range(12))
    gens = [
        tuple(-1 if r < 0 else scale * r + int(a == 1 and q == 2)
              for q, r in enumerate(g))
        for a, g in enumerate(old['generators'])
    ]

    def multiply(left, right):
        result = []
        for v in left:
            if v < 0 or right[v // scale] < 0:
                result.append(-1)
            else:
                r, j = divmod(right[v // scale], scale)
                result.append(scale * r + min(cap, v % scale + j))
        return tuple(result)

    states = [identity]
    index = {identity: 0}
    transitions = []
    for x in states:
        row = []
        for g in gens:
            y = multiply(x, g)
            if y not in index:
                index[y] = len(states)
                states.append(y)
            row.append(index[y])
        transitions.append(row)
    old_index = {x: j for j, x in enumerate(old['elements'])}
    projection = [old_index[tuple(-1 if v < 0 else v // scale for v in x)]
                  for x in states]
    assert set(projection) == set(range(211))
    for j, row in enumerate(transitions):
        assert [projection[k] for k in row] == [
            old['table'][projection[j]][g] for g in old['generator_indices']
        ]

    def word(parts):
        x = identity
        for y in parts:
            x = multiply(x, y)
        return x

    def stable(x):
        y = x
        for k in range(1, len(states) + 1):
            z = multiply(y, x)
            if y == z:
                return y, k
            y = z
        raise ValueError('periodic element')

    _, b, c, d, e, f = gens
    h = multiply(c, e)
    p = stable(word([d, h, b, f]))[0]
    q = stable(word([e, b, c, d, f]))[0]
    u = word([p, q, b, q])
    v = word([p, d, b, h, f, d, b, h, f, p, q, d, q, b, q, c, q])
    assert (projection[index[v]], projection[index[u]]) == (195, 135)
    assert v[5] == scale * 5 + min(3, cap)
    assert (v != multiply(v, v)) == (cap > 3)
    report = dict(cap=cap, size=len(states), max_stabilization=max(stable(x)[1] for x in states),
                  generator_indices=[index[g] for g in gens], U=index[u], V=index[v],
                  V_squared=index[multiply(v, v)], V_counter_at_5=v[5] % scale,
                  projected_V_U=[195, 135],
                  lifts_195=[i for i, t in enumerate(projection) if t == 195],
                  lifts_135=[i for i, t in enumerate(projection) if t == 135])
    if cap == 4:
        prefix = word([d, b, b, b, b, c, e, f])
        source_images = {index[multiply(prefix, states[i])] for i in report['lifts_195']}
        target_images = {index[multiply(prefix, states[i])] for i in report['lifts_135']}
        assert source_images == {333} and target_images == {365}
        report['uniform_left_context'] = 'dbbbbcef'
        report['guaranteed_true_pair'] = [333, 365]
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('caps', nargs='*', type=int, default=[2, 3, 4, 5])
    args = parser.parse_args()
    base = Path('proof-search/_archive/research-cache/211-rank-two-extensions/old-211-stages.pkl')
    old = pickle.loads(base.read_bytes())['input']
    print(json.dumps([construct(old, cap) for cap in args.caps], indent=2))

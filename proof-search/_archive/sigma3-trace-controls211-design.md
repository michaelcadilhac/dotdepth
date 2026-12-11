# Six-letter controls for the bilateral middle

A compact original-alphabet comparison has source (195,135)'s first coordinate and its true partner as the target on M211. It specializes to fixed pairs in refinements without a saturating prefix. Define A, B, L, R, H and H' as in the [bilateral construction](sigma3-bilateral-trace211-design.md). The six-letter controls use the following wings.

    P = (d H b f)^ω          P' = P d H' b f P
    Q = (e b c d f)^ω        U = P Q b Q
    C = d b H f             C' = d b H' f
    T = Q d Q b Q c Q
    V = P C² P T            G = P' (C')² P T
    X = V^ω                 Y = X U G^ω

As before H ≤Σ₃ H', P ≤Σ₃ P' and V ≤Σ₃ G. At P the repeated block is dHbf, so the sole substitution in P' replaces one complete block. Alphabetic insertions give U ≤Σ₂ V. The polynomial-closure inequality gives X ≤Σ₃ X U X ≤Σ₃ Y. These arguments apply after any finite letter evaluation. In M411 the source, target, projected middle, right stabilizer and unpowered V are 333, 365, 147, 239 and 297.

In addition, P contains every original letter. Writing V=P W, the alphabetic insertion at P gives V ≤Σ₂ V^ω. Indeed V^ω starts with P, ends with P W, and the intervening profinite word uses only the letters of P. Thus U ≤Σ₂ V^ω on the original six-letter alphabet in every refinement. This explains why trying to separate the scalar projections of this U and V^ω cannot exclude the M411 repair. A failed transfer must be a condition on ratings, simultaneous outside factors, or another middle.

Take the original M211 partial action on twelve states and remove the six a self-loops at states 6 to 11. These are precisely the original edges avoided on the surviving source and target paths. The resulting M187 has the fixed true pair (137,32). Taking its disjoint union with the old M211 action gives M395, while using the known M411 cap-4 action as its partner gives M779. In M779 the relevant cap-4 fibers over 333, 147 and 239 each split into a live and dead monitored copy. The true term uses the three live copies. The primary projection still guarantees lifts of all 731 genuine old pairs.

For controls that inspect the changed-middle representatives, make a path of M187 fail if a new a immediately follows a at old state 3, 4 or 5. This gives M297. Also failing when a follows d at state 1 gives M468. The latter excludes active copies of the old shortest special generator aaef, changed middle aabef, and right outside factor dabcef. Other representatives or ratings may repair these pairs.

| Input | X | Y | U | G^ω |
| --- | ---: | ---: | ---: | ---: |
| M187 | 137 | 32 | 32 | 101 |
| M395 | 351 | 192 | 192 | 341 |
| M779 | 613 | 676 | 205 | 421 |
| M297 | 268 | 114 | 114 | 129 |
| M468 | 323 | 115 | 115 | 324 |

The [generator](../../experiments/sigma3_trace_controls211.py) evaluates every displayed term and writes standard input pickles in [the design directory](research-cache/211-bilateral-trace/control-verification.json). The selection order is M187, M468, M395, M779. The nine-letter bilateral case has priority. No graph or terminal-stage conclusion for these controls follows from the evaluations alone.

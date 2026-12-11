# A rank lift for cyclic certificates with stable endpoints

The [cyclic rank certificate](sigma4-cyclic-rank-certificates.md) gives a finite checking rule using a word expansion `h`, shared seeds, and finitely many contextual derivations at each level. The following construction applies the rule through a polynomial sandwich. It gives a strict `Σ₄` example, even with an aperiodic evaluation.

## Lifting through an idempotent power

Suppose `ασ` is aperiodic, `P→K` is derived at level `ℓ`, and the two words are **expansion-stable** through level `ℓ+1`. Here expansion-stable means that both directions of `P↔h(P)` and `K↔h(K)` already have derivations at each of those levels. Assume `h(K)` is nonempty. Put `e=ασ(K)^ω`. Extend the certificate by a fresh variable `X`, with a finite seed of scalar `e`, and set

    L = h(K)
    A = h(X) = X³ L X³ L X³ .

The old expansion stays unchanged. Since `ασ(L)=ασ(K)` and the evaluation is aperiodic, `e ασ(L) e=e`. Hence the new expansion preserves the seed scalar.

At every level through `ℓ+1` add both directions of `X↔XX` and `X↔X K X`. To check these, the target pairs of expansions are `A,AA` and `A,ALA`. In their contexts use the proposed equalities at the preceding rank, together with the old `K↔L`. Every portion that starts and ends with `X` and consists of `X`'s and complete `L` blocks separated by `X`'s is equivalent to `X`. Delete each complete block using `X L X↔X K X↔X`, and contract adjacent `X`'s using `X↔XX`.

The finite occurrence check works as follows.

- Match the first and last `X` at the respective boundaries. The nonempty contexts lie in the class of portions just described.
- For any other `X`, match an `X` with the same adjacency to an `L` block on the left or on the right, or to neither. All three possibilities occur in each expansion. There cannot be adjacency on both sides because each run has at least three `X`'s. Keep an immediately adjacent `L` block intact, then use the equivalence on the rest of the context.
- For a token in a displayed `L`, match the same token offset in any displayed `L` on the other side. The two fixed partial `L` pieces agree exactly. Outside those pieces the contexts start and end with `X` and are equivalent.

All required contexts thus have derivations in both directions. The reverse premises at the preceding level are available by including the same two equalities there. These equalities also derive `X↔A` at every level.

At level `ℓ+1` add `X→X P X`. To check it, compare `A` with `A h(P) A`. For any chosen token except the very last, match the same offset in the first copy of `A` on the right. The left context is identical. The right context on the left ends in `X`. Replace that last `X` by `X P X` at the preceding rank. Then use `P↔h(P)` and `X↔A` to obtain exactly the right context on the other side. For the last token, match the last token of the second copy. The left context on the left starts in `X`, so the same replacement at its start and the old equalities produce the target left context. The lower-level reverse follows from

    X P X → X K X → X

at level `ℓ`. Thus the cycle is sound and yields the directed `Σ_{ℓ+1}` pair `(e,e ασ(P)e)`. The new endpoints are again expansion-stable through level `ℓ+1`. If the old stability assumptions were supplied at higher levels, the symmetric equations for `X` also work at those levels, yielding stability of both new endpoints there.

## A strict Σ₄ instance

Use the fixed aperiodic gate recognizer from the [sandwich-hardness construction](sigma4-sandwich-bound-hardness.md). Take variables `U,V` with `σ`U`=p=(ab)^N` and `σ(V)=p a p`, where `N>0` is sufficiently large that the scalar of `p` is the idempotent value of `l=(ab)^ω`. Expand by

    h`U`=U³,       h(V)=U³ V U³ .

Both scalar values are stable. At every level through four, add `U↔UU` and `V↔U V U`. For the first equation the expansions are `U³,U⁶`. Match their first, last and interior positions by category. Positive-length `U` contexts are equivalent by `U↔UU`. For the second equation the expansions are `U³ V U³,U⁶ V U⁶`. Match the central `V` at its occurrence. On either side of it, match `U` positions preserving whether the context toward the boundary or toward the `V` is empty. Both runs contain each required category. The positive-length `U` pieces are again interchangeable. The finite checks therefore establish expansion stability of both endpoints at all four levels.

At level one use the common-alphabet rule on `{U,V}` from the cyclic certificate. At level two add `U→V`. Match the first and last positions of `h(U)` to the extreme `U` positions of `h(V)`, and its interior one to an interior `U` of the first run. Every nonempty context beginning at a pure `U` power is derivable toward any nonempty word on `U,V` using `U↔UU` and `U→V`. The lower reverse is available from the common-alphabet rule. This is the strict lower insertion `l≤Σ₂ l a l` at the specified scalars.

Now keep additional variables for the literal letters `c,h`, each fixed by the expansion. Apply the rank lift to `P=cU`, `K=cV` to get `X→X(cU)X` at level three. These endpoints evaluate as `d^ω` and `d^ω g d^ω` in the gate construction. Frame both by the literal `h` and apply the lift again at level four. Its scalars are the distinct fixed gate pair `γ(p₀),γ(p₁)` of that construction. The finite rules thus prove a strict comparison at the target level, with no arbitrary-rank formula tests included in the certificate.

This proves productivity at the target level. Extraction of a finite cyclic certificate for every genuine pair remains a separate question.

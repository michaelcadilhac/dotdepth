# Rules used in the counter-example database

The [database](counter-example-database.html) identifies the affected rule and the status of each directed pair. A witness for a terminal omission is a genuine pair excluded by the rule at stopping. The round-bound entries record genuine pairs recovered at a later round. In a rating `(s,F)`, one source of scalar `s` has separate upper witnesses for all scalars in `F`.

## Elementary

Start with the diagonal and `(x^ω, x^ω y x^ω)` for each directed lower `V`-pair `(x,y)`. Close under componentwise products. The examples concern `V=SL` and `V=Π₂` with target `Pol(V)`. The later rounds of the ordinary expansion are separate from this rule. [Elementary Π₂ example and certificate](sigma3-elementary-failure411.md)

## Scalar insertion

Start with diagonals and apply products and the following implication. At an idempotent `e`, if `(e,t)` is an `SL` pair and `(e,r)` and `(e,s)` are already returned, add `(e,rts)`. This rule allows the two flanks to come from independent scalar comparisons. The M31 example and its long-chain extension refute this rule. [Proof and scope correction](trivial-pairs-counterexample.pdf)

## Maximal

The formal construction computes partners in the current expansion. Only maximal `(e,F)` with `e²=e` and `F²=F` are updated by adjoining `F P_E(e,F) F` to `F`. Generate the next expansion and compare consecutive maximal sets. The M138 example misses an update at a nonmaximal full idempotent. [Full computation](_archive/unified-research-handoff-2026-12-01.md#51-m138-the-formal-maximal-only-iteration-is-incomplete)

## Printed

Printed Algorithm 1 updates every expansion element whose first coordinate is idempotent. Its test does not require `F²=F`. It uses the scalar projection of the lower partners. The all-element theorem for `Π₁ → Σ₂` excludes missing pairs, while M60 establishes false positives. [M60 report](_archive/unified-research-handoff-2026-12-01.md#52-m60-first-coordinate-idempotence-is-insufficient-for-soundness)

## Ordinary

Update every full idempotent `(e,F)` by replacing `F` with `F ∪ F P_E(e,F) F`. The lower `Π₂` query is on the current expansion alphabet and `P_E` projects each partner to its scalar. Generate from the replacements and stop on equality of consecutive same-anchor rating downsets. [Exact rule and all-stage omissions](sigma3-ordinary-terminal-counterexamples.md)

## Unpadded

Start with all diagonal entries and both local tables from initial unpadded scalar `BΣ₂`-pointlike batches. Saturate by heterogeneous lower aggregation, full upper feedback, and the iterated supported padded transfer of both tables. Previously derived nonsingleton ratings are not letters in the unpadded scalar seed computation. [Exact rule and flagged-clock omission](_archive/sigma4-unpadded-scalar-terminal-counterexample.md)

## Binary and proper alphabets

One rule starts with diagonals and at each round substitutes certified pairs into any valid `Σ₄` comparison on at most two macroletters. A second rule computes the exact pair graphs of all proper subalphabets and closes their union under products. Both yield only diagonal pairs on the ternary M1157 input. [Both rules and their limits](_archive/sigma4-nonuniversal-proper-alphabets.md)

## Bare cyclic

Use one finite expanding token library with identical-token matches to certify comparisons as its words grow. Keep products and comparisons with genuinely shared intermediate witnesses. The rule preserves unbounded packing by a given regular factor language. This prevents a genuine comparison in the good/bad token streams. Nested substitution of already certified pairs is a stronger rule. [Certificate definition](_archive/sigma4-cyclic-rank-certificates.md) · [Terminal packing proof](_archive/sigma4-cyclic-terminal-packing.md)

## Marked cuts

For each marked factorization of a fixed source, take the product of the lower possibilities on its gaps with the fixed scalar values of its marks. The exact pointwise upper set is the intersection over every such factorization. The proposed finite cutoff replaces that intersection by one over cuts with bounded degree. The fixed-parser example refutes a uniform pointwise degree bound. Capped-counter examples give a graph-level lower bound. [Definitions and separation proofs](_archive/sigma4-marked-cut-pointwise-obstruction.md)

## Idempotent lifting

The proposed general implication is that every `Σ₂` pair with an idempotent target lifts along a surjective morphism of finite aperiodic monoids to a pair with an idempotent target. M9 and M10 refute the implication. The example is a counterexample to a proof step for pair computations. [Proof](_archive/pdf/modified-expansion-sigma3.pdf)

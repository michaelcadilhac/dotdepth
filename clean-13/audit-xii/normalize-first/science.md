# Paperman XII · Normalization before enumeration

The [baseline](baseline/paperman-xii.tex) is 8c938717. This continues the [scientific check](../concise/science.md#integrated-check) and [inventory](../concise/inventory.md), superseding only the order of [normalization and enumeration](../projections/science.md#projection-normalization-and-reduction) and the output convention.

Normalize the input once, retaining its original vertex set $V_0$ inside the resulting $T$. By Lemma 3.3 each original realization extends and every normalized realization restricts correctly. Thus the desired set consists of $t|_{V_0}$ for all successful full maps $t$ on $T$ under the input morphism. Added parents can have arbitrary candidate values. Distinct successful maps may give the same restriction.

For each $t$ separately Lemma 3.5 preserves realizability upon reduction to $t'$ by restoring deleted copies in reverse order. A realization of $t'$ supplies a lift to the product image, and forgetting the extra coordinate in a successful lift recovers $t'$. Each lift stays reduced. The two enumerations are finite, and no lift means failure for this $t$. Keep $t$ for output since reduction can delete original vertices. Normalization preserves ordinary trees. Both [decisions](../x1-agreement/science.md#decisions-and-examples) still test only reduced lifts with the same product-image bounds.

## Integrated check

The [diff](paperman-xii.diff) applies with zero fuzz and reproduces the [source](../../paperman-xii.tex) at c9fc4881. Only lines 348 and 356 changed. I checked both on [page 6](../../paperman-xii.pdf#page=6) of PDF 5b4dc5d3 against the [brief](PROJECT-BRIEF.md). The first normalizes once and reduces separately for each full candidate. The second retains exactly those candidates with a successful lift and returns their restrictions as a set. The ordinary radius at 465 and general stopping rules at 549 still apply to reduced lifts. The pairs at 475 and 558 and common-root stars at 560 consequently use the original vertices and input morphism. The focused expert-note check passes.

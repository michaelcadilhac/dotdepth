# Complete proof v16 · final scientific check

**Verdict.** The page 2 clarification resolves the ambiguity between generation and realization. The [v14 complete-proof verification](complete-v14.md) and [v15 follow-up](complete-v15.md) carry forward under the same hypotheses and [source checks](../reviews/complete-proof/sources-v14.md). No proof obligation remains open in this review.

| Frozen item | SHA-256 |
| --- | --- |
| [Source](../versions/v16/complete.tex) | 37fe4b3d02f3bf9906b25f31a0b98a3274da4c9a6a21bda0a4769bbe3580f9ff |
| [PDF](../versions/v16/complete.pdf) | 2ba93b017d89c23933af78af645f20c451adba12b866fd7ac41cbbc9ced8c38e |

I compared the complete source diff and all 15 rendered pages with v15. Only the [preview before Lemma 1.7](../versions/v16/complete.tex#L219-L234) changed. It renders correctly on page 2. The statements, proofs and algorithm are unchanged.

The two closures cover $D_{T^+}^{-1}(p)$ and $D_S^{-1}(m)$ for the [generated relations](../versions/v16/complete.tex#L295-L322). This distinction matters in [Example 3.4](../versions/v16/complete.tex#L537-L551). For a target with one level-one edge to a leaf, its doubled tree admits the realization $(\varepsilon,a,a)$ with idempotent image $p=(0,1,1)$ under maximum. The multiplicity bound rules out a further increase, so only diagonal tuples are generated there. The first fiber is empty and [Lemma 3.5](../versions/v16/complete.tex#L571-L596) forces its covering neighborhood to be empty as well.

For either oracle, inseparability gives points agreeing on the Boolean base. Applying (2) separately gives roots generating the respective tuples with equal $(\omega+1)$-powers in $P$. [Lemma 3.7](../versions/v16/complete.tex#L665-L753) retains the premise and permits a different middle. When this premise is also generated at $v$, [Lemma 2.5](../versions/v16/complete.tex#L455-L485) gives the output at $vh$ with the power preserved in every context, as required by [substitution](../versions/v16/complete.tex#L799-L822). This verifies the changed wording at the researcher complete-proof stage.

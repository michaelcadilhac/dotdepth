# Complete proof v23 · preservation of §3

**Verdict.** The revised order preserves the v21 mathematics and the researcher complete-proof standard. No new dependency, missing witness or open proof obligation arose in the affected passages.

| Frozen item | SHA-256 |
| --- | --- |
| [Source](../versions/v23/complete.tex) | 50b3c8f9b20d6c9216f88cc43b14e08f8ada363342336f4def558578d49044fb |
| [PDF](../versions/v23/complete.pdf) | abe36dff63e02d40f12c72ac3804b95399f7bdea719b2263e28d035330eed137 |

Both hashes match the active files. I compared the source directly with [v21](complete-v21.md), limiting the scientific check to §3 and its affected uses. The v22 typesetting intermediate was outside this comparison. All 30 formal statement blocks and both examples are preserved verbatim under reordering. All 47 labels remain and references resolve. I inspected the six changed pages in the 15-page PDF, pp. 5–9 and 13. The page transitions preserve the induction hypothesis, the end of the merge argument and the product calculation.

- **[Opening and scope](../versions/v23/complete.tex#L480-L543).** Theorem 3.1 concerns a fresh edge of multiplicity one at a fixed root. Corollary 3.2 uses that same root throughout on input trees. Example 3.3 still shows why arbitrary multiplicities require care. The [reverse inclusion](../versions/v23/complete.tex#L938-L942) and its [conclusion](../versions/v23/complete.tex#L1311-L1315) both refer to Theorem 3.1. Section 4 proves it independently of the computation.
- **[Joint induction](../versions/v23/complete.tex#L540-L611).** Proposition 3.4 computes the image for every tree satisfying $(*)$. Lemma 3.5 inherits its hypotheses and gives coverage and (2) for each requested tuple. Lemma 3.6 justifies induction on calls, including the extra requests on $T^+$ at higher levels. [Lemma 3.7](../versions/v23/complete.tex#L653-L757) gives the same output set for each fixed premise, edge and position, allowing a changed middle. The higher test still uses $(m,p)$ in that order. Finite generation completes the image part only.
- **[Substitution](../versions/v23/complete.tex#L759-L792).** Multiplication maps sequences over the finite alphabet $K_T$ to $K_T$, accepting at $t$ and sending the empty sequence to the unit. The power concerns the substituted word $w$. Each merge contribution uses its own premise's root entry and preserves both guarantees by restriction. [Recovery, ordered replacement and compactness](../versions/v23/complete.tex#L794-L872) retain the [verified argument](complete-v20.md). Both conclusions are explicitly closed before Example 3.8.
- **[Theorem 1.4](../versions/v23/complete.tex#L910-L917).** The proof resumes with the original morphism after the example. It forms $(\mu,\delta)$ onto its image before the tuple monoids, then uses Proposition 3.4 and Corollary 3.2. Every realization has an augmented image and projection at every vertex preserves the same realizing words. This recovers exactly the original images. The [single-edge deduction](../versions/v23/complete.tex#L182-L193) and [uniformity statement](../versions/v23/complete.tex#L1325-L1341) keep their inputs and conclusions.

The [previous verification limits](complete-v20.md#consequences-and-limits-of-this-check) carry over.

# Scientific recheck of v72

I compared the [v72 source](../versions/v72/paper.tex) with [v71](../versions/v71/paper.tex) and inspected [PDF](../versions/v72/paper.pdf) pp. 13, 17, 19–20, 25 and 27–28. Both changes agree with the proofs. No scientific objection remains in this scope. The [v71](overview-v71.md), [v70](overview-v70.md) and [v69](overview-v69.md) checks cover the earlier revisions.

**Equation (1).** The [reminder on p. 19](../versions/v72/paper.tex#L1804-L1816) correctly locates the premise at the idempotent root \(h\) and the middle at \(z\) with \(h\le_k z\), as in [Definition 5.4](../versions/v72/paper.tex#L1217-L1235). A successful comparison gives roots \(v,z\) with \(z\le_{k-1}v\) for \(k>1\) or equal \((\omega+1)\)-powers of their base images for \(k=1\). [Lemma 6.5](../versions/v72/paper.tex#L1893-L1949) recovers the same premise at \(v^\omega\) and allows the middle to change.

**Labels on p. 25.** The [paragraph after Lemma 7.4](../versions/v72/paper.tex#L2408-L2458) defines \((\beta(v),t)\) before using idempotence. For a common idempotent label \((c,t)\), each \(v^\omega\) has image \(c\). The class also contains all nonempty products of the factor roots and their limits. Equation (3) thus supplies one idempotent \(h\) for the whole class, even if \(\beta(h)\ne c\), as in [Lemma 7.9](../versions/v72/paper.tex#L2744-L2759). The separate refinement for \(L\) supplies one \(v\in L\) per piece as required by [Lemma 7.8](../versions/v72/paper.tex#L2637-L2657).

| Frozen file | SHA-256 |
| --- | --- |
| Source | `a2d73d0ccd74bed3401560d4341fc900ce21d3a5ebcffae3ca2057f024fac03d` |
| PDF | `c479acb9e4460f04654a208d97cc12038906bfabc0a53bb81a589ecfcb999983` |

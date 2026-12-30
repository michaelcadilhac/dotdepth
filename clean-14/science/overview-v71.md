# Scientific recheck of v71

The [v71 source](../versions/v71/paper.tex) differs from [v70](../versions/v70/paper.tex) in two passages. I checked both against the proofs and inspected [PDF](../versions/v71/paper.pdf) pp. 5, 11 and 20. Both revisions are accurate. The [v70](overview-v70.md) and [v69](overview-v69.md) checks cover the unchanged material within their respective scopes.

**Merge on p. 5.** The [revised sentence](../versions/v71/paper.tex#L414-L429) locates the merge at an idempotent root \(h\) generating \(p\). [Lemma 6.5](../versions/v71/paper.tex#L1892-L1948) gives \(emf\in R_\rho(h)\), so the middle is generated at some \(z'\) with \(h\le_k z'\). The two roots may differ. Since \(p^2=p\), both flanks are idempotent and \(e(emf)f=emf\).

**Covering on p. 11.** [Remark 4.5](../versions/v71/paper.tex#L998-L1042) retains the hypotheses of Theorem 1.1 and \(j\ge1\). Each cover member may miss a different \(Y_i\). Failure requires a single \(u\in\overline X\) with a witness above it in every \(\overline{Y_i}\), exactly what the tree with one edge per \(i\) checks. The proof still handles empty languages and the empty list.

| Frozen file | SHA-256 |
| --- | --- |
| Source | `0bd6897a8ec636c9c9dc8ac1dfca6742dd15d0a3d34343727ec1336a9ac12667` |
| PDF | `87dedbfef37ffff8de1dbaa7f94419236b78b5e066d293e2a89e73a81a0eaaed` |

# Paperman XII · Least depth at each precision

[Brief](brief.md) · [TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Baseline](baseline/) · [Scientific record](science.md)

## Change

This integrates [alternative I](../uniform-witness/transfer.md) from the search following the [one-witness revision](../uniform-witness/README.md). In §3 the proof of simultaneous generation now fixes the witness condition at $\alpha=\lambda_m$. For each $j\ge m$ it chooses a factor of least depth for $\lambda_j$ among factors without a witness. The limiting idempotent and one sufficiently late choice allow the proof to finish by pointwise transfer.

The uniform idempotent refinement and its proof have been removed. The profinite factorization theorem and proof, the numerical calculation, the tree application, and the later sections are unchanged. The same bound $N2^N$ applies.

## Review

Two proof auditors checked the proposed route in the preceding research round. The student and argument reader independently preferred it to the alternatives. For integration the `tcs_scientist` verified the argument before editing and [checked the actual revision and later uses](science.md#verification-of-the-written-revision). The `tcs_writer` alone edited the manuscript.

A fresh `tcs_auditor` attempted the result from the hypotheses, then checked the written proof and application against the patch. In the initial attempt a stronger witness condition raised the question of convergence of the witnesses for the smaller factors. At line 212 such a witness serves only to force a failed inclusion. The outer induction supplies the entire Cartesian power at the factor itself in line 226, so convergence of those earlier witnesses is unnecessary. No repair was requested.

The returning `tcs_argument` reviewer checked lines 162–237 and PDF pages 3–5. The proof fixes the witness condition before varying the depth and makes one late choice before introducing the context. The proof of simultaneous generation fits on page 4 and the application starts on page 5. No further progression changes were requested.

A fresh `tcs_student` read all nine rendered pages of `ea0d4a8a` in sequence and checked the corresponding source `163b7901`. The student reconstructed simultaneous generation and the later rank, common-root, traversal and compression arguments. The student also recovered the decision procedure before reading the termination proof and checked the applications to separation and covering. The expert note required no repair.

## Artifact checks

The `tcs_build` profile used the [project build](../README.md#final-revision-and-build). The log had no warnings, unresolved references or box diagnostics. The PDF passed qpdf. The coordinator inspected the revised pages, checked the source outside the two affected passages and verified that applying the patch to the baseline reproduces the final source byte for byte. All assignments used the installed named profiles without substitutions.

| Measure | Baseline | Revised |
| --- | ---: | ---: |
| A4 pages | 9 | 9 |
| TeXcount text words | 4,607 | 4,578 |
| TeXcount text words in §3 | 1,284 | 1,255 |
| Displays | 27 | 26 |

The trial passage had suggested a saving of 42 words. The final text keeps the choice of morphism and the argument at each fixed coordinate explicit, saving 29 text words and one display.

Source SHA-256 `163b7901d42cc1471b88c348dc4c60e022e586a9e2b08cbb2d975db3af621171`

PDF SHA-256 `ea0d4a8a1b04bb6d55d37a1a687b2f5760ed30315ca92400b3d83fe4109eddb1`

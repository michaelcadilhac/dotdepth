# Paperman XII · Exponential multiplicity bound

[Brief](brief.md) · [TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Baseline](baseline/) · [Diff](paperman-xii.diff) · [Scientific record](science.md) · [Bounded duplication lemma](bounded-duplication.md)

## Scope

The [previous version](../space/README.md) is the baseline. The author approved this proof after the proof search and independent comparisons. The integration changes the multiplicity paragraph in §2 and the proof in §3. The profinite factorization theorem with its proof and the source of §§4–6 are unchanged.

The new proof works with the requested labellings themselves, including repetitions at a cut. When two flanks per label are needed, returning to the flank set reduces the size of the displayed middle factor by at least one. The bound in (2) lets the induction ask for twice as many entries. The whole tuple transfers to one idempotent before the merges. The §3 entry on groups of equations in the earlier writing guide ONE-TO-MANY.md describes the superseded proof.

Both decision procedures can search larger finite sets because generation now admits $N2^N$ copies per type. The input reduction still keeps at most $N$. The separate lemma recovers a square bound at the expense of another argument. No step of the manuscript uses it.

## Verification

The named TCS-writer profiles were used directly. The preceding proof search supplied the independent comparison of proposals.

* The `tcs_scientist` profile established the argument and verified the written proof, its quantifiers and downstream dependencies on both readings. The `tcs_writer` profile alone edited the manuscript.
* The `tcs_auditor` profile first derived the strengthened assertion independently from the baseline lemmas. The audit at `0d2b564d` verified the strict decreases and exact transfer, including the case $N=1$. The auditor checked the bounded duplication record separately. The final check at `58db5ac0` verified the direction of the change in the middle factor, the common old labelling and the equation references.
* The `tcs_build` profile ran the [project build](../README.md#final-revision-and-build). Conventional numbering resolved a duplicate hyperlink destination in the first rendering. The final PDF passed qpdf. The log has no warnings, unresolved references or box diagnostics. Equations (1), (2) and (3) have distinct targets on pages 3, 4 and 6. The coordinator inspected all nine pages and verified that applying the diff to the frozen TeX reproduced the revised source byte for byte.
* A fresh `tcs_student` read the final rendering at `7b21d380` independently. The reading resumed in the same context after connection interruptions. On pages 1–6 the reader recovered joint splitting, condition (2), the comparison of limits in the factorization theorem and the exact transfer of all flanks in the larger induction case. The reader also recovered the distance argument for the finite tests.
  On page 7 the student recovered the rank decreases, the common root and the reason for repeating the traversals. The student completed the reading of pages 8–9 in TeX, checking compression and the reachable part of the finite passing set. The complete reading passed at expert-note level. Visual inspection of the final two pages was by the coordinator.
* A second independent `tcs_student` read all nine pages from the TeX and extracted PDF text. The reader reconstructed the use of attachment in comparison trees and bounded replacements and the different stopping arguments. No repair was requested by either student. No profile substitutions were made.

## Files and measurements

The [first review diff](reading.diff) and [final diff](paperman-xii.diff) both apply to the same [saved baseline](baseline/paperman-xii.tex). No manuscript typography or page geometry changed.

| Measure | Before | After |
| --- | ---: | ---: |
| Pages | 9 | 9 |
| TeXcount text words | 4,771 | 4,713 |
| Inline formulas | 832 | 823 |
| Displays | 24 | 25 |

Final source SHA-256 `58db5ac0623c1a41240bcc06c13aee06e085e04d204da4df19b496911af7011b`

Final PDF SHA-256 `7b21d380dab8a91375d56e701a420744999f825297bc0151f2288c7144ac600d`


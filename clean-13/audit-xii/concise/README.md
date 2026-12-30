# Paperman XII · Expert-note revision

[TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Brief](PROJECT-BRIEF.md) · [Inventory](inventory.md) · [Scientific checks](science.md)

## Scope

Keep factorization in the product of profinite words and a finite monoid, with the word first. Keep agreement on the base languages throughout. Shorten Equal ends, Factors with a common idempotent limit and the varying-base calculation. Elsewhere the revisions concern notation and its uses. The bounds, hypotheses, algorithms and order of the results are unchanged.

| TeXcount text words | [Before X1](../x1-agreement/baseline/paperman-xii.tex) | [Before tightening](baseline/paperman-xii.tex) | Revised |
| --- | ---: | ---: | ---: |
| Lemma 2.6 | 110 | 135 | 116 |
| Corollary 5.1 | 159 | 188 | 154 |
| Varying bases in §6 | 84 | 153 | 94 |
| Three passages | 353 | 476 | 364 |
| Complete note | 5,801 | 5,990 | 5,878 |

The counts use the change in TeXcount's text total when each passage is omitted. The two results include statements and proofs, excluding their headings. The varying-base passage runs from the end of the product reduction to the convention on normalized trees. The [previous PDF](baseline/paperman-xii.pdf) and the current one both use 11 pages.

## Checks

This revision used the installed TCS-writer profiles at `32a693f` without substitutions. The sole `tcs_writer` updated the TeX and inventory. The continuing `tcs_scientist` checked the proof obligations before editing and then the actual revision.

The factorization product uses $N$ and the morphism of Theorem 2.5 has target $M$. In Lemma 5.4 the product component is $N=K_U$. The cardinality $|K_S|$ now appears directly, including in $C=|K_S|2^{|K_S|}$. The two context sets in Growth are $P,Q$. The symbol $L$ and its indexed variants denote languages.

The returning `tcs_auditor` verified the new source and diff. The auditor had seen the earlier Equal ends proof. The bound of twice the number of parts, simultaneous extraction of both contexts and the induction on generated factors were all recoverable. In §6 the class count gives a bijection by powering preimages. The separating syntactic product guarantees termination of the search. The auditor traced the cardinalities and product restriction through both algorithms and found no gap.

The same `tcs_student` who [read all eleven pages of the baseline](../x1-agreement/README.md#review-at-the-expert-note-stage) checked the affected passages in order on the revised PDF, their next uses and the shifted page breaks through page 11. This focused reading found the two limits in Equal ends, the decrease and the common idempotent in Corollary 5.1 and the two input alternatives in §6 recoverable. The distinction between the finite monoid and the cardinality was clear. No repair was requested.

## Artifacts

The `tcs_build` profile ran `latexmk -norc -pdf -outdir=build/concise -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex` from the source directory. The final log was clean. The published PDF matches the build byte for byte and passes `qpdf --check`. The coordinator inspected the pages, checked that all 84 internal links resolve, confirmed that the 50 source labels and three external links were retained and applied the diff in both directions with zero fuzz.

| File | SHA-256 |
| --- | --- |
| TeX | `8c938717a4a67b25e212b9412dc8ebdbb964326f9700e724757fb9ebe9d8125d` |
| PDF | `b4d298dd1783ba21d072f6f00df4d3b50da4eb39ca066173f482390db445612f` |
| Diff | `124940341200e712c9b777aaee1e72358bd75c8c183c6d7d94b93bb8882be785` |

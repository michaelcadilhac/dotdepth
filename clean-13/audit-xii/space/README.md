# Paperman XII · Representative cases

[Brief](brief.md) · [TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Guide](../../ONE-TO-MANY.md) · [Baseline](baseline/) · [TeX diff](paperman-xii.diff) · [Guide diff](ONE-TO-MANY.diff) · [Scientific record](science.md)

## What the text can omit

* In §1 the intersection at a single profinite word supplies the construction needed again in the splitting proof, in compression and in covering. The proof of splitting still chooses one maximizing cut for the whole block.
* In §3 a single continuation shows how to split a request. For distinct parents one direction of reachability suffices, with the prefix of the source and suffix of the target. Exchanging the indices handles the reverse direction. Siblings still need their own reason. One calculation of the merged coordinate suffices since the same factorization restores every untouched entry.
* In §4 a single comparison and a single source occurrence show how to realize the middle. The product has one factor per affected source branch even if several branches have the same image. One insertion calculation in arbitrary contexts applies at each factor. The same induction on distance now gives language inclusion for use in both decisions.
* In §6 the reader follows one traversal in one realization, one deleted level on a common subsequence and one top vertex mapping to a joined root. Independent matches give a map of the whole block because all joined roots reach one another. The two cases for the limiting representative have different proofs.

These are changes to the presentation. The proof still solves all requests at a common word. The number of branches that can be appended by attainment remains bounded by the number of distinct labels of their type. Neither the decision procedures nor their bounds changed.

## Checks on the first rendering

The sole manuscript editor was `tcs_writer`. The [first revision](reading.diff) gave source `2e146d35` and PDF `50630f0d`. The independent `tcs_auditor` reconstructed the obligations from the baseline before checking the guide and revised proof. The guide now specifies the attainment bound $N$ wherever “the multiplicity bound” might also suggest the generation bound $N^2$. The auditor cleared the revision and guide at `4ca60552`, including the two directions for a pair of equations, the common product root, thresholds, compression and the use of language inclusion in the search.

The `tcs_scientist` verified the [omitted calculations](science.md) and identified a possible unrestricted reading of “every merge passes” in §§4 and 6. Only members of $F$ are meant. The independent `tcs_argument` reader in progression mode recovered the argument, then checked the baseline and guide. The reader favored making the single choice of maximizing lift explicit in §3.

The fresh `tcs_student` read all nine rendered pages independently, recovered the joint transfer, common product and termination argument and found no missing inference at the expert-note stage.

## Final checks

The writer changed lines 159, 292, 332 and 416. The revised text selects one maximizing lift, confines the claims about passing to members of $F$ and distinguishes the finite input word from the resulting profinite witnesses. The scientist and proof auditor checked these changes and found the scope issue resolved. The student and argument reader checked pages 3, 6, 7 and 9 again and cleared the final text. The other pages have identical 72 dpi renderings to the first build.

The `tcs_build` agent ran the [project build](../README.md#final-revision-and-build) twice. Both PDFs passed qpdf and the logs had no unresolved references, warnings or box diagnostics. The coordinator inspected all pages and the four pages affected by the local repairs. The six named profiles were used directly without substitutions. This is a focused expert-note revision.

| Measure | Baseline | Final |
| --- | ---: | ---: |
| TeXcount text words | 5,034 | 4,771 |
| Inline formulas | 857 | 832 |
| Displays | 24 | 24 |
| Pages, unchanged typography | 9 | 9 |
| Text height on page 9 | 210 mm | 120 mm |
| Writing guide, whitespace-delimited words | 1,682 | 977 |

The count includes tightening the prose accompanying the representative calculations and reusing the same argument across sections. Sections 3 and 6 account for 91 and 119 of the 263 words saved. The final page measurement uses the top and bottom of the body text from `pdftotext -bbox-layout`, excluding the running head and page number.

| File | Final SHA-256 |
| --- | --- |
| TeX | `2343eeb62aaf71f5fa86e421ee397d959d6d8758c36807d1a32bcc6df4fd5e0a` |
| PDF | `8658214f3c672fe92243de6cffb8f42b3a63aea33c25fafa3aa560e5272ace9d` |
| Guide | `4ca60552958453d6cf565a63f76dd0f5895a2acc532f561e536edf75cb9c5253` |

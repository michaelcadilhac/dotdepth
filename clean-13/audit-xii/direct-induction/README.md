# Paperman XII · Direct induction in the profinite toolbox

[Revised note](../../paperman-xii.pdf) · [Source](../../paperman-xii.tex) · [Unified diff](paperman-xii.diff) · [Side-by-side statements](comparison.pdf) · [Comparison source](comparison.tex)

[Brief](PROJECT-BRIEF.md) · [Scientific record](science.md) · [Inventory](inventory.md) · [Previous review](../adopt-c/README.md) · [Previous source](baseline.tex) · [Previous PDF](baseline.pdf)

## The change

The diff starts from the immediately preceding revision, C. Only Equal ends and Generators above a product change. At a repeated end the label can come from the end itself or require the intervening product. Lemma 3.2 now generates the labels needed for that distinction. Corollary 3.3 fixes the coordinates that must agree, then chooses a single sufficiently fine projection for the induction on depth. Both outer children have smaller depth, so the lemma applies to the whole ternary product. Its factors have a common idempotent image. This explains why their labels suffice even when the factors need not multiply to the original element.

The set of failing factors and the least-depth choice at every refinement disappear. The corollary retains both kinds of pairs. Failure of attachment, simultaneous attachment, the bound and the two decision procedures are unchanged. The depth and choice of projection enter the correctness proof alone.

## Which version is in the comparison?

The left column uses the [source](../modular/baseline.tex) and [PDF](../modular/baseline.pdf) whose MD5 digests match the [recorded delivery](../structured/README.md#delivery) of the latest [EXPERT-NOTE.md](../structured/EXPERT-NOTE.md) integration. The archived attachment matches the supplied file byte for byte. At that stage Finite separation was Lemma 3.1, Profinite factorization forests was Theorem 3.2 and Equal ends was Lemma 3.3. The [comparison](comparison.pdf) aligns the two results by name and retains each original number. The statement of Equal ends in the historical source is identical to the one in revision C. The forest theorem has the same mathematical content in both columns. In the earlier source the convention about continuity is stated before it.

## Review

TCS-writer revision 32a693f. The integration used the previous independent comparison of proposed proofs, followed by new checks on the manuscript. Reviewers began in separate contexts without prior verdicts. No profile substitutions.

* The scientist (tcs_scientist) checked the approved mathematical change before writing, then checked the integrated proof and its later uses, the diff and the historical comparison. The [record](science.md) includes detailed proofs and the distinct roles of the finite observations.
* The writer (tcs_writer) integrated the two passages, retained the limit before the split of a label, made explicit the choice of coordinates and the common idempotent image, and traced the [affected definitions](inventory.md).
* The auditor (tcs_auditor) independently reconstructed both statements before receiving the proofs. The subsequent check accepted the actual text through Failure of attachment and the numerical argument. The observation that the projection is constant on the closure of positive products over the smaller-depth set follows directly from idempotence and preservation of limits.
* The argument reviewer (tcs_argument, progression) reconstructed the proof in context. One uniform choice of projection precedes the induction. The initial choice of the repeated end and the loss of a label at that end explain both the joint flanks and strict growth. The optional reminder that the smaller-depth set is for the current factor is implicit in the application of Theorem 3.1.
* The fresh student (tcs_student) read all nine rendered pages in order and checked the source and PDF hashes before and after the reading. The student reconstructed the split over the limiting blocks, the difference between the two kinds of labels and the joint flanks in Failure. The distinction between the finite searches and the bounds proving termination was clear through §6. No required repair remained.
* The build profile (tcs_build) compiled both documents with pdfLaTeX 1.40.29, using separate output directories. The final passes had no errors, warnings, unresolved references or box diagnostics. The coordinator checked the rendered comparison and manuscript page 4. All 78 uses of references resolve among 46 labels.

## Length and verification

| Measurement | Immediately before | Direct induction |
|---|---:|---:|
| Manuscript pages | 9 | 9 |
| Rendered lines for the two results, including proofs | 24 | 23 |
| Joint height in baseline distances at manuscript width | 24.73 | 23.42 |
| TeXcount prose words in the two results | 278 | 299 |
| Manuscript prose words | 5,136 | 5,157 |

The prose count excludes mathematics. Only page 4 differs in the text extracted with pdftotext in layout mode. The unified diff was applied with zero fuzz to the previous source, then tested in reverse. Both results were byte-identical to their targets. The manuscript geometry, font, and spacing settings are unchanged.

| File | SHA-256 |
|---|---|
| Previous TeX | 41aad033ce9a27ebd2160ab1dd7beaaad2739a05bf526e3efda99c31e20aec3d |
| Delivered TeX | e7ef9157b585e6e889094dfedf1ab7b14b751adaaa756323eb22d04de875fc46 |
| Delivered PDF | db59469e6fa7ada1b77abb2117423a6bc9ae0bb21f48612dea2e809c8c6e86ce |
| Diff | 4ce00b0fae87599ca16324503099f9ad631771170de114d797f5b9e039aa6826 |
| Comparison PDF | 7ae5262f86aca8bdf645c4ecb96d215930e156b490760a32ac199e9bde526a61 |

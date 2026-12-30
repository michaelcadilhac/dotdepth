# Paperman XII · Lifting and the profinite toolbox

[TeX](final/paperman-xii.tex) · [PDF](final/paperman-xii.pdf) · [Patch](paperman-xii.diff) against the [input](baseline/paperman-xii.tex) · [Original PDF](baseline/paperman-xii.pdf)

This is a focused expert-note revision of the [two remaining progression observations](../ordinary-direct/README.md#resolution-of-the-readings). See the [brief](PROJECT-BRIEF.md), [inventory](inventory.md) and [scientific record](science.md). The installed TCS-writer revision was `32a693f`. The assignment used `tcs-writing`, `mathematical-exposition` for progression and `mathematical-typesetting` for compilation.

## First reading

The input TeX has SHA-256 prefix `1acdd71d`. The `tcs_scientist` checked the prerequisites against the continuing record. The `tcs_writer` moved the corollary to follow Equal ends, moved the lifting application to the opening of §4.1 and adjusted the opening of §5. The [first source](reading/paperman-xii.tex) and its [rendering](reading/paperman-xii.pdf) are preserved with the [first patch](reading/changes.diff).

* The [scientific check](reading/science-v1.md) found no missing hypothesis. The moved proof needs only the product of the profinite words with one finite coordinate, finite-coordinate convergence, closed graphs, Theorem 2.5 and Lemma 2.6.
* An independent `tcs_argument` read in progression mode through §5 and the relevant uses in §6. The placement of the common parent was clear. Presenting the weaker lifting comparison first could suggest that it was the premise of the generation rule. The reader also wanted the reason for excluding both sets in Corollary 2.7 to be apparent at its application.
* The `tcs_build` profile compiled the note twice with pdfLaTeX. The first integrated PDF stayed at 15 pages but a single line of the proof of Corollary 2.7 appeared at the top of page 3.

## Delivered revision

The [follow-up diff](final/recheck.diff) shows the three local changes since that reading and the removal of an obsolete forced page break. The proof of Corollary 2.7 now finishes on page 2. Section 4.1 on page 3 starts with the actual hypothesis at the common parent and connects the weaker comparison to §6.6. Lemma 5.3 on page 6 distinguishes the use of each exclusion. One rules out attaching twice as many copies at the selected factor. The other yields strict growth of setwise factors. The independent progression reader rechecked these passages in context and found both concerns resolved.

The [wording before the page adjustment](wording/paperman-xii.tex) gave a [two-line page](wording/paperman-xii.pdf#page=15) before the forced break at §8.7. Removing that break kept the heading with Lemma 8.12 and restored the 15-page format. The extracted pages 1–14 are identical in these two renderings. The coordinator checked the changed passages and the final page visually. No change was made to the typography, bounds or algorithms.

The delivered TeX is `a0591b548b50` and the PDF is `fc23b545a2af` (SHA-256 prefixes). The 47 theorem, lemma, corollary and definition environments are identical as a collection, including the statement of the relocated result. Its proof also agrees byte for byte. The proof of Failure of attachment is the only proof whose wording changed. TeXcount's body count went from 8,449 to 8,536 with the same 67 heading words. The installed counter emitted two Perl precedence notices. The two-pass pdfLaTeX build has no remaining warnings or box diagnostics. All 168 references resolve among 68 labels. Applying the unified diff to the frozen TeX with zero fuzz reproduces the delivered source.

All four profiles were instantiated by their installed names, without substitutions. This was a focused revision for progression and mathematical continuity. There was no fresh whole-paper review or proof search.

The scientist checked the revised argument and its dependencies in the [final scientific reading](science.md). No open objection remains within the requested scope.

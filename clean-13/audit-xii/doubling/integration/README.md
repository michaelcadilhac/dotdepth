# Paperman XII · Attachment by doubling

[Expert note](../../../paperman-xii.pdf) · [TeX](../../../paperman-xii.tex) · [Unified diff](paperman-xii.diff) · [Frozen source](baseline.tex) · [Scientific record](science.md) · [Complete proof](../submonoid.md#complete-argument)

## Scope

This revision integrates the local submonoid argument into §§2–3 of the [expert note](../../README.md#brief). The baseline is the file in the working tree immediately before editing, MD5 `71fe85f09e5f79200575b19c2deb89cb`. The only preamble change is the relational arrow from the [authors' notation](../../../../src/main-flawed.tex#L385-L391).

Section 2 distinguishes closure under products from the factorization of a given labelling at a prescribed cut. The former gives relational morphisms of monoids. The latter gives the equality defining a powerset morphism for generation with a singleton root block, and for permission with any root block. The term *powerset morphism* is local to the note. Closed graph refers to preservation of membership under limits.

Section 3 uses the underlying semigroups for the abstract relations. Finite transfer needs only a finite target and closed graph. Factorization and the rank calculation use equality of setwise products. The submonoid consists of pairs allowing simultaneous attachment in a fixed finite class. Each requested list may use its own common witness. The factorization lemma fixes one idempotent before the precision for transferring a list of twice the length is chosen.

## Independent checks

The scientist verified the [selected proof](../submonoid.md) before writing. The auditor first attempted the claims independently. The step still to check after that attempt was how to use one end twice. In the written proof, the two limiting values belong to a common inclusion chain. Taking the larger suffices. The strict rank inequality uses transfer in the surrounding product at the original element, without an inclusion between the values at a factor and the whole product. The auditor cleared both arguments, the identity conventions, the multiplicity bound and the uses in §§4–6.

The reference reading used source MD5 `2a4b169232015f32eb5d474a2352d747` and PDF MD5 `2a4e7c99f8756bb1047d58581cd96f26`. The readers returned their first assessments independently.

- The student read all ten rendered pages and the corresponding source. Both terms earned their place. In the factorization argument, writing the value of a product as a product of values needs the reverse inclusion supplied by splitting. The student could reconstruct the choice of a common witness for a list and the successive merges there. The student observed that transfer applies to arbitrary finite set-valued maps with closed graph. We kept the author's relational statement and made that economy visible in its proof.
- The argument reviewer found that both morphism names identify actual steps of the proof and suggested explaining the repeated end in the factorization before the application. We retained the order of §2, including the attachment rule immediately before §3, to keep this a local revision.
- The precision reviewer recommended recording agreement at the full precision used by the next transfer and stating the attachment rule directly.

## Final checks and artifacts

The same readers checked the tightened passages. The student reread the affected pages and later uses, and the argument reviewer checked the progression through the two morphism properties and the repeated factor in $dhd$. The precision reviewer confirmed that agreement under $\eta_q$ justifies the transfer of the whole list. The argument and precision reviewers both suggested making explicit which tree is counted before attachment. The last edit clarifies that $T$ already has fewer than $N$ copies, so the new tree can have exactly $N$. The student and argument reviewer confirmed the sentence on page 3. The scientist and auditor approved the delivered proof. No unresolved objection remains within the assignment.

The installed profiles used were `tcs_scientist`, `tcs_writer`, `tcs_auditor`, `tcs_student`, `tcs_argument` in progression mode, `tcs_precision` and `tcs_build`. There were no profile substitutions. Only the writer edited the manuscript.

The editor compiler was unavailable. The build used the [project recipe](../../README.md#final-revision-and-build) from `clean-13/` with `latexmk` and pdfLaTeX. The final log had no errors, warnings, unresolved references or box diagnostics. The build record matches the saved source. The delivered PDF matches the build copy and passed `qpdf --check`. The coordinator inspected the rendered pages containing the revisions. TeXcount gives 4,818 words of text before and 4,941 after, with 29 displays in both. The PDF occupies nine A4 pages. Typography and margins are unchanged.

The patch was applied to the frozen source and the result compared byte for byte with the saved TeX. The reverse check with `git apply --reverse --check` also passed. Section 1 and §§4–6 match the frozen source exactly.

| Artifact | SHA-256 |
| --- | --- |
| [Source](../../../paperman-xii.tex) | `c78cd2bb630bd2ccb0cd96f47e6f1c2f69d3393bceec6432972864c7488b496a` |
| [PDF](../../../paperman-xii.pdf) | `2caa5bfdb0da144bd24a0a966ca40699fd20901b4f1447415bbc784d80f852a7` |
| [Diff](paperman-xii.diff) | `b4fe0efa54ef141f48fcdec52d454f8245d916db5809943ea0e8d73224df572d` |

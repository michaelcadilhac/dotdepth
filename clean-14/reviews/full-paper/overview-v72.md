# Full-paper review of v72

[PDF](../../versions/v72/paper.pdf) · [LaTeX](../../versions/v72/paper.tex) · [Statement uses and section lengths](references-v72.md) · [Scientific recheck](../../science/overview-v72.md)

The paper is ready for the authors’ assessment. The scope was the introduction, the overview, the presentation of covering and the explanation of Lemma 7.4. The [v68 paper](../../versions/v68/paper.pdf) and its earlier reviews are preserved.

## From v68 to v72

- **Page 3.** The observation from [Place’s conclusion, §VIII](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=12) now leads into the generalization. We checked the quotation against the author’s LICS 2015 paper. The opening example and elementary criterion for finite idempotent index remain in place. Appendix B is unchanged.
- **Pages 4–6.** The even and odd length example uses the limits \(u,v\) already introduced. The calculation \(u^2=u,\ v=ua=au,\ uvu=v\) gives the hypotheses for the forward reference to Lemma 6.4. The overview explains why direct attachment is circular, how merging avoids this difficulty, what the weaker comparison must preserve, why equations have to be solved together, how distinct targets bound the number of copies and where Simon’s theorem is used. The [initial assessment](overview-v69.md) explains the architect’s recommendations. The [v70 review](overview-v70.md) documents the distinction between the allowed outer entries and all possible entries.
- **Page 11.** Section 4.3 deduces separation from Theorem 4.4. Remark 4.5 then states the covering question and retains its proof. The cover for Example 4.2 illustrates why each member may miss a different language.
- **Pages 19 and 25.** After Algorithm 1 and the termination proof, §6.3 recalls which roots generate the premise and middle in (1). After Lemma 7.4 the choices of \(Z\) explain transfer to \(u\), a common idempotent root and the finite partition of \(L\). The factor label uses the finer quotient. The refinement for \(L\) is a separate choice.

## Findings and rechecks

The independent student read [v70](overview-v70.md) from the first page through both appendices without previous drafts or reviews. The student reconstructed the recursive computation before reading its proof, including the reversal at higher levels. The student requested that the covering question precede the assertion of decidability and that the two reminders on pages 19 and 25 be supplied. The language editor also requested a clarification of the root of the merge on page 5.

The same student inspected the four revised passages of v72 in print, their lead-ins, examples, references and subsequent uses. All three difficulties were resolved in the paper. The student found v72 acceptable for the stated reader. This verdict combines a complete independent reading of v70 with a focused recheck of v72. The other 32 pages have identical rendered images.

The scientist and adversarial reviewer independently confirmed the changes to the two roots and the question in Remark 4.5 in [v71](overview-v71.md), then checked the return to (1) and the use of (3) against the proofs in v72. Both approve the revisions. The language editor rechecked all four passages of v72 and found no further objection. This revision relies on the earlier scientific work for unchanged proofs and external results. The [initial scientific report](../../science/overview-v69.md) covers the quotation, the new unary argument, Simon’s theorem and the three applications. The [v70](../../science/overview-v70.md), [v71](../../science/overview-v71.md) and [v72](../../science/overview-v72.md) reports follow the subsequent changes. No scientific or editorial objection is outstanding within this scope.

## Build and preservation

The PDF built with latexmk has 36 pages, down from 37. Measured from the heading of §2 to the heading of §3 in units of the page’s text height, the overview occupies 2.48 pages instead of 3.77 under identical formatting. The only pagination command removed was a forced break before Appendix A. Appendix A starts on page 33 and Appendix B on page 36.

All 36 page layouts were inspected, with explicit rechecks of the four changed pages. The two algorithms each fit on one page, on pages 18 and 23. Definition 7.5 fits on page 25 with its formula. The PDF passed qpdf. The final log contains no warnings or bad boxes. All 301 cross-references to 73 labels, 35 citation uses for 18 bibliography entries, 35 printed contents entries and 41 bookmarks resolve. Each of the 43 numbered statements and algorithms has an explicit reference. The change from Corollary 4.5 to Remark 4.5 preserves subsequent numbering.

The sources of all 33 proofs, both algorithms, the formal examples, lemmas, theorems, definitions, propositions, bibliography and appendices match v68 byte for byte. The archived v68 source, PDF, scientific and review files passed comparison with the checksums taken before this work.

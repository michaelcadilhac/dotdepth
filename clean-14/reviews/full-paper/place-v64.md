# Full-paper review of v64

[Paper](../../versions/v64/paper.pdf) · [Source](../../versions/v64/paper.tex) · [Preserved v60](../../versions/v60/) · [Scientific check](../../science/place-v64.md) · [Uses of results](uses-v61.md) · [Reference map and lengths](references-v64.md)

## What changed

Section 3 ends with the covering problem. Section 1.2 keeps the comparison with Place and points to Corollary B.1, proved on p. 35. The former Lemma 3.7 established one implication. The equivalence now justifies computing the entire set of trees for a given sequence of levels, by applying Theorem 3.5 to each candidate. This consequence does not enter the proof of Theorem 3.5.

The [project brief](../../PROJECT-BRIEF.md#what-each-proof-contributes) asks what inference each proved statement supports or what question it answers independently. The [dependency review](uses-v61.md) covers individual conclusions and arguments in prose as well as the numbered statements. Its conclusions still apply in v64. Appendix B now explicitly invokes Proposition 7.1 for uniformity in the alphabet. The other changes make direct use of the earlier results in 4.13, 6.7 and 6.8, remove an unused consequence in 5.2, explain the case of an empty preimage where it matters, and avoid repeating a proof of regularity in 7.4.

## Scope and disposition

- The [initial review](place-v61.md) describes the scientist’s source check, the independent auditor’s derivation, the architect’s reconstruction and the adversarial reading of the full manuscript. The architect found no further result lacking an application or independent purpose. The comparison with Place applies over the trivial base. The hypotheses and conclusions for the transfer theorem and existing applications are unchanged.
- [v62](place-v62.md) addressed the terminology in §2, the scope of the example in §1, the choice of the list of equations at the merge in 6.7, the prefix condition in Appendix A and the uniform procedure in B.1. [v63](place-v63.md) repaired the link to References and the appendix layout. The scientist, adversarial reviewer and language editor rechecked the affected passages.
- The scientist distinguished the shared word of [Place, Figure 6](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6) from its monoid image in Figure 7. The only change since v63 is the number in §1.2. The scientist and adversarial reviewer checked the corrected passage against Place. The language editor confirmed its clarity and unchanged setting. The adversarial reviewer also compared the layout across all pages.
- A fresh independent student read the entirety of v63, including both appendices, without drafting history or earlier assessments. The student understood why the comparisons share a witness, why the first recursive comparison must retain its premise, how the proof of attainment returns to the original root and how Appendix B passes between witnesses at each rank and one realization. The same student rechecked p. 4 of v64, the example, its next use and the layout. The verdict is acceptable for the agreed reader. The interrupted earlier reading of v61 supplied no verdict.

No mathematical or editorial objection remains open. The full-paper revision is ready for the authors’ assessment.

## Production checks

With the same formatting, the [length comparison](references-v64.md#length) gives 34 pages in v60 and 35 in v64. Sections 1–8 together are shorter by 217 whitespace-separated source fields, counting mathematics and TeX commands. The whole paper gained 630 fields, including 710 in the new appendix. The abstract and bibliography entries are unchanged. All main-text statement numbers before and after the removed section are preserved.

The full paper, the version without the abstract and the version beginning at §2 compiled without warnings. All 41 numbered statements have references, and the printed pages agree with their destinations. All 35 contents entries, 41 bookmarks, 70 labels, 292 reference uses and 24 citations to 13 entries were checked. The PDF passed the structural check with qpdf. Page 4 is the only page with a text change since v63. Its line and page breaks are unchanged. The 216 files of the v60 archive match their initial hashes.

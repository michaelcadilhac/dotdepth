# Reading the proof in order in v57

[Paper](../../versions/v57/paper.pdf) · [Source](../../versions/v57/paper.tex) · [Architect and simplifier](architecture-v56.md) · [Scientific check](../../science/structure-v57.md) · [Statement references and lengths](references-v57.md) · [Rule for section openings and proofs](../../PROJECT-BRIEF.md#statements-proofs-and-section-openings)

## How to follow the argument

The reader may want to see the consequence of a stronger theorem before its proof. In v55, the first proof under §3.3 switched goals without telling the reader that the proof of Theorem 3.5 was still owed. The architect traced the same problem through later sections.

| Passage | What is established here | What remains |
| --- | --- | --- |
| §3.2, Theorem 3.5 | The two pairs in Example 3.3 need not occur together. The new question asks for the entire tree image. | Compute this image in §5.5 using Theorem 4.12. |
| §3.3 | Theorem 3.1 follows from Theorem 3.5 with a single edge. Several edges give Corollary 3.6. | The computation on trees. The independent argument for Place’s trees has its own §3.4. |
| §4.4 | The two flanks give the identity needed for Appending. | Lemmas 4.10 and 4.11 deal with cuts and remain adjacent. Appending is now Lemma 4.9. |
| §4.5 | Deletion gives the left-to-right inclusion of Theorem 4.12. The equality implies Corollary 4.13 for input trees. | Section 6 proves the other inclusion independently of §5. |
| §§5.1–5.4 | A single induction proves Proposition 5.1 and Lemma 5.2. The premise matters in the substitution even when its output is already known. | Return to the original morphism. |
| §5.5 | Projection at each vertex proves Theorem 3.5. The algorithm for Theorem 3.1 follows. | The deferred inclusion of Theorem 4.12. |
| §6 | One solution in the finite quotient class yields one at the fixed root. This concludes Proposition 6.3. The one-equation case completes Theorem 4.12. | Section 7 restores the hierarchy hypotheses for the applications. |

The architect approved the order on the second reading. The scientist and independent adversarial reviewer read the complete text and inspected all 34 pages. Neither found a gap or a circular dependency. The language editor compared every change against v56, read the PDF text and inspected the passages where the proofs resume. The [three earlier suggestions](notation-v56.md) are resolved.

## Findings for the local revision

The independent student read all 34 pages in order with no access to earlier drafts or assessments. The missing triple motivates the theorem, the two multiplicity examples explain different limitations, and the return to the original root in §6 closes the argument. The student followed the sequence arguments through Appendix A without prior topology.

**The student withheld approval pending local repairs.** Both the student and the adversarial reviewer wanted to know before Lemma 3.7 which sentences of Place are needed. State the sufficient prenex family there and leave the justification in Appendix A.1. The proof needs finitely many sentences for a fixed language. Their ranks can increase under conversion.

- The student also requested brief reminders after a full column away from the base quotient and its maps, the enlarged trees, the tuple monoids, the finite refinement and the set of permitted child tuples. The base image on p. 21 needs checking after reflow.
- Both readers initially asked about the hypothesis named in the abstract. The authors want its definition in the paper. The student confirmed that §1.1 explains the condition in time for the example and that §2 supplies the syntax convention. The reviewer proposed a brief pointer to §1.1 in place of defining the condition in the abstract.
- The architect and editor found an ambiguous reference after Theorem 3.1. Its consequence is proved in §3.3, while the theorem it uses appears in §3.2. Name both. The editor also flagged the distinction between pairs and their images, the forward reference to Lemma 4.9 in §4.2 and the distance from the recursive hypotheses to Lemma 5.5.
- In §5.3 distinguish the index on a preorder from a hierarchy level. The scientist and language editor recommend naming the chosen lattice, since more than one lattice can have the same polynomial closure. In §6 explain how to undo the splits and retain the individual-solvability condition when recalling goodness. The first half-level in Appendix A comes directly from the base.

## Checks

The 41 numbered statements have references and all 70 labels have targets. There are 280 reference uses and 22 citations to 13 entries. All 35 entries in the first-page contents lead to their numbered or unnumbered headings. There are 41 PDF bookmarks including the appendix subsections. All 67 displays and the bibliography are unchanged since v56. Combining the two pairs of conclusions reduces 35 proof environments to 33. The six places in v56 where a heading or the end of a proof led straight into another proof now give the reader the intervening inference. The full paper and both standalone compilations passed. The archived v55 files passed their checksums.

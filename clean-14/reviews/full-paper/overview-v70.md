# Review of v70

[Paper](../../versions/v70/paper.pdf) · [Source](../../versions/v70/paper.tex) · [Scientific recheck](../../science/overview-v70.md) · [Comparison with v68](references-v70.md#length)

## The mathematical argument

The five changes since [v69](overview-v69.md) are local to the overview in §2.2 and to the explanation following Lemma 7.4. The scientist and adversarial reviewer approve the revised scope of the comparisons, the two kinds of permitted entry, the labels in the application of Simon’s theorem and the three uses of Lemma 7.4. The scientist checked the dependencies through §§5–7. The reviewer compared the complete change, followed those dependencies and checked each changed page and page transition.

On page 5 the root stays fixed within one assignment. Letting it vary leads to the original problem. The weak comparison keeps the premise and can yield a merge at another root. On page 6 the two new equations admit no shortcut in \(F\) precisely because no member of \(F\) solves the original equation. A shortcut in \(F\) across equations would give a shortcut in \(B\) in the original list. The equation \(x(pdq)=y\) explains the point of requiring consecutive entries. The pairs generating the products and their finite labels are now specified. On page 25 the three choices of \(Z\) explain when one needs a single root, an idempotent or a finite partition of possible factor roots.

## Language and independent reading

The language editor found the two v69 issues resolved. One further wording change on page 5 would make it unambiguous that the idempotent root belongs to the merge. The middle may be generated at another root above it. The scientist confirmed the distinction. Move “at some idempotent root” next to “merge”.

The independent student started with only v70, the full-paper prerequisites and the role briefs. On page 5 the student initially read \(w\in L\) in the extracted text. Checking the source and the enlarged typeset line showed that the quantifier ranges over \(\overline L\), so this required no correction. On page 11 Remark 4.5 announced decidability before saying what kind of cover is required. The student recommended giving the inputs and the question first, then the decision result. The proof and its boundary cases were clear.

The independent student read the whole paper in order, including the appendices, with the source and rendered PDF. The reading identified two more local omissions. On page 19, after Algorithm 1 and the termination proof, remind the reader which root generates the premise and which generates the middle in (1). On page 25 specify the label \((\beta(v),t)\) in the explanation of the second application of Lemma 7.4. A reader starting at §3 needs the refinement \(\beta\) to see why an idempotent belongs to the relevant class. The scientist checked that the argument on page 28 applies here. The reader requests these two reminders and the change to Remark 4.5 before acceptance.

Before reading the correctness proof the student ran Algorithm 1 for a unary alphabet with \(\mu(a)=1\) in the two-element monoid with operation maximum, over the trivial base. For an edge of level one the doubled tree gives only diagonal tuples, while the original edge gives \(00,01,11\), with trace \(\{\varepsilon\}\) for \(01\). With a level-two edge the comparison runs from the leaf to the doubled tree, giving only \(00,11\) on the original edge. The proof confirmed this reconstruction. The application in Algorithm 2 was already explained on page 11. The examples and the sequence arguments were intelligible without topology. This reading did not attempt a scientific audit.

## Build and page review

The overview occupies about 2.48 pages in the same layout as v68, down from 3.77. The manuscript has 36 pages. No font, margin or spacing adjustment was needed. Shortening the application paragraph kept all of Definition 7.5 with its display on page 25. Algorithm 1 occupies part of page 18 and Algorithm 2 starts page 23. Both are intact. Appendix A starts on page 33 and Appendix B on page 36.

The 73 labels, 300 references, 35 citations to 18 entries, 35 printed contents entries and 41 bookmarks resolve. Each numbered statement and algorithm has a reference. The build with latexmk produced no warnings or bad boxes. The PDF passed qpdf and all 36 rendered pages were inspected. The source of both algorithms, all 33 proofs, all formal examples, both appendices and the bibliography is identical to v68. The [reference comparison](references-v70.md#length) counts the removed page break before Appendix A in the length of the reference section.

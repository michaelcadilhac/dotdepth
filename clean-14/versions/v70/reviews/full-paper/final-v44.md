# Full-paper review of v44

[PDF](../../versions/v44/paper.pdf) · [LaTeX](../../versions/v44/paper.tex) · [Statement references and length comparison](references-v44.md) · [Previous manuscript](../../versions/v41/) · [Brief](../../PROJECT-BRIEF.md)

## Paper and prerequisites

The reader is a first-year theoretical computer science doctoral student familiar with automata and logic. The [structural review](structure-v42.md) sets out the seven decisions about the order of explanation. The authors supplied a sample of their voice for presenting the concepts. The proof and its hypotheses come from the accepted work under this directory.

The paper explains the opening sentence of logic, shows why separation has a direction and says when a word passes a test. The preliminaries begin with languages and the problems about them. They lead from automata to finite recognition, return to the factorial example and display the extension of a morphism before suppressing the hat. After the result on pairs, the paper applies it to two inverse images under a fixed morphism. Agreement on base tests makes idempotence in the quotient concrete. Possible images of a single element come before the graph of a relational morphism.

Section 2 on pp. 6–9 has no formal statement or proof environments. Run-in paragraphs give the definitions, standard properties and specific references. Appendix A on pp. 31–32 includes proofs of the half-level description, finite recognition, closure and subsequences, regular tests, compatibility and the base quotient, and idempotent powers and lifting. Section 4 keeps the specialized approximation of a cut next to its use in splitting. All 16 unnumbered Fact environments from v41 are gone. Proof headings do not carry independent statement numbers.

## Verification

The complete paper has 32 pages, compared with 31 in v41. The text through References occupies 30 pages. At the same font size, class and margins, the source count for §2 fell from 2,690 to 2,133 fields, about 21%. Counts include formulas and commands as specified in the [comparison](references-v44.md#length). The overview grew to explain why an equation splits and which bound follows. Appendix A contributes 1,377 fields. Without the appendix the count fell by 105 fields. The accepted complete proof v27 has 17 pages. Its mathematical development remains the basis of the full paper, which also supplies motivation, prerequisites, literature context, a conclusion and an appendix.

The full latexmk build and separate builds starting at the Introduction and Preliminaries have 32, 31 and 27 pages. The final logs contain no warnings, missing characters or bad boxes. All 34 printed contents entries fit on page one immediately after the abstract and land at the corresponding heading and page number. All 40 PDF bookmarks resolve to the intended pages, including the six appendix subsections. All 41 numbered statement headings agree with the PDF destinations. There are 66 unique labels and 238 cross-references, including 178 references to numbered statements. The 21 citation uses cover all 13 bibliography entries. The PDF structure, text extraction and internal link checks passed.

The coordinator inspected page renderings across the paper, including the first page, the revised overview and the appendix. A comparison of page renderings at 1,150 pixels in height and the extracted text finds changes only on pp. 5, 17, 18 and 21 from v43 to v44. The page starts and ends are unchanged in that comparison. The accepted pairs v13 and v27 match their archives. The [v41 source, PDF, brief, scientific notes and reviews](../../versions/v41/) remain intact.


## Verdicts and scope

The [v42 independent readings](review-v42.md) covered the entire paper and the six parts of Appendix A. The [v43 changes](review-v43.md) clarified the overview and several first uses. The final copy has six additional local corrections on four pages. The independent readings and the follow-up checks together cover the final text.

* **Scientist, approved.** The [scientific analysis](../../science/check-v42.md) and [rechecks](../../science/check-v43.md) cover the revised preliminaries, appendix, applications and proof dependencies. The main theorem, algorithm, hypotheses and supplied data are unchanged.
* **Independent student, accepted for the stated reader.** The student began the v42 reading in isolation and raised two questions before consulting the scientist. The reply arrived after p. 7. The student kept both questions open throughout the rest of the complete reading. The student checked the written repairs across the 32 pages of v43. For v44 the same student checked the six edits in the rendered passages, their context, the affected breaks and the uses on pp. 6, 19–20 and 22–23. This resolved the remaining notation reminders and the scope of the merge. The limit example still contrasts the finite-word roots with their limit.
* **Adversarial reviewer, approved.** After the full v42 assessment, the reviewer checked every change and affected dependency in v43. Two problems remained in the overview. On p. 5 of v44 Lemma 6.1 now explains how the merge is justified at an idempotent root with an arbitrary premise tuple. The bound counts all tuples of images on the child subtree because targets can lie outside the set of permitted child tuples. The reviewer checked all six final changes against §§2–6 and the four affected PDF pages.
* **Language editor, approved.** The editor read v42 in a fresh context with the authors' voice sample. The recheck covered all changed passages between v42 and v44 in the source and PDF. It confirmed the five wording repairs, the revised explanation of the copy bound, the limit passage and the distinction between the two powers in A.6.

No outstanding textual or mathematical objection emerged from these checks. This revision relies on the [existing checks of the literature](sources-v28.md) and the [quantifier conventions](ranks-v29.md). No new external result was invoked. The full paper is ready for the author's assessment.

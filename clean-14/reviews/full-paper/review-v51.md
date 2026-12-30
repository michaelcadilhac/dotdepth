# Full paper v51

[PDF](../../versions/v51/paper.pdf) · [Source](../../versions/v51/paper.tex) · [Authorial guidelines](../../PROJECT-BRIEF.md#voice-of-the-paper) · [Scientific check](../../science/voice-v51.md) · [Statements, references and lengths](references-v51.md)

The author requested a revision of the [v48 manuscript](../../versions/v48/) in the voice of the sample. The [editorial plan](plan-v49.md) gives the scope. The [v49 review](review-v49.md) covers the manuscript-wide revision. The [v50 review](review-v50.md) covers the corrected logic conventions, the complete independent student reading and the independent language review. The final checks below concern the fixed text of v51.

## How the authors’ sample informed the paper

The sample uses the terminology of automata and logic directly, writes the marked product explicitly and lets the introductory example pose a question. The [repository guidance](../../../AGENTS.md#voice-of-the-paper) and the project guidelines explain how to apply these choices. The current paper and its scientific checks determine the claims.

- The [abstract](../../versions/v51/paper.tex#L40) states the uniform decision result, gives the consequence for definability, then explains the general transfer and the applications. It names finite idempotent index. The paper defines it in the body. The middle paragraph states the two alternative hypotheses in terms of separation by the base or by its polynomial closure. The definition of polynomial closure includes finite unions.
- The [opening example](../../versions/v51/paper.tex#L75) serves first to reduce the number of quantifier blocks and then to discuss separation and marked products. The overview describes the direction of the new edge using the trees for the middle and the premise. It explains which complete solution is transferred to the idempotent root.
- Sections 2–4 introduce the logical and algebraic conventions where needed. A finite automaton supplies the example of finite recognition. The distinction between an entry and its position is explicit in the example of a merge. Before the use of a split, the text names the task of attaching a subtree.
- Sections 5–6 keep the premise of each merge fixed even when different merges produce the same tuple. In substitution each approximating word comes from the language for its own tuple. In the limit argument a common bound would allow a subsequence of products with the same number of factors.
- Section 7 gives the applications with their hypotheses. Section 8 distinguishes uniformity in the level from varying the base. Appendix A retains the sequence proofs for readers new to profinite words.

## Final assessments

**Scientist.** Approved after the full comparison of v49 with v48 and checks of both later revisions. The scientist read all 14 changed pages of v51 and checked their dependencies. The [scientific note](../../science/voice-v51.md) explains the fixed premise, transfer of the expanded tuple and specialization of Proposition 6.3. No mathematical hypothesis or result changed.

**Adversarial reviewer.** Approved after an independent full review of v49, the v50 recheck and a comparison of the last two fixed sources and all 34 pages of extracted text. The reviewer visually inspected the 14 changed pages. The two initial objections concerning the scope of Example 3.3 and Place’s test convention remain resolved. The abstract preserves the alternatives and the scope of uniformity. The direction of the comparison, expanded tuple and coverage by substitution are clear. The reviewer found no material concern about the new page breaks or references.

**Independent student.** The same reader who completed all 34 pages of v50 compared both sources and both rendered papers. The reader checked pp. 1, 4–6, 13, 15, 17–21, 24, 26 and 28, including all changed passages, examples, moved page breaks and returns of notation. All five earlier concerns are resolved. The overview transfers the entire tuple. The text recalls the idempotents of the quotient, explains the use of a split, names the new edge and its permitted child tuples, and identifies the fixed level and child subtree in the induction. The cumulative verdict is acceptable for the stated reader. The student made no independent source check of the literature.

**Language editor.** Approved after a full reading of v50 and a focused comparison of the fixed versions. The editor compared the text of all 34 pages and reread the changes and moved page breaks in context. The abstract uses polynomial closure immediately after introducing it. The overview names the premise and middle before their return and agrees with §5.2 on the direction of the edge. The changed sentences crossing pp. 5–6 and 17–18 remain intelligible. No substantive language issue remains.

The scientific and editorial checks are complete for this revision. These verdicts build on full readings followed by checks of the changes. The earlier source checks carry over except where [the cited conventions were examined again](../../science/voice-v49.md#two-conventions-for-first-order-logic). The paper awaits the authors’ assessment.

## Build and preservation

The full PDF built with latexmk in 34 pages, compared with 33 in v48. The preamble, font, margins and statement numbering are unchanged. The abstract went from two paragraphs to three, from 209 to 195 whitespace-separated source fields including markup. The main increases are in the introduction and the account of the first-order conventions. The [length table](references-v51.md#length) compares every section under the same counting rule.

The manuscript contains 41 numbered statements and 35 proofs. All 67 labels and 255 reference uses resolve. All 21 citations resolve to 13 entries. The 34 printed contents items fit on page one and link to their headings. The 40 bookmarks include the appendix subsections. The full build and both separate builds, omitting the abstract and starting at Preliminaries, have no unresolved references, TeX warnings or box complaints. The coordinator checked the first page and inspected the rendered page sheets. Searches in the source, printed text, contents, metadata and bookmarks found no excluded wording. The saved source and PDF agree byte for byte with the live pair. All v48 archive hashes checked, including its project brief, science and reviews.

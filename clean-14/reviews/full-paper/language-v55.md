# Terminology in v55

[PDF](../../versions/v55/paper.pdf) · [Source](../../versions/v55/paper.tex) · [Project brief](../../PROJECT-BRIEF.md#notation-and-diction) · [v52 archive](../../versions/v52/) · [References and length](references-v55.md)

**The TCS-writing language editor approved v55 with no remaining objections.** This review covered terminology across the full paper. It did not repeat the scientific audit or the independent student reading. The [earlier scientific work](../../science/README.md) is preserved.

## Authorial decision

Use an established term or its usual notation whenever it expresses the concept. In §1.2 the example now leads directly to the question of finding \(u\in X\) and \(v\in Y\) such that every language in the class containing \(u\) also contains \(v\). For a profinite word the corresponding assertion uses membership in the closure. Words satisfy sentences, automata accept words and morphisms recognize languages.

No language is called a “test” and no word “passes” a language. Of the five remaining uses of “test” or “testing”, four are decision steps and one concerns predicates on positions, as in the [authors’ example](../../../src/main-flawed.tex#L144). Established expressions such as “piecewise testable” and “pass to a subsequence” retain their usual meanings. The paper uses “identity” for the monoid identity and retains “unit vector”.

## Review and final change

The editor independently read the [v53 source and PDF](language-v53.md) in full, then [checked all changes in v54](language-v54.md) and reviewed the vocabulary across all 33 pages. The final edit concerns the choice of a language in the substitution proof on [p. 20](../../versions/v55/paper.tex#L1948).

> For each occurrence \(g_j\) choose a language containing \(w_j\) among those forming the union for \(g_j\). Specify which letter or successful comparison gave it, even if several did.

The same editor verified the source and rendered passage in v55. Words are the elements of the union. The proof chooses one of the languages forming that union and retains the letter or comparison that gave it. Both extracted text and rendered pages agree with v54 everywhere else.

## Verification

The full paper has 33 pages, as in v52, with identical formatting. The abstract and bibliography are unchanged. The 41 numbered statements, 35 proofs and all section divisions retain their order. The label and reference for Appendix A.4 were renamed together. All 255 references resolve and all 41 statements are cited by number. The 34 printed contents entries match their destinations and page numbers. The 40 PDF bookmarks and 22 citations to 13 entries were checked.

The full latexmk build and the builds omitting the abstract or the whole introduction finished without warnings. The PDF passed qpdf. The v52 source, PDF, brief, science and reviews matched all 196 archived file checksums. The final file hashes are in the [comparison](references-v55.md#length).

# Focused revision of the full paper v52

[PDF](../../versions/v52/paper.pdf) · [Source](../../versions/v52/paper.tex) · [Previous version](../../versions/v51/) · [Authorial guidance](../../PROJECT-BRIEF.md#preliminary-material-and-references) · [Scientific recheck](../../science/conventions-v52.md) · [References and length](references-v52.md)

The example in the introduction now goes straight from the three blocks of the first sentence to the question of using fewer. The pair of words used to rule out the existential fragment leads directly to separation. Section 2 defines the fragment in a single paragraph. The proof of Lemma 3.7 concentrates on choosing one assignment of witnesses for the whole tree. The supporting argument appears once at the end of the existing Appendix A.1.

The abstract, all 41 numbered statements, §§4–8, bibliography and Appendix A.2 onward are unchanged. The only proof environment changed is that of Lemma 3.7. The [full-paper assessments](review-v51.md) apply outside the scope of this revision.

## Build

The paper went from 34 pages to 33 under identical formatting. The main text through §3 lost 554 whitespace-separated source fields including markup, while the appendix gained 214. The PDF built with latexmk. All 67 labels, 255 reference uses, 22 citations to 13 entries, 34 printed contents entries and 40 bookmarks were checked. The contents still fit on page one after the abstract. Standalone builds without the abstract and starting at §2 passed. The coordinator checked the opening page of the introduction, the affected text and the rendered page sheets. The v51 source, PDF, brief, science and reviews matched all 193 archived checksums.

## Focused checks

The scientist verified the consolidation in advance and checked the changes and cited conventions in the rendered text. The proof uses a finite number of tests for each language and a common convergent subsequence for the whole tree. There is no new mathematical hypothesis.

The adversarial reviewer approved the change after checking the entire source diff and the relevant text on pp. 2, 7, 10–12 and 31–32. Both earlier issues, the scope of Example 3.3 and the use of Place’s tests, remain resolved.

The independent student found the revision acceptable after comparing the two sources and rendered papers, checking the revised passages and moved page breaks, and confirming that the earlier concerns remain resolved. This verdict builds on the independent full reading of v50 and the v51 recheck.

The language editor approved the opening, precise definition and shortened proof. The optional suggestion to repeat the distinction between rank and block count in the appendix was left out. The text already states that ranks can increase, and the proof only needs a bound for a fixed finite collection.

# Knuth layout review of clean-5, build e

**Verdict.** Both editions pass the typographical review. I found no layout defect requiring a rebuild. I made no changes to the manuscripts or PDFs. This review covers presentation and internal references. It makes no judgment on proof correctness or the content of external sources.

## Artifacts and coverage

Paths are relative to `clean-5/`.

| File | SHA-256 |
| --- | --- |
| build/e/main.tex | 9635dcdf3a8c28b1bcc99006473debe9cac03c0beb12a0ffacca1a042a773c44 |
| build/logic-only.tex | d5b167d34ce118e7d89c851fbb265d548b625e5a297faebe1d98a1aef9f05718 |
| bib.bib | b1200ad0f7f4b681b5b43d9ca64544e8a978d72900072fb0264a7df7abb7074d |
| build/e/main.pdf | 30ede69d79456e6ecb4e6c357958e20867b0ca21dd93590ce6ec123305df3aa0 |
| build/e/logic-only.pdf | f2bf09d8bb8770c6966fd9914d72b40dd1d861a4dea78bdf1448709bda3d9291 |

The full source and both PDFs matched the copies in the edition directory. I checked all 58 PNGs against fresh in-memory PDF renders at 1,100 pixels high. Every pixel matched. SHA-256 comparison found 19 identical page pairs on pp. 1, 3–6, 11–16 and 18–25. I visually inspected all 39 distinct renderings, covering the full paper on pp. 1–31 and the shorter edition on pp. 1–27. I also enlarged passages on pp. 16, 23, 26, 28 and 30 to check formulas, line endings and the table.

## Findings

- **Front matter, pp. 1–2.** The abstract, classification and keywords fit together. The source intentionally omits a byline. The contents occupy the next page in both editions. The entries agree with the actual headings, including §2.2 on p. 9 in the full paper and p. 8 in the shorter edition. The shorter contents end with §7.2 and References.
- **Page turns in both editions.** Example 2 breaks between the monoid construction and the subword argument on pp. 4–5. Lemmas 9 and 12 end with complete statements on pp. 10 and 12. Their proofs open the next pages. The inclusion at the foot of p. 13 is complete before the justification on p. 14. The proofs beginning under §§4.3 and 7.1 each have two lines with their headings on pp. 16 and 24. The continuations on pp. 17–18, 19–20, 21–23 and 25–26 leave the formulas and proof endings legible. Examples 11, 28 and 30 each fit on one page.
- **Displays and extension.** Equations (1)–(17) in both editions and (18)–(21) on pp. 28–29 of the full paper keep their numbers clear of the formulas. No display crosses a page boundary. The transition rule closes p. 29 intact and its explanation follows on p. 30. Example 37 stays with its six-column list of maps on p. 30. The labels, leading zeros and rules are clear.
- **Citations and references.** The bibliography fits on p. 31 with Perspectives in the full paper and on p. 27 by itself in the shorter edition. The 12 and 11 citation destinations respectively point to those pages. Simon on p. 17 changes correctly from [12] to [11] when the extension and its Place–Zeitoun citation drop out. I found no unresolved citation or cross-reference.
- **Diagnostics.** The build transcript and final LaTeX and Biber logs show no overfull or underfull boxes, missing glyphs, font warnings or unresolved references. All PDF fonts are embedded. I saw no clipped text, overlapping symbols or misplaced proof markers.

**Optional polish in both editions.** On p. 22 just after (16), the number of the round starts the next line. On p. 26 in the second paragraph of the proof of Theorem 1, both occurrences of the phrase “from Y” wrap before the variable. Nonbreaking spaces after “round” and “from” in those phrases would keep the symbols with their prose if the paragraphs are reset. The current breaks are readable, and I would leave the pages as they stand.

**Build F passes the local layout check.** I inspected p. 13 in both editions. The renderings match each other. The revised opening of Definition 14 in §3.3 fits on two lines and keeps the inserted pair intact. Equation (10) remains clearly spaced and the page break is unchanged.

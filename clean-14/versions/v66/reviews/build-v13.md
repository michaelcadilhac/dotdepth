# Rendering and length · v13

[Current source](../structured.tex) · [PDF](../structured.pdf) · [Review index](README.md)

| Version | Source SHA-256 | PDF SHA-256 |
| --- | --- | --- |
| 9 | [1bfceb0265564598096a68b742fec7f1dffdd93fa8f6fd93fae3156854bfd937](../versions/v9/structured.tex) | [7a0f3dfe3e597811f9fc8a9981e29d738af77ab054f3fa5864817f90131fc416](../versions/v9/structured.pdf) |
| 13 | [3c52e570278dbf4e4d54ca83b30e8c9940a9b16cd468c8855cd225d55cafac88](../versions/v13/structured.tex) | [1d741caa9e27253268e4ad034e19ed599adbc8e5d9809fcf76cec68ee19f1ed7](../versions/v13/structured.pdf) |

## Like-for-like comparison

Both versions use A4, 11 pt type and 20 mm margins. The only change to the preamble is removal of the declaration of the insertion closure operator. There are no new forced page breaks. Counts use whitespace-separated source tokens including LaTeX commands. The preamble row includes the title and all material before the first section. To measure printed length, successive section starts are located with pdftotext -bbox. A unit of height is the 257 mm text area on one page. These spans include space at page breaks. The final span ends at the last line of text or footnote, excluding the folio. It omits the unused part of the last page.

| Part | v9 tokens | v13 tokens | Change | Printed pages v9 → v13 | Approx. height v9 → v13 |
| --- | ---: | ---: | ---: | --- | --- |
| Preamble and title | 73 | 72 | −1 | 1 → 1 | |
| 1. Separation and tuples of witnesses | 852 | 890 | +38 | 1–2 → 1–2 | 1.36 → 1.42 |
| 2. Generating tuples at a prescribed root | 890 | 970 | +80 | 2–3 → 2–4 | 1.46 → 1.70 |
| 3. The algorithm → Computing the image | 1,773 | 1,876 | +103 | 3–6 → 4–7 | 2.92 → 3.01 |
| 4. Proof of the attainment theorem | 1,789 | 1,808 | +19 | 6–9 → 7–9 | 3.04 → 2.82 |
| 5. Uniformity and applications | 739 | 791 | +52 | 9–10 → 10–11 | 1.17 → 1.23 |
| **Total** | **6,116** | **6,407** | **+291 (4.8%)** | **10 → 11** | **9.95 → 10.18** |

The source grows from 48,315 to 50,103 bytes. The [first implementation](build-v10.md) had 6,242 tokens on eleven pages. The [revised reading copy](build-v11.md) had 6,414 tokens. Three nonbreaking spaces in the last line of the proof of Lemma 4.6 are the entire difference between v11 and [v12](build-v12.md). They reduce the whitespace count by three while leaving every word and formula in place. The final two wording clarifications change the count by a further four tokens. The extra space in §2 includes the independent root lemma. Section 3 separates the auxiliary guarantee, recursive calls, correctness of the outputs and substitution. Section 4 keeps the structure of attainment. The difference between its source and print measures reflects display placement and pagination. In v13 the final page contains Corollary 5.5 and its proof.

## Build and checks

Run in clean-14 with pdfLaTeX.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build structured.tex
~~~

The PDF copied from the build directory and the source match the frozen v13 pair byte for byte. The build log has no box, font, reference or destination warnings. The 101 source references resolve. All 47 labels have distinct existing PDF destinations. The 115 named internal actions reach 41 distinct destinations, and the one direct page action is valid. The multiplicity bound and the generator formula lead to distinct positions on p. 2. The contextual equality and the clopen neighborhood condition point to pp. 4 and 8. The four external targets agree with Paperman V. Their contents were outside this review. The PDF passed qpdf's syntax and stream checks and the extracted text has no stray control characters.

The coordinator checked all eleven rendered pages, including diagrams, formulas, page boundaries and the reference footnote. The proof of Corollary 2.2 begins at the top of p. 3 and the proof of Lemma 2.5 at the top of p. 4. The proof of Lemma 3.7 continues on p. 6. The pagination leaves the comparison and its use in the substitution in order. Pages 1–10 changed since v10. The last page renders identically. Page 8 alone changed between v11 and v12. The last index in Lemma 4.6 now stays with its equation, and Lemma 4.7 still begins on the same page. Pages 2 and 6 alone changed between v12 and v13. The coordinator inspected the new rendering of each changed page and verified by image comparison that all other pages were unchanged across each of those two revisions.

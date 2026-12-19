# Complete proof v17 · comparison and build

[Frozen source](../../versions/v17/complete.tex) · [PDF](../../versions/v17/complete.pdf) · [Build of v16](build-v16.md) · [Stage record](README.md)

| File | SHA-256 |
| --- | --- |
| v16 complete.tex | 37fe4b3d02f3bf9906b25f31a0b98a3274da4c9a6a21bda0a4769bbe3580f9ff |
| v16 complete.pdf | 2ba93b017d89c23933af78af645f20c451adba12b866fd7ac41cbbc9ced8c38e |
| v17 complete.tex | a1f8713e6015ece4dc9cf42ee7e573076049a80b61034e0d3ba704dcdea48c61 |
| v17 complete.pdf | f7770ca89cbb131868b962af160609c5956232ed57a88c9e50d91628a8d0779c |

## Length

The preamble, initial spacing and all 13 section and subsection headings are unchanged. The comparison uses the same 11-point type, A4 paper and 20 mm margins. Counts are whitespace-delimited LaTeX tokens including commands. The first 72 tokens precede §1. Sections share pages.

| Section | v13 tokens | v16 tokens | v17 tokens | v17 minus v16 | v16 pages | v17 pages |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 1. Separation and tuples of witnesses | 890 | 1,593 | 1,589 | −4 | 1–3 | 1–3 |
| 2. Generating tuples at a prescribed root | 970 | 1,321 | 1,262 | −59 | 3–5 | 3–5 |
| 3. Computing the image | 1,876 | 2,494 | 2,781 | +287 | 5–9 | 5–9 |
| 4. Proof of the attainment theorem | 1,808 | 2,573 | 2,573 | 0 | 9–13 | 9–13 |
| 5. Uniformity and applications | 791 | 1,606 | 1,606 | 0 | 13–15 | 13–15 |
| **Total** | **6,407** | **9,659** | **9,883** | **+224** | **15** | **15** |

The complete-proof expansion from the 11-page structured note to v16 added 3,252 tokens. The new revision adds 224 tokens, about 2.3% of v16, and 39 lines. The source grows from 72,273 bytes in 1,484 lines to 74,233 bytes in 1,523 lines. The proof of appending shrinks. Section 3 now contains the rotations, the intersection and its justification, the separate treatment of letters and merge contributions, and the updated example. The final limit step is shorter. The net simplification concerns the recursive assertion and its use.

## Source and PDF checks

I built from clean-14/ and verified that a repeat run found the output up to date.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build complete.tex
~~~

- The source comparison finds exactly two differences among the 30 theorem, proposition, lemma, definition and corollary blocks. Lemmas 2.5 and 3.5 match the approved statements. The termination lemma and proof, §4 and §5 are each byte-identical to v16. All 27 proof environments remain. No sketch or editorial marker remains.
- There are 47 distinct labels. The label of equation (2) changes from `eq:contexts` to `eq:powers`. The remaining 46 are unchanged. All 127 references resolve. All 47 label destinations are distinct and present. There are 140 named internal actions and one direct page action, all with valid targets. The six [publication links](sources-v17.md) are unchanged.
- The LaTeX log has no warning, missing character, overfull or underfull box. The PDF passes qpdf's syntax and stream checks. Text extraction has no unresolved reference markers.
- I inspected all 15 rendered pages, with particular attention to the neighborhood explanation across pp. 5–6, the two comparisons on p. 7, the product calculation on p. 8, the continuation on p. 9 and reflow through the applications. At fixed rendering resolution, pp. 1, 3 and 4 match v16 exactly. The remaining pages changed. No display is clipped. Equation (2) remains on p. 6, equation (3) on p. 10.

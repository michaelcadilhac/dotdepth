# Complete proof v21 · final build and comparison

[PDF](../../versions/v21/complete.pdf) · [TeX](../../versions/v21/complete.tex) · [Comparison through v20](build-v20.md) · [Final checks](recheck-v21.md)

| File | SHA-256 |
| --- | --- |
| complete.tex | 55649403e47af3109f48c462159a91def696024c185e0c5f8b4f1a5388071061 |
| complete.pdf | 7cc0584e5c6c34575ea370a9e5e09db8b635d15efdff9db7b4d25b49f555c6d2 |

## Length under identical formatting

The preamble, A4 paper, 11-point type, 20 mm margins and initial spacing are unchanged. Counts are whitespace-delimited LaTeX source tokens including commands, with 72 tokens before §1 included in the totals. Sections share pages. The [v20 comparison](build-v20.md) also gives the intermediate counts for v17 and v19.

| Section | v13 note | v16 | v18 | v20 | v21 | v21 − v18 | v21 − v16 | v21 pages |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1. Separation and tuples of witnesses | 890 | 1,593 | 1,595 | 1,595 | 1,595 | 0 | +2 | 1–3 |
| 2. Generating tuples at a prescribed root | 970 | 1,321 | 1,298 | 1,298 | 1,298 | 0 | −23 | 3–5 |
| 3. Computing the image | 1,876 | 2,494 | 2,799 | 2,836 | 2,845 | +46 | +351 | 5–9 |
| 4. Proof of the attainment theorem | 1,808 | 2,573 | 2,604 | 2,604 | 2,604 | 0 | +31 | 9–13 |
| 5. Uniformity and applications | 791 | 1,606 | 1,613 | 1,613 | 1,613 | 0 | +7 | 13–15 |
| **Total** | **6,407** | **9,659** | **9,981** | **10,018** | **10,027** | **+46** | **+368** | **15** |

The 11-page structured note became a 15-page complete proof by v16. Every complete version here has 15 pages. The direct calculation adds 37 tokens over v18. Specifying the substituted word and the exact root entry adds nine more. The sentence on group extensions has the same token count as before. The final source has 1,542 lines and 75,248 bytes, a net increase of 0.46% in source tokens over v18 and 3.81% over v16.

## Verification

In the project directory under clean-14/ the final command was

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build complete.tex
~~~

The repeat run found the PDF up to date. The active files match the frozen pair, and the delivered PDF matches the build output. The 30 formal blocks, 27 proof environments, 13 section and subsection headings, 47 labels and six publication links are unchanged from v20. The only changes are the [motivation for the intersection](../../versions/v21/complete.tex#L769-L772) and the [group extension observation](../../versions/v21/complete.tex#L1414-L1421). All 129 references resolve. The 47 label destinations are distinct. The PDF contains 142 named internal actions and one direct page action with valid targets. The log shows no warnings, bad boxes or missing characters. No unresolved marks remain in the extracted text. The PDF passes qpdf's syntax and stream checks.

The full v20 rendering was inspected. Of the 15 pages, only pp. 8 and 14 differ in the final rendering. Both changed passages are legible, with unchanged page boundaries and no clipping. The [calculation on p. 9](../../versions/v21/complete.tex#L843-L867) is identical to v20.

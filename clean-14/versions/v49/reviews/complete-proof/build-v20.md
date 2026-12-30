# Complete proof through v20 · build and length

[Frozen TeX](../../versions/v20/complete.tex) · [PDF](../../versions/v20/complete.pdf) · [v16–17 comparison](build-v17.md) · [Review index](README.md)

## Versions

| File | SHA-256 |
| --- | --- |
| [v18 TeX](../../versions/v18/complete.tex) | 23d178849de680fa9eeb2a3f50cfa1594e9a0deff15cdf8154f2291064d99eb4 |
| [v18 PDF](../../versions/v18/complete.pdf) | 45a324effb953981bae87e1df00f802ceed600dd1c8f6764c19ccc3e4712fa2f |
| [v19 TeX](../../versions/v19/complete.tex) | 61028f5a43ce3aa63755c958f55c3ad226a16929ad9356f55019ec798b59019b |
| [v19 PDF](../../versions/v19/complete.pdf) | 9690f73fbef429c3e0e2c59797a72742de76805ecd72c576d3a15d35e094c33a |
| [v20 TeX](../../versions/v20/complete.tex) | dadc53b62322ea34430cbccbddbb41bea51378aea52be8c42e3ee09ff84404e0 |
| [v20 PDF](../../versions/v20/complete.pdf) | 48621279392264d6fdb62735dac942ff2e54fae63ff540cf24a55e2c99ea53df |

The last reviewed proof before changing the product calculation was v18. Version 19 is a working snapshot taken during the writer's edit. The writer separated the two reasons for the equalities at a merge, clarified right absorption and explicitly distinguished the two suffixes before finishing v20. The mathematical argument and the statements are identical in v19 and v20. All checks of the completed revision refer to v20.

## Comparison

Counts are whitespace-delimited tokens in the LaTeX source, including commands. The first 72 tokens precede §1 in every version. All the complete proofs use the identical preamble and initial spacing, with A4 paper, 11-point type and 20 mm margins. Sections share pages. The v13 note has 11 pages. Each complete version has 15.

| Section | v13 | v16 | v17 | v18 | v20 | v20 − v18 | v20 − v16 | v20 pages |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1. Separation and tuples of witnesses | 890 | 1,593 | 1,589 | 1,595 | 1,595 | 0 | +2 | 1–3 |
| 2. Generating tuples at a prescribed root | 970 | 1,321 | 1,262 | 1,298 | 1,298 | 0 | −23 | 3–5 |
| 3. Computing the image | 1,876 | 2,494 | 2,781 | 2,799 | 2,836 | +37 | +342 | 5–9 |
| 4. Proof of the attainment theorem | 1,808 | 2,573 | 2,573 | 2,604 | 2,604 | 0 | +31 | 9–13 |
| 5. Uniformity and applications | 791 | 1,606 | 1,606 | 1,613 | 1,613 | 0 | +7 | 13–15 |
| **Total** | **6,407** | **9,659** | **9,883** | **9,981** | **10,018** | **+37** | **+359** | **15** |

The expansion to v16 added 3,252 tokens. Changing the two recursive power statements and supplying their proofs added 224 in v17. The seven clarifications added 98 in v18. The direct argument for the product adds 37 in v20, about 0.37% of v18. The calculation itself goes from 153 to 190 tokens. It now gives the common finite images, the order of replacement and the two suffixes explicitly. Version 18 has 1,534 lines and 74,840 bytes, v19 has 1,540 lines and 75,080 bytes (10,003 tokens) and v20 has 1,542 lines and 75,198 bytes.

## Build and checks

I ran the following command under `clean-14/`, copied the output to `complete.pdf` and verified that a repeat run found it up to date.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build complete.tex
~~~

- Relative to v18 the source diff has just two parts. [Lines 811–812](../../versions/v20/complete.tex#L811-L812) call the original word \(w\). [Lines 831–867](../../versions/v20/complete.tex#L831-L867) give the direct proof. The two recursive guarantees, construction, restriction, recovery of the factors and compactness argument have identical mathematical content. The text from the closing compactness paragraph to the end is byte-identical.
- All 30 statement blocks, 13 section and subsection headings, 47 labels and six publication links match v18. All 27 proof environments remain. Relative to v16 the only changed formal blocks are Lemmas 2.5 and 3.5. Both match the [statement packet](claims-v17.md). No sketch or editorial marker remains.
- All 129 references resolve to the expected labels. The 47 destinations are distinct and present. The PDF has 142 named internal actions and one direct page action with valid targets. The two additional references since v18 are to deletion and recording. There are no undefined references, warnings, missing characters or bad boxes in the final log. Extracted text contains no unresolved reference markers. The PDF passes qpdf's syntax and stream checks.
- Raster comparison to v18 shows changes only on pp. 8–10. I checked the page turn within the paragraph on finite images, the aligned calculation, the closure argument and example on p. 9, and the opening of the attainment proof and diagram on p. 10. The displays are intact. The first page of v19 and v20 renders identically.

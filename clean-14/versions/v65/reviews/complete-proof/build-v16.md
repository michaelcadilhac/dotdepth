# Delivered complete proof v16

[Source](../../versions/v16/complete.tex) · [PDF](../../versions/v16/complete.pdf) · [Comparison and review](README.md) · [Previous build](build-v15.md)

| Frozen artifact | SHA-256 |
| --- | --- |
| [v13 structured.tex](../../versions/v13/structured.tex) | 3c52e570278dbf4e4d54ca83b30e8c9940a9b16cd468c8855cd225d55cafac88 |
| [v13 structured.pdf](../../versions/v13/structured.pdf) | 1d741caa9e27253268e4ad034e19ed599adbc8e5d9809fcf76cec68ee19f1ed7 |
| [v16 complete.tex](../../versions/v16/complete.tex) | 37fe4b3d02f3bf9906b25f31a0b98a3274da4c9a6a21bda0a4769bbe3580f9ff |
| [v16 complete.pdf](../../versions/v16/complete.pdf) | 2ba93b017d89c23933af78af645f20c451adba12b866fd7ac41cbbc9ced8c38e |

## Build and verification

From clean-14/ run

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build complete.tex
~~~

The working PDF is the reviewed build output. The previous manuscript was never rebuilt. Both working pairs agree with the corresponding frozen copies. The additional v14 and v15 copies preserve each text actually reviewed.

- The log has no warnings, undefined references, missing characters, overfull or underfull boxes. All 47 labels occur once and retain their order. The 123 references resolve, including the new references to Lemmas 1.2 and 3.7 and equation (1).
- All 47 auxiliary destinations are distinct and present. The PDF has 136 named internal actions and one direct page action, all with valid targets. The six external links agree with the [publication record](sources-v14.md). The PDF passed qpdf's stream and syntax checks. Text extraction returned no unresolved markers.
- The coordinator inspected all 15 rendered pages of v14 and rechecked all ten changed pages of v15. A page-by-page comparison at the same resolution between v15 and v16 showed only p. 2 changed. Its two revised paragraphs, the tree diagram and the transition to Lemma 1.7 have been checked visually. The short final line of Lemma 4.9 remains on p. 12. No layout change was needed.
- All 13 section and subsection headings are identical to v13. Of the 30 theorem, lemma, proposition, corollary and definition blocks, 29 are byte-identical. The remaining change separates the two conditions on \(V\) at the beginning of Lemma 4.8. There are two examples, two remarks, two diagrams and 27 proof environments. No sketch remains.

## Section lengths at identical settings

The preamble and initial spacing match v13. Both manuscripts use 11-point type on A4 with 20 mm margins. The overlapping page ranges show where each section is printed. The source counts are whitespace-delimited LaTeX tokens including commands. Both totals include 72 tokens before the first section.

| Section | v13 pages | v16 pages | v13 tokens | v16 tokens | Change |
| --- | --- | --- | ---: | ---: | ---: |
| 1. Separation and tuples of witnesses | 1–2 | 1–3 | 890 | 1,593 | +703 |
| 2. Generating tuples at a prescribed root | 2–4 | 3–5 | 970 | 1,321 | +351 |
| 3. Computing the image | 4–7 | 5–9 | 1,876 | 2,494 | +618 |
| 4. Proof of the attainment theorem | 7–9 | 9–13 | 1,808 | 2,573 | +765 |
| 5. Uniformity and applications | 10–11 | 13–15 | 791 | 1,606 | +815 |
| **Whole manuscript** | **11** | **15** | **6,407** | **9,659** | **+3,252** |

The source grew from 1,099 lines and 50,103 bytes to 1,484 lines and 72,273 bytes. The two largest additions are the attainment details in §4 and the explicit choices of finite data and reductions for the applications in §5. The final clarification added 14 tokens to §1, with no change in pagination.

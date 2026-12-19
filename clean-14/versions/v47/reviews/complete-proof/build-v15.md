# Complete proof v15 · build and comparison

[PDF](../../versions/v15/complete.pdf) · [Source](../../versions/v15/complete.tex) · [Build of v14](build-v14.md) · [Accepted v13](../../versions/v13/structured.pdf) · [Index](README.md)

| File | SHA-256 |
| --- | --- |
| v15 complete.tex | 36e900c7c553e820e8ddfe501f721b8ef0709b41b1834888470af1d21d90a23e |
| v15 complete.pdf | e807d2b216ce5f01878a9ae95e44043204ab3ee78b43cef04e5dd8f00dace9b8 |

The [previous build record](build-v14.md) gives the hashes for both earlier versions. Source and PDF in the v15 directory match the working files. The same latexmk command produced the PDF. A repeat run reported it up to date. The source has no remaining sketch or editorial markers. The log has no warnings, missing characters, overfull or underfull boxes. All 47 labels are unique with distinct PDF destinations and all 123 uses resolve. The 136 named internal actions and the direct page action have valid targets. The six external publication links match v14. The PDF passed qpdf's syntax and stream checks and text extraction showed no unresolved reference markers.

The [v14 reading](reading-v14.md) covered all 15 pages. I compared the rendered pages at the same resolution and checked the ten with differences in v15. Pages 4, 5, 10, 13 and 15 rendered identically. The end of the pairs proof now keeps the empty set on its line. The new motivation on p. 2 leads into Lemma 1.7 and its proof starts on p. 3. The reversed comparison on p. 6, the reminder at the top of p. 8, substitution and the transition between pp. 8 and 9 remain legible. The scope of (3) on p. 11 and the use of the neighborhood on p. 12 are explicit. The presentation convention on p. 14 stays in the proof of Corollary 5.4. The short last line of the statement of Lemma 4.9 is unchanged.

## Length

The whole preamble and display spacing match v13 byte for byte. All three builds use 11-point type on A4 with 20 mm margins. The printed ranges include shared pages. The counts are whitespace-delimited LaTeX tokens, including commands, with 72 before the first section in each version.

| Section | v13 pages | v15 pages | v13 tokens | v14 tokens | v15 tokens | v15 minus v13 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1. Separation and tuples of witnesses | 1–2 | 1–3 | 890 | 1,499 | 1,579 | +689 |
| 2. Generating tuples at a prescribed root | 2–4 | 3–5 | 970 | 1,321 | 1,321 | +351 |
| 3. Computing the image | 4–7 | 5–9 | 1,876 | 2,495 | 2,494 | +618 |
| 4. Proof of the attainment theorem | 7–9 | 9–13 | 1,808 | 2,570 | 2,573 | +765 |
| 5. Uniformity and applications | 10–11 | 13–15 | 791 | 1,596 | 1,606 | +815 |
| **Total** | **11** | **15** | **6,407** | **9,553** | **9,645** | **+3,238** |

The source grew from 1,099 lines and 50,103 bytes to 1,483 lines and 72,210 bytes. Sections 4 and 5 gained the most text, with the two inductions at limits and the explicit reductions for the applications. The last revision added 92 tokens across the whole source. The 13 headings and 47 labels match v13 in order and content. A byte comparison of the 30 formal statement and definition environments found only the opening of Lemma 4.8 changed. Both examples, both remarks, both diagrams and all 27 proof environments remain.

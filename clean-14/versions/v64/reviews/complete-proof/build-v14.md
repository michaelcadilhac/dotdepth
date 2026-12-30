# First complete proof, v14

[Source](../../versions/v14/complete.tex) · [PDF](../../versions/v14/complete.pdf) · [Accepted note](../../versions/v13/structured.pdf) · [Index](README.md)

## Identity and build

| File | SHA-256 |
| --- | --- |
| v13 structured.tex | 3c52e570278dbf4e4d54ca83b30e8c9940a9b16cd468c8855cd225d55cafac88 |
| v13 structured.pdf | 1d741caa9e27253268e4ad034e19ed599adbc8e5d9809fcf76cec68ee19f1ed7 |
| v14 complete.tex | 73e7b97caa52b7a8335aa87416f656fc45d1b2477e7fc2abafaf1b18cb6f1e6e |
| v14 complete.pdf | ecd654c332771f15554d6ec055b67da2165304d69d82d13f1e0bfef46c49efc7 |

The v13 archive contains 79 files, including its brief, scientific record and review reports. The working structured.tex and structured.pdf agree byte for byte with the accepted copies. The new manuscript has its own source and PDF.

From clean-14/ the build command was

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build complete.tex
~~~

The PDF copied from the build directory is the one reviewed. There were no LaTeX warnings, missing characters or overfull or underfull boxes. The 47 unique source labels occur in their original order. All 120 reference uses resolve, up from 101 in v13. Each of the 47 auxiliary destinations is distinct and present in the PDF. The 133 named internal actions and one direct page action have valid targets. The PDF passed qpdf's syntax and stream checks. Extracted text had no unresolved reference markers. The [source record](sources-v14.md) identifies the six publication links and what they support.

I checked all 15 rendered pages, including the unfolded tree, the equations across pp. 7–8, the expansion diagram, the forest induction, the close of attainment on p. 13 and the last display. All fit within the page. The last symbol of Lemma 1.2's proof on p. 1 and the last word of Lemma 4.9's statement on p. 12 each have a short line to themselves. These are line breaks in running text.

## Like-for-like length

The preamble and display spacing are unchanged, with 11-point type on A4 and 20 mm margins. Counts are whitespace-delimited LaTeX tokens, including commands. Section counts run from the section heading to the next heading or the end of the file. The introductory source occupies 72 tokens in each. Printed spans include shared pages and cannot be added.

| Section | v13 pages | v14 pages | v13 tokens | v14 tokens | Change | Main additions |
| --- | --- | --- | ---: | ---: | ---: | --- |
| 1. Separation and tuples of witnesses | 1–2 | 1–3 | 890 | 1,499 | +609 | Lattice closure, the two compactness steps, syntactic images and lifts |
| 2. Generating tuples at a prescribed root | 2–4 | 3–5 | 970 | 1,321 | +351 | Projections, aligned cuts, limits and both rotations |
| 3. Computing the image | 4–7 | 5–9 | 1,876 | 2,495 | +619 | Recursion, both comparisons, an unmarked interior copy and witnesses for substitution |
| 4. Proof of the attainment theorem | 7–9 | 9–13 | 1,808 | 2,570 | +762 | Joint solutions, class exclusions, exact induction and the compact sets at bounded height |
| 5. Uniformity and applications | 10–11 | 13–15 | 791 | 1,596 | +805 | Effective choices, the covering reduction, atoms, idempotents and semilinear input |
| **Whole source** | **11** | **15** | **6,407** | **9,553** | **+3,146** | **1,099 to 1,472 lines, 50,103 to 71,539 bytes** |

All 30 theorem, lemma, proposition, corollary and definition environments agree with v13, in order and content. The two examples and two remarks retain their roles with expanded justifications. The 27 proof environments now contain no labelled sketches. No separate full-paper sections have been added.

# Structured note · build v5

| Artifact | SHA-256 |
| --- | --- |
| Source | `868bf3be5a02058fbb9436982962bd5875865ed77cccddf48cbce2c72ad5220c` |
| PDF | `4d72d1317ab1b96261a0a4f0261d984dfa66edf2e87e325a3f6080b47dedf0ac` |

The [preceding build](build-v4.md) is preserved under [versions/v4](../versions/v4/). Both versions use pdfLaTeX, A4, 20 mm margins and 11 pt. In clean-14 the build used

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build structured.tex
cp build/structured.pdf structured.pdf
~~~

The log has no unresolved references, LaTeX warnings, missing characters or box warnings. All 109 source references resolve among 49 distinct labels. The 121 named PDF actions target 42 existing destinations and the direct page target exists. All four external destinations match the preceding note. The new Tilson attribution follows the authorized passage. External publications were not consulted. The PDF passed qpdf's syntax and stream checks. The ten rendered pages were inspected in overview, with a closer reading of pp. 2–3.

## Length

Each estimate measures from one heading to the next at the same level in units of the available text height, counting intervening page breaks. This includes white space. Counts on the right use whitespace-separated source tokens including TeX. The row for §3.1 is part of §3.

| Passage | v4 pages | v5 pages | v4 tokens | v5 tokens |
| --- | ---: | ---: | ---: | ---: |
| §1 Separation and tuples | 1.36 | 1.34 | 839 | 849 |
| §2 Generation at a prescribed root | 1.25 | 1.61 | 680 | 1,003 |
| §3 Algorithm | 2.86 | 3.00 | 1,687 | 1,788 |
| §3.1 Level one | 1.03 | 1.15 | 584 | 673 |
| §4 Attainment | 2.82 | 2.76 | 1,724 | 1,725 |
| §5 Uniformity and applications | ends p. 10 | ends p. 10 | 709 | 709 |
| Whole file including preamble | 10 | 10 | 5,709 | 6,146 |

The proof of the stronger approximation has disappeared. The added space in §2 pays for the relational definition, the statement and shared proof of induction, separate proofs of splitting and generation, and the explicit closed-graph argument in splitting. Section 3.1 now checks the run operations on finite and profinite inputs. The §4 change redirects the dependencies. Section 5 is byte-identical. Line reflow accounts for small changes in the printed extent of comparable sections.

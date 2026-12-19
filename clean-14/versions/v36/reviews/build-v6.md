# Final build · structured note v6

| Artifact | SHA-256 |
| --- | --- |
| [Source](../structured.tex) | `4f8359562db84b0f302d3d1fc40769b8fd307028d8ba5a155ea64e6372d8eaa4` |
| [PDF](../structured.pdf) | `ed685f2c872a5eb17b5c4c066c73dcc56a4da801d027e7272dcc4514a6b8396e` |

The [v5 build procedure](build-v5.md) was repeated with latexmk and pdfLaTeX. Formatting, margins and page size match v4. The final log has no unresolved reference, LaTeX, font or box warnings. The 49 distinct labels resolve all 109 source references. The PDF has 121 named actions to 42 existing destinations and a valid direct page target. The four external link targets are unchanged. The citation to Tilson follows the supplied passage and has no external link. No external texts were consulted. The PDF passed qpdf's syntax and stream checks.

The four local changes from the [v5 reading copy](../versions/v5/structured.tex) clarify the left projection, the adjacent entries in the separation test, the joint existential statement, and the set that can gain entries at limits. Renderings by pdftoppm at 680 pixels on the long edge changed only on pp. 5, 6 and 8. I inspected all three after reflow.

## Extent relative to the preceding structured note

Estimates use successive heading positions measured by pdftotext, in units of the text height (297 mm less two 20 mm margins). The span includes page breaks and any white space before the next heading. For §5, which has no following heading, source counts show the unchanged size. The second measure counts all whitespace-separated tokens including TeX commands. The row for §3.1 is included in §3.

| Passage | v4 page span | v6 page span | v4 tokens | v6 tokens |
| --- | ---: | ---: | ---: | ---: |
| §1 Separation and tuples | 1.36 | 1.34 | 839 | 849 |
| §2 Generation at a prescribed root | 1.25 | 1.61 | 680 | 1,003 |
| §3 Algorithm | 2.86 | 3.00 | 1,687 | 1,819 |
| §3.1 Level one | 1.03 | 1.16 | 584 | 704 |
| §4 Attainment | 2.82 | 2.76 | 1,724 | 1,719 |
| §5 Uniformity and applications | ends p. 10 | ends p. 10 | 709 | 709 |
| Whole document including preamble | 10 | 10 | 5,709 | 6,171 |

The two sources contain 45,179 and 48,501 bytes. The [v5 comparison](build-v5.md) records the intermediate size. Most growth comes from §2, including the definition and separate proofs of splitting and generation. Section 3.1 now supplies the argument about runs and their extension to profinite words. The four v6 clarifications add 25 source tokens overall compared with v5. Section 5 has identical source in all three revisions.

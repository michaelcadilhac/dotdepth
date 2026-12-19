# Final build · version 9

| File | SHA-256 |
| --- | --- |
| [Source](../structured.tex) · [frozen copy](../versions/v9/structured.tex) | `1bfceb0265564598096a68b742fec7f1dffdd93fa8f6fd93fae3156854bfd937` |
| [PDF](../structured.pdf) · [frozen copy](../versions/v9/structured.pdf) | `7a0f3dfe3e597811f9fc8a9981e29d738af77ab054f3fa5864817f90131fc416` |

The [latexmk build](build-v7.md) and [v8 checks](build-v8.md) were repeated. The source and PDF match the frozen files byte for byte. No LaTeX, pdfTeX, font, box or unresolved reference warning remains. All 98 references resolve. The 45 labels have distinct existing targets. There are 110 named navigation actions reaching 38 distinct destinations and one direct page target. On p. 2 the targets for (*) and (1) are at vertical coordinates 446 and 241. The target for (2) is on p. 8 at 698. All four external targets agree with Paperman V. No external publication was opened. The PDF passed qpdf's syntax and stream checks. Text extraction gives no unresolved references or stray controls.

Comparing pdftoppm renderings with the long edge set to 680 pixels, only pp. 5, 8 and 9 differ from v8. I inspected the three changed pages. Lemma 3.5 refers specifically to the actual recursion. Section 4.3 recalls the fixed edge data and the conclusion of Proposition 4.4 identifies the prescribed root. These clarifications add 14 source tokens. The section spans are unchanged from v8.

## Comparison with version 6

Both versions use 11 pt on A4 with 20 mm margins. The new declaration of the closure operator is the only preamble difference. The table counts whitespace-separated source tokens including commands. Page spans between section headings use the [same method as v8](build-v8.md).

| Passage | v6 tokens | v9 tokens | Difference | v6 span | v9 span |
| --- | ---: | ---: | ---: | ---: | ---: |
| §1 Separation and tuples | 849 | 852 | +3 | 1.34 | 1.36 |
| §2 Generating tuples | 1,003 | 890 | −113 | 1.61 | 1.46 |
| §3 Algorithm | 1,819 | 1,773 | −46 | 3.00 | 2.92 |
| §4 Attainment | 1,719 | 1,789 | +70 | 2.76 | 3.05 |
| §5 Uniformity and applications | 709 | 739 | +30 | ends p. 10 | ends p. 10 |
| Total with preamble | 6,171 | 6,116 | −55 | 10 pages | 10 pages |

The sources have 48,501 and 48,315 bytes. Sections 2 and 3 together lose 159 tokens. The space used by the local generation argument, the limit clarifications and the explicit decision statements offsets much of this reduction. The [eight-page Paperman V PDF](../../clean-13/paperman-uniformity.pdf) and its [source](../../clean-13/paperman-uniformity.tex) still match commit eeb8153.

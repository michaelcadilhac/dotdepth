# Structured note v8 · build and comparison

| Artifact | SHA-256 |
| --- | --- |
| [Source](../versions/v8/structured.tex) | `ed6a6dfb59a11283694fa69d4e0ff1c6441c6677f80aa763b7a927f8c8ad0cbe` |
| [PDF](../versions/v8/structured.pdf) | `c407b89fa437698296979cd766546ac87f047a828859d5ca257e9d781ea20630` |

The [latexmk build](build-v7.md) was repeated with pdfLaTeX. The preamble differs from v6 only by the declaration of the closure operator. All 98 source references resolve. Each of the 45 labels has its own PDF destination. The 110 named navigation actions reach 38 existing destinations. The direct page target is valid. All four external URLs agree with Paperman V. No external publication was consulted.

The bound tagged (*) now uses an unnumbered equation environment. The bound and the merge rule have distinct destinations on p. 2 at vertical coordinates 446 and 241 respectively. The neighborhood inclusions point to p. 8. The log contains no duplicate destination, unresolved reference or box warning. The two closure formulas now use ordinary delimiters and no stray control characters appear in extracted text. The PDF passed the qpdf checks. All ten rendered pages were inspected.

## Length under identical formatting

Both notes use 11 pt on A4 with 20 mm margins. The first measure counts whitespace-separated source tokens including commands. The second measures the distance between successive section headings in units of the 257 mm text height, including page breaks. Subsections of §3 serve different purposes in the two notes.

| Passage | v6 tokens | v8 tokens | v6 span | v8 span |
| --- | ---: | ---: | ---: | ---: |
| §1 Separation and tuples | 849 | 852 | 1.34 | 1.36 |
| §2 Generating tuples | 1,003 | 890 | 1.61 | 1.46 |
| §3 Algorithm | 1,819 | 1,771 | 3.00 | 2.92 |
| §4 Attainment | 1,719 | 1,777 | 2.76 | 3.05 |
| §5 Uniformity and applications | 709 | 739 | ends p. 10 | ends p. 10 |
| Total with preamble | 6,171 | 6,102 | 10 pages | 10 pages |

The two sources have 48,501 and 48,235 bytes. Removing generation and merging the correctness arguments save space in §§2–3. Section 4 now includes the local graph argument, the names of the generators and clarifications of blocks and limits. Section 5 recalls the base quotient and makes the separability decisions explicit. A trial version with longer prose in §3 placed the last proof on an eleventh page. The writer tightened the prose without adjusting the layout.

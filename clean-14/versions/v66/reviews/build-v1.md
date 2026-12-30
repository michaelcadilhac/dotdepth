# Structured note · build 1

The writer froze version 1 for the [scientific comparison](scientist-v1.md) and [independent structure review](reviewer-v1.md). Both readers received this version before any further changes.

| Artifact | SHA-256 |
| --- | --- |
| Source v1 | `374c65be40013d3838d41f5e2d27e6cef3503a98f37b521050e7f6c26056a8f8` |
| PDF v1 | `e47231f8879672f3b5c1bc1cdb1adbd3e024f26ac0aa0aff2313749046a91e07` |

The build ran from clean-14 with latexmk in PDF mode, using pdfLaTeX and the build subdirectory. The final pass had no LaTeX warnings, undefined references, missing characters or box warnings. All ten pages were rendered and checked in overview. The sequence of sections and the two tree diagrams match the baseline.

- The source contains 49 distinct labels and 107 references. All resolve. The PDF contains 119 named GoTo actions and one direct page action. All targets exist. The four external URLs match Paperman V. This check concerns the link destinations, leaving external theorem statements and applicability for the complete-proof stage.
- The PDF passed qpdf's syntax and stream checks. Text extraction showed no unresolved question marks.
- Both builds use 11 pt type, A4 and 20 mm margins. Paperman V has 8 pages and 4,566 whitespace-separated source tokens. Version 1 has 10 pages and 5,693 such tokens. Section 4 accounts for the largest increase, including statements for the inductive steps and explicit references back to the joint equations and attainment.

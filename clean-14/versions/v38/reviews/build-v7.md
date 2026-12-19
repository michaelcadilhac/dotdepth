# First reading copy · structured note v7

| Artifact | SHA-256 |
| --- | --- |
| [Source](../versions/v7/structured.tex) | `8cae0b900ed9e50a85bca27e42fa3995e4a98fa953f1a41dcdeffb84f57f1853` |
| [PDF](../versions/v7/structured.pdf) | `f49767166c4549d392ca473de98a801f2c82d2b07bc28f986e348083e5cba10d` |

Built from clean-14 with latexmk and pdfLaTeX.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build structured.tex
```

All 99 references resolve to labels among 45 distinct labels. The PDF has 111 named actions to 38 distinct destinations and one valid direct page target. The four external targets agree with Paperman V. No external publications were opened. The PDF passed qpdf's syntax and stream checks.

The initial check for missing destinations missed a collision. A subsequent coordinate check showed that AMS.1 and equation.1 both point to the multiplicity bound on p. 2 at vertical coordinate 453. The numbered environment around the manually tagged bound reserved the destination intended for the merge rule. The correction is to use an unnumbered display for the bound while retaining the tag and label. Recheck actual destinations after the change.

The reading copy has ten pages. Its preamble differs from [v6](../versions/v6/structured.tex) only in declaring the operator for closure. At 11 pt on A4 with 20 mm margins, §2 contracts from 1.61 to 1.47 text heights, §3 changes from 3.00 to 3.13, and §4 from 2.76 to 2.82. Spans use vertical heading positions and include intervening page breaks. The sources contain 6,171 and 6,177 whitespace-separated tokens respectively, including commands and the preamble. The removal of the separate generation lemma saves 113 tokens in §2 together with the omission of the output set. The net changes in §§3 and 4 are +83 and +35. Section 5 changes one reference.

In the first PDF the two enlarged closing parentheses in the closure formulas on pp. 4 and 6 render but convert to a control character in pdftotext. The heading measurements ignore this character. Use ordinary delimiters and recheck extraction at the next build.

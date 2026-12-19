# First reading copy · version 10

| Artifact | SHA-256 |
| --- | --- |
| [Source](../versions/v10/structured.tex) | `94ebadb95e9e864baa0410071659fb1f12016db04c26811fdb79a63aa27a32f8` |
| [PDF](../versions/v10/structured.pdf) | `7f9643e4f66cd1c40eb8908944b33518790865f2d6062ec10726b8319aa7c943` |

Built in clean-14 with pdfLaTeX.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build structured.tex
```

All 100 references resolve. The 47 labels have distinct existing destinations. The PDF has 114 named actions to 41 destinations and one valid direct page target. The tags for the bound and the merge generator lead to different positions on p. 2. The tags of the two displayed conditions on contexts and the attainment neighborhood lead to pp. 4 and 8. The four external URLs agree with Paperman V. This comparison did not open external publications. No box, font, reference or destination warning was found. The PDF passed qpdf's syntax and stream checks and the text contains no stray controls.

The preamble differs from [v9](../versions/v9/structured.tex) only by removal of the declaration of the insertion closure operator. Identical 11 pt type on A4 with 20 mm margins gives 11 pages, up from 10. The final corollary and its proof occupy p. 11. The source changes from 48,315 to 49,050 bytes and from 6,116 to 6,242 whitespace-separated tokens, including commands. The counts in §§1–5 are 850, 962, 1,832, 1,767 and 759. A reading copy omitting all 27 proof environments was generated from this source to check reconstruction from the statements.

# First full review copy using sequences and finite tests

[Source](../../versions/v37/paper.tex) · [PDF](../../versions/v37/paper.pdf) · [Preceding version](../../versions/v36/) · [Earlier presentation](../../versions/v32/)

The v37 source has SHA-256 `1b4ae318ed2971026dc8356e63c14cbc8a023e18e18528ebc7ef265bfd69d15f` and the PDF has SHA-256 `32d9a72dbe260fb271a914850b34b48a75bda5fe0aa3b598e6ab96fbcd9682b4`. The command in `clean-14/` was `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build paper.tex`. The source did not change during the build.

The A4 article uses 11 pt type and 20 mm margins. The preamble, abstract and bibliography agree byte for byte with v36. There are 29 pages, after 28 in v36, 25 in v32 and 17 in the complete proof v27. The increase from v36 is 973 source fields (5.2%). The counts below use whitespace separators within the document environment, including commands and formulas. Spans estimate page lengths from the vertical positions of headings, rounded individually.

| Part | v32 fields | v36 fields | v37 fields | v36 pages | v37 pages |
| --- | ---: | ---: | ---: | ---: | ---: |
| Title and abstract | 266 | 243 | 243 | 0.33 | 0.33 |
| Introduction | 2,438 | 2,472 | 2,504 | 3.22 | 3.24 |
| Preliminaries | 1,603 | 2,461 | 2,690 | 3.52 | 3.75 |
| §1 Separation and tuples of witnesses | 2,080 | 2,413 | 2,514 | 3.58 | 3.75 |
| §2 Generating tuples at a prescribed root | 1,667 | 1,743 | 1,850 | 2.66 | 2.93 |
| §3 Realization images and their computation | 3,669 | 3,748 | 3,830 | 5.69 | 5.89 |
| §4 Proof of the attainment theorem | 3,329 | 3,439 | 3,778 | 5.00 | 5.32 |
| §5 Uniformity and applications | 1,889 | 1,905 | 1,988 | 2.79 | 2.90 |
| Conclusion | 124 | 124 | 124 | 0.21 | 0.20 |
| References | 265 | 265 | 265 | 0.65 | 0.65 |
| Total fields | 17,330 | 18,813 | 19,786 | | |

All 30 labeled statements remain. Relative to v36, Definition 2.1 states generation with limits, Lemma 4.7 proves stability of the generators under limits, and Lemma 4.8 puts the three needed conditions on all limits of nonempty products. The main results retain their hypotheses and numbering. The new account has 16 unnumbered facts and 44 proof environments, one more of each than in v36. The most substantial changes concern choosing the quotient in §4.3 and applying it twice in §4.4, along with the elementary development in Preliminaries.

## Checks

* The complete build, the build starting at the introduction (29 pages), and the build starting at Preliminaries (26 pages) all completed without warnings or bad boxes. The body has no reference to an introduction label, and neither front section defines a macro required in the body. The abstract has no profinite vocabulary. Human review separately assesses what the reader needs to know.
* All 48 labels and 169 reference uses resolve. The internal name `eq:precision` replaces `eq:neighborhood`. All 211 named PDF links and the single direct destination resolve. All 21 citation uses match 13 bibliography entries. The 13 distinct external link addresses agree with the source. These checks establish internal consistency and do not test remote availability.
* The PDF passed `qpdf --check`. Text extraction found no spurious controls, unresolved references or placeholders. The v13 and v27 source and PDF pairs remain byte-identical to the frozen copies. The coordinator inspected the full rendering at reduced scale, then read the opening, the convergence construction, the diagram and the comparison with Place at larger scale. The final page check follows the language review.

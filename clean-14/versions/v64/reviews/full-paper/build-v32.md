# Build and comparison · full paper v32

[PDF](../../versions/v32/paper.pdf) · [Source](../../versions/v32/paper.tex) · [Accepted complete proof](../../versions/v27/complete.pdf)

The archived source has SHA-256 acd536de3de042c99569f4fb4b8bd93e6b83a2721a779b717fb9c56002f5647a. The PDF has SHA-256 85043a8a1ba13458e1ac1a1a30fdaa2689c2023b0230a966b3971d74403a1fff.

## Mathematics

The [accepted proof](../../versions/v27/complete.tex) and its [PDF](../../versions/v27/complete.pdf) are unchanged. The [archive](../../versions/v27/) also fixes the brief, scientific record and review tree at acceptance. The proof retains the transfer from either separation procedure, the common-witness theorem, the covering consequence, the same rooted relation, the algorithms, the independent proof of attainment and the conditions for uniformity. Neither the input oracles nor the bounds on multiplicities have changed. No complexity guarantee has been added.

Two additional arguments make the scope of the theorem easier to state. For each finite word \(w\) take the base tests eventually true on \(w^{n!}\), with a threshold for each test. Finiteness of this collection of answer sets is equivalent to finiteness of \(E(P)\) by density, continuity and the fact that idempotents are fixed by the power map. For the comparison with Place fix a shape, levels by depth and vertex images, then take one convergent subsequence of whole assignments. This yields a profinite realization preserving the comparisons on every edge. Neither argument adds a procedure for finding a recording morphism when the base varies.

## Exposition

A first-year TCS doctoral student now encounters separation in both directions on two small languages, then marked products, the connection with logical alternation and the index condition. The \(ab,ba\) example shows how agreeing finite images can conceal the absence of a common witness. The introduction credits earlier compatible sets of chains, junctures and Thomas Place’s trees. It distinguishes arbitrary finite height with levels by depth from the \(\Sigma_{2,3}\)-trees computed for an alphabet-compatible morphism. The new algorithm accepts independent levels on the input edges. The [historical note](../../science/place-introduction-v24.md), [publication checks](sources-v28.md) and [quantifier conventions](ranks-v29.md) give the evidence and the precise scope of the comparison.

Finite automaton transformations, syntactic monoids, coordinatewise products, density, compactness, clopen tests and the quotient by the base are introduced before the numbered sections. The overview explains the shortcut condition and the two weaker comparisons. The relational morphism \(D_T\) remains the central object. The proofs explain how a different middle recovers the same output and how finite precision controls equations gained at a limit. The conclusion separates the positive half-level result from integer levels and the effective inputs for changing bases.

## Length

The preamble is identical to v27, with one column, 11 pt type, A4 paper and 20 mm margins. Page equivalents measure distances between the first lines of consecutive sections in units of the usable page height. The last section ends at the final reference. Partial pages are rounded. The source counts use whitespace-delimited fields within the document, including LaTeX and math.

| Part | v27 pages | v32 pages | v27 source fields | v32 source fields |
| --- | ---: | ---: | ---: | ---: |
| Title and abstract | 0.06 | 0.35 | 21 | 266 |
| Introduction | — | 3.00 | — | 2,438 |
| Preliminaries | — | 2.13 | — | 1,603 |
| §1 Separation and tuples of witnesses | 2.51 | 2.89 | 1,750 | 2,080 |
| §2 Generating tuples at a prescribed root | 2.01 | 2.41 | 1,294 | 1,667 |
| §3 Computing the image | 4.85 | 5.48 | 3,077 | 3,669 |
| §4 Proof of the attainment theorem | 4.12 | 4.85 | 2,706 | 3,329 |
| §5 Uniformity and applications | 2.37 | 2.73 | 1,601 | 1,889 |
| Conclusion | — | 0.22 | — | 124 |
| References | 0.57 | 0.65 | 220 | 265 |
| **Actual PDF pages and document totals** | **17** | **25** | **10,669** | **17,330** |

The entire TeX files have 10,722 and 17,383 fields. The largest additions are the introduction and preliminaries. Within the proofs, §§3–4 add explanations of the recursive comparisons, of the equations required simultaneously, and of the use of a finite quotient at products and limits. All 26 proof environments remain. Comparing 35 blocks with v27 after whitespace normalization, all theorem, proposition, corollary and lemma statements are unchanged.

## Rendering

Run the following in the paper directory. The build directory holds the auxiliary files.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build paper.tex
cp build/paper.pdf paper.pdf
~~~

The build completed without undefined references or citations, multiply defined labels, missing characters, box warnings or requests for reruns. All 48 labels retain their order from v27 and resolve to distinct targets. Checks against the auxiliary file and PDF gave 166 reference uses, 20 citation commands for 13 entries, 199 named internal links and one direct destination, all present. The 13 distinct external URLs match the source. The PDF passed qpdf's syntax and stream check. URL comparison tests link construction. For the sources actually consulted see the [publication checks](sources-v28.md) and [convention check](ranks-v29.md).

The coordinator inspected rasterizations of all 25 pages and checked page numbers and text bounds. The diagram in Definition 1.3 stays with its definition on p. 7. Theorem 3.1 and its product formula are on p. 12. The two displays of Lemma 3.5 now stay together on p. 13. Lemma 3.7 is stated on p. 14. The rotation calculation is on p. 16. The split and its two equations are together on p. 18. The class conditions and Definition 4.5 appear on p. 19. The end of attainment and the beginning of uniformity share p. 22. The conclusion spans pp. 24–25. All references fit on p. 25. The inspection covered all of v31 and the reflowed pages of v32 (8, 9, 12 and 17–25). The other page images were byte-identical. No clipping, collisions or missing figures were apparent. This was a production check, without a separate copy-editor review.

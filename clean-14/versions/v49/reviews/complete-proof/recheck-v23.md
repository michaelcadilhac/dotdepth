# Section 3 · focused review and build of v23

[Frozen source](../../versions/v23/complete.tex) · [PDF](../../versions/v23/complete.pdf) · [v21 source](../../versions/v21/complete.tex) · [v21 PDF](../../versions/v21/complete.pdf) · [Architect’s proposal](architect-sections-v21.md)

**Scope.** The author chose the preferred arrangement and requested a focused review. The [v21 archive](../../versions/v21/) holds 116 files. I checked the original manuscript pair, brief and scientific and review records against the archive before the writer began. The returning architect and scientist first checked the planned order and its prerequisites. The same writer revised §3 alone.

## What moved

| v21 | Revised | Mathematical role |
| --- | --- | --- |
| Theorem 3.2 | Theorem 3.1 | Attainment at a prescribed root after adding one new edge of multiplicity one. The reverse inclusion remains in §4. |
| Corollary 3.3 | Corollary 3.2 | Exactness on input trees. |
| Example 3.4 | Example 3.3 | A single edge of multiplicity two and two separate edges need not generate the same tuples. |
| Proposition 3.1 | Proposition 3.4 | Computation of the finite image on every tree satisfying \((*)\). It now introduces §3.1 beside the neighborhood lemma. |
| Lemmas 3.5–3.7 | Same numbers | Neighborhoods, termination of all recursive calls and determination of the merge outputs. |
| Example 3.8 | Same number | Strict inclusion of the root preimage in the constructed neighborhood. It stays after substitution. |
| Deduction of Theorem 1.4 after Corollary 3.3 | Final proof of §3 | Apply computation and input-tree exactness to the augmented morphism, then forget the recording coordinates. |

The proof of Theorem 1.4 now follows both results it invokes. Both parts of the induction use the recursive comparisons. The image part generates a finite submonoid by multiplication. The neighborhood part uses regular substitution and can require additional requests on \(T^+\). There is one conclusion to the joint induction after the passage to the closure. The separate calculation of the product powers remains inside the neighborhood argument.

## Preservation

- The preamble, §§1–2 and §§4–5 match v21 byte for byte. The 30 theorem, proposition, corollary, lemma and definition blocks agree verbatim after accounting for their order. Both examples, both remarks, all 35 unnumbered bracket displays, the four equation environments and both lists are unchanged.
- The text from the first recursive comparison through termination and the merge argument is preserved. The finite-generation paragraph is identical. It has a run-in heading instead of its own proof environment. This accounts for the decrease from 27 to 26 proof environments. The neighborhood proof closes the joint induction explicitly by naming both results.
- The short introduction of substitution now describes the recognized language of sequences directly. The substitution list, restriction, reconstruction, product calculation and compactness argument up to the concluding sentence of the induction are unchanged. The last proof of §3 recalls the augmentation of the input morphism and projection at each vertex.
- Numbered references use the same labels. The three literal matches for the old numbers in the TeX are two external citations and a diagram coordinate. The reverse inclusion on p. 13 now refers to Theorem 3.1.

## Focused readings

- **Architect.** The source and rendered pages 5–9 implement the preferred order. The opening separates exactness on input trees from computation on bounded trees. Both parts of the induction are complete before Example 3.8. Theorem 1.4 follows the two statements it needs. No placement issue remains.
- **Scientist.** The [preservation check](../../science/complete-v23.md) confirms exactness at the same prescribed root, the scope of the image computation, both recursive guarantees and the calls needed by substitution. The higher-level comparison still tests \((m,p)\). The final projection recovers exactly the images for the original morphism. No new proof obligation arose.
- **Returning student.** The reader used the [v20 reading](readings-v20.md) and [v21 recheck](recheck-v21.md) to inspect the revised source and rendered pp. 5–9 in order, subsequent references and reflow. The contrast between a doubled edge and two edges is easier to follow immediately after Corollary 3.2. Stating Proposition 3.4 and Lemma 3.5 together clarifies the extra calls. Lemma 3.7 remains the most demanding step, but \(e(emf)f=emf\) explains why the same premise is available to substitution. The student traced the restriction with the nonemptiness monoid and \(p_0=0\). The target equality just before the page turn leads into the replacements on p. 9. The order of augmentation and projection in the closing proof is clear. **Acceptable for the stated reader within the reviewed scope.**

The earlier checks of unchanged material stand. There was no new whole-manuscript audit. The requested complete-proof stage ends here.

## Build and length

| Version | Pages | §3 source tokens | Total source tokens |
| --- | ---: | ---: | ---: |
| [v21 baseline](build-v21.md) | 15 | 2,845 | 10,027 |
| [v22 first arrangement](../../versions/v22/complete.pdf) | 16 | 2,954 | 10,136 |
| [v23 final](../../versions/v23/complete.pdf) | 15 | 2,877 | 10,059 |

The same whitespace-delimited LaTeX count includes commands. Version 22 placed the last three lines on an extra page. The writer tightened the opening, induction announcement, introduction to substitution and final deduction. The final version adds 32 tokens, about 0.32% of v21. The 11-point type, margins and spacing are unchanged.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build complete.tex
~~~

I ran this from clean-14/ and verified a repeat run reported the PDF up to date. The active files match the frozen copies and the PDF matches the build output. The log has no warnings, bad boxes or missing characters. There are 47 distinct labels and destinations, 133 resolved references, 146 named internal actions and one direct page action with valid targets. The external URLs are unchanged. The PDF passes qpdf's syntax and stream checks. I compared all rendered pages with v21 and inspected the six changed pages. Pages 5–9 carry the new order. On p. 13 only the number in the reference to Attainment changed.

| File | SHA-256 |
| --- | --- |
| complete.tex | 50b3c8f9b20d6c9216f88cc43b14e08f8ada363342336f4def558578d49044fb |
| complete.pdf | abe36dff63e02d40f12c72ac3804b95399f7bdea719b2263e28d035330eed137 |

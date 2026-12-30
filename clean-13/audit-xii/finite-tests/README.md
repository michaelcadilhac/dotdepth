# Paperman XII · From generation to finite tests

[TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Brief](PROJECT-BRIEF.md) · [Inventory](inventory.md) · [Scientific check](science.md)

The frozen [source](baseline/paperman-xii.tex) is f05929ba and the [rendering](baseline/paperman-xii.pdf) is 7718c5cb. The coordinator used the project’s TCS-writer revision 32a693f, with the named profiles below and no substitutions. This review covers the expert note’s revised argument and its dependencies.

## Scope and order

The baseline readers identified two missing connections. The text anticipated a common root without saying why there might be different roots. It also introduced maps from ordinary trees before giving the implication they would establish. The author accepted four subsections of §6, one lemma on effectiveness, and a statement of the entire ordinary computation in §7. The opening reduction remains in prose. The proof of Corollary 7.2 uses Theorem 7.1 and the pairs lemma. Section 8 retains its own procedure.

The continuing tcs_scientist checked the mathematical scope before writing. The sole tcs_writer integrated the changes and maintained the inventory. A preliminary build at cc0a519e ran to twelve pages. The writer shortened the new passages and made the steps of the ordinary algorithm explicit.

## Independent readings of 6fc33307 and 5de99747

* The tcs_auditor reconstructed the effectiveness and enumeration results independently from definitions and permitted dependencies before receiving the revised proofs. An omitted line in the excerpt was supplied after the first attempt. The auditor had recovered the same finite dependencies and confirmed the agreement. The subsequent check traced the strict decrease for substitution through every root order, the finite dependence required in Lemma 6.8 even with an infinite family, and the identity on the reduced tree at exactly round n−1. The auditor found no missing mathematical step and checked the extension to the modified tests.
* A fresh tcs_argument in architecture mode reconstructed the algorithm from statements and standalone prose before seeing the proofs. The two pending obligations were the use of the common root to preserve agreement and the computation of the threshold. The reader then checked the actual construction, the rotation in the proof of Lemma 6.10, the index in Theorem 7.1, the use of the accepting sets and the inventory.
* The returning tcs_argument in progression mode found the two previously missing connections at the opening of §6.1 and after Definition 6.3. The reader could locate the two correctness arguments and suggested stating the existential choice of lift explicitly in §7.
* The returning tcs_precision found the scope of the product convention, the restrictions on sources, and the status of the witnesses and thresholds recoverable. The reader suggested saying explicitly which components of the pairs in Lemma 5.3 are multiplied.
* The continuing tcs_scientist checked the revised text, links, inventory and consequences through §8. The mathematical guarantees, fixed-base uniformity and varying-base requirements are unchanged.
* A fresh tcs_student read all twelve pages of the [first reviewed rendering](reviewed/paperman-xii.pdf), with [source](reviewed/paperman-xii.tex). Before opening the proof of Theorem 7.1 the student reconstructed the enumeration, all lifts, the recursive calls for the threshold, the finite radius, the ordered oracle queries, synchronous deletion and the return to original vertices. With one letter, the trivial base and trivial monoid, the student reduced two level-one leaves to one, computed a threshold of three for the identity, used radius four and recovered the three-vertex map. The proof confirmed the account. The reader checked Corollary 7.2 and the affected dependencies to the end and found no remaining point needing an explanation.

The [diff as first reviewed](reviewed/paperman-xii.diff) has SHA-256 prefix d8afb30d. The initial reading covered 6fc33307. The ordinary decision paragraph crossed a page boundary, separating the radius from the word “test”. The coordinator requested the same run-in heading as §8, a single-page presentation of §7 and local clarifications of the product, the construction of comparisons and the successful-lift condition.

## Final verification

The proof auditor checked the three textual clarifications in 1f84d97d against the earlier reading, including the computable choices in comparisons and the successful-lift condition. The only subsequent change replaced the samepage wrapper around §7 with a page break before its heading. The continuing scientist verified that change and the [resulting diff](paperman-xii.diff). The same independent student rechecked pp. 6–12 of the final rendering, including the example used in the first reconstruction. The progression and precision readers rechecked the clarifications. No objection remains in this scope. These were focused follow-up readings of the changed passages.

The tcs_build profile ran the following in clean-13 and copied the checked PDF alongside the source.

```sh
latexmk -norc -pdf -outdir=build/finite-tests -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
qpdf --check build/finite-tests/paperman-xii.pdf
```

The final source is `9bb218b094696b85abf06bc2d94649999b30676a7277247f3151bc32217b81c7` and PDF is `aed8b1dd839d7a28736fe282bbf67457b6b1601098b178097ab9f1b1e4aeb398`. The last LaTeX pass had no warnings, unresolved references or box diagnostics. All 101 internal links resolve. The coordinator verified the patch forward and backward with zero fuzz. Sections 1–5 are byte-identical to the baseline and §8 has two references adjusted for the new reduction. The note grew from 5,966 to 6,310 TeXcount text words and from 11 to 12 pages under the same typography. Page 10 contains §7 in full. The proofs of the two main theorems and the final bases paragraph occupy page 12.

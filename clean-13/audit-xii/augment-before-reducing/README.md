# Paperman XII · Augmentation before reduction

[TeX](final/paperman-xii.tex) · [PDF](final/paperman-xii.pdf) · [Unified diff](paperman-xii.diff) from the [original TeX](baseline/paperman-xii.tex) · [Original PDF](baseline/paperman-xii.pdf)

This [expert-note revision](PROJECT-BRIEF.md) uses TCS-writer `26a453d`. The [scientific record](science.md) and [inventory](inventory.md) trace the computation and its dependencies. The named profiles below were instantiated without substitutions. This was a focused integration and verification, with a complete student reading. It was not a full-paper referee review.

## What changed

§6.1 first obtains a morphism satisfying $(*)$. Applying the algorithms to the product image gives all projected realizations under the product. The caller then drops the second coordinate. The inner problem therefore assumes $(*)$ and works with ordinary maps into the current monoid. The algorithm reduces each map separately and retains the full map for each successful test. In particular, equality after forgetting a coordinate would be insufficient for deciding which subtrees to copy while working under the product morphism. The new order can keep more distinct siblings. The existing bounds use the working monoid throughout.

The decision procedures in §§7 and 8 each receive a reduced input. Traversals still require their own reduction. The definition and uses of a lift of a finite map disappear. Lifting of comparisons and cuts remains unchanged. All of §§1–5 agree byte for byte with the input. Of 47 formal statements and definitions only Lemma 6.1 changed.

## Independent readings and resolutions

* `tcs_scientist` established the reduction before drafting and rechecked all revisions, including the case of a nonsurjective morphism. `tcs_writer` was the sole manuscript editor.
* `tcs_auditor` returned an [independent first attempt](first-attempt.md) before opening any draft. The auditor checked the written construction, the differing assumptions on the two oracles, the bounds, the two algorithms and their applications. The final verdict was sound, including the distinction between the optional enumeration of onto morphisms and the general input morphism.
* `tcs_argument` in architecture mode returned the reconstruction before seeing proofs, then the [paragraph and environment assessment](paragraphs.md) before seeing the inventory. A separate `tcs_argument` in progression mode followed the same computation in order. Both identified the ambiguous “both tests” in the [first draft](reading/paperman-xii.tex). The [revision](wording/recheck.diff) names the ordinary and arbitrary tree algorithms and locates the varying-base qualification outside Lemma 6.1. Both readers accepted these repairs. The reference to §6.1 at the end of the proof of Theorem 3.2 already returns to the shared reduction.
* A fresh `tcs_student` read all 15 pages of the [first rendering](reading/paperman-xii.pdf), recording the algorithm reconstructions in order. In a unary example, two sibling values with the same parity but different occurrence coordinates had to remain distinct. The student also reconstructed the positive and negative tests using an ordinary edge and a bidirected block. Some page crops exposed the start of the ordinary correctness proof and the short proof for the auxiliary automaton alongside their descriptions. The student recorded the principal computations before §§6.4–6.6 and §8.5. The same reader inspected the incremental changes and pages 6–15 of the final PDF. Both returns to the original morphism were clear. Further reminders of the level bound and morphism were judged optional. No objection remains within scope.

## Delivery checks

The [wording revision](wording/paperman-xii.pdf) left the heading of §8.7 and its first sentence at the bottom of page 14. The [last change](final/recheck.diff) keeps these with Lemma 8.12 on page 15. The auditor confirmed textual identity apart from the pagination commands. The coordinator inspected the affected pages.

`tcs_build` ran pdfLaTeX twice with `-interaction=nonstopmode -halt-on-error -file-line-error` for the [delivery build](../../build/augment-before-reducing/delivery/paperman-xii.log). The final log has no warnings, unresolved references or box diagnostics. All 167 internal references have a unique destination among 68 labels. Page count remains 15. TeXcount reports 8,536 to 8,427 body words, and 67 heading words both times. The installed counter emitted its two Perl precedence notices on both inputs.

The final TeX and PDF have SHA-256 prefixes `efa559955180` and `78583c7d77ee`. They match the live copies. The patch applies to the baseline with zero fuzz and recreates the delivered source.

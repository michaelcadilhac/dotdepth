# Place’s trees in the revised paper

[Scientific derivation](place-v61.md) · [Manuscript](../versions/v64/paper.tex) · [PDF](../versions/v64/paper.pdf) · [Uses of the statements](../reviews/full-paper/uses-v61.md)

The derivation for v61 left a check of the implemented proof outstanding. The scientist compared both implications with [Place, §§II.A, III.A and IV.A–B](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6) before the edit and then checked the revised proofs. An independent auditor established the equivalence from the definitions before seeing the candidate argument.

## What the comparison establishes

In §1.2, the word at the internal vertex is \(v_1\) of [Place, Figure 6](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6). Its image in Figure 7 is \(s_1\). The same \(v_1\) is compared with \(u\), \(w_1\) and \(w_2\). The restriction to alphabet-compatible morphisms in [Place, Proposition 20](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=8) is unnecessary for Corollary B.1.

For a given sequence of positive levels, Appendix B takes the set of candidates from Place, including empty child sets. At each depth the next component of the sequence determines the level of every edge. Each child occurs once in its parent’s set. Occurrences in different subtrees are separate vertices. The edge multiplicity is one. At a fixed rank the witnesses for the subtrees can be combined because the comparisons to their roots use the same parent word. At height zero only reachability of the label matters.

* Starting with assignments for all bounds, take one common subsequence of the tuples of words. Its indices tend to infinity. By Appendix A.1 every language at the relevant positive half-level over the trivial base is a finite union of finite intersections of Place’s sentence languages. For a fixed language a sufficiently large bound therefore suffices. Eventual agreement for regular languages gives every edge comparison at the limit. All vertex images persist.
* Starting with a realization, fix one bound. The induction on rank with a fixed list of free variables gives finitely many languages. Appendix A.1 puts each relevant language in the required level. At each vertex choose one finite word agreeing with the profinite word under the original morphism and a common recognizer for the finitely many languages. It then witnesses all incident edges simultaneously. The finite words may depend on the bound. Neither implication assumes that conversion between syntaxes preserves quantifier rank.

The equivalence decides which candidates to keep. Over the trivial base, separation amounts to testing whether either language is empty, and the one-element morphism distinguishes the single idempotent image. Proposition 7.1 supplies uniformity in the alphabet. Compute the finite image first to reject impossible labels and make the morphism onto. Theorem 3.5 then computes the simultaneous images for each remaining tree. No bound at which the rank comparisons stabilize is required. Theorem 3.5 is established independently in §5.5 using the attainment argument of §6.

## Other dependencies

Corollary 4.13 now invokes Lemma 4.7 for soundness and Theorem 4.12 for successive attachments. The proof by substitution retains coverage, equality of sets of powers and the finite image at the root. Equality of powers handles empty preimages directly in the first comparison. The image computation still uses Corollary 4.6. Reconstruction in Lemmas 6.7 and 6.8 invokes the last assertion of Lemma 6.2 at the root of the list in question. In particular the list for a merge at \(h\) is chosen there. The case of a merge on an old edge still uses Lemma 6.1. The recognizers in 7.4 already imply regularity. In Appendix A.5 the criterion for convergence justifies continuity and is also used in 7.2.

No hypothesis or conclusion of the transfer theorem, either separation procedure, the uniformity results or the existing applications has changed. The new application is the computation of Place’s whole finite set of trees. The checks above concern the changed arguments and their uses. For the unaffected external inputs the existing source checks continue to apply.

The scientist confirmed the final correction on p. 4 and its connection to B.1 on p. 35. The implementation check is complete. There is no outstanding scientific objection. The [reference table](../reviews/full-paper/references-v64.md#length) identifies the checked source and PDF by their SHA-256 hashes.

# Place’s trees and the role of auxiliary results in v61

[Source](../../versions/v61/paper.tex) · [PDF](../../versions/v61/paper.pdf) · [Preserved v60](../../versions/v60/) · [Scientific derivation](../../science/place-v61.md) · [Uses of results](uses-v61.md) · [Lengths](references-v61.md#length)

## Before editing

The scientist and a separate auditor checked the definition against [Place, LICS 2015, §§II.A, III.A and IV.A–B](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6). The auditor first received the hypotheses and proposed equivalence alone and attempted an independent proof before seeing the candidate argument. The architect independently reconstructed the paper from the statement sequence before comparing it against the full proofs.

The original implication in Lemma 3.7 has no use in the transfer theorem. The converse is essential if we want to decide membership in the set defined by Place. A fixed rank and finite alphabet give only finitely many different sentence languages. This permits matching the finite image and all those languages at once at each vertex. The proof in the other direction needs one subsequence for the whole tree. No effective stopping rank is required. The algorithm uses Theorem 3.5 on the finitely many candidates, retaining exactly the trees whose labels occur simultaneously.

The introduction identifies the roles of Figure 7 and the algorithm of [Place, Proposition 20](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=8). Section 3 now ends with covering. Appendix B gives the statement and proof of Corollary B.1. The authorial [rule for proved statements](../../PROJECT-BRIEF.md#what-each-proof-contributes) also applies to conclusions within a lemma and arguments in prose.

## Review of the fixed manuscript

The scientist verified the diff and affected proofs against the full argument, including the rendered pages for Appendices A.1, A.5 and B. The proof works for arbitrary finite target monoids by first discarding labels outside the image. At height zero it asks for a single reachable label. The empty alphabet also causes no exception. The syntax argument in A.1 uses the order of quantifiers on a path without assuming a rank-preserving conversion. The scientist suggested naming the prefix condition more precisely and spelling out the uniform inputs of Proposition 7.1 when varying the alphabet.

The language editor read the affected passages in the source and PDF and found no blocking issue. The editor also suggested tying the two children to Figure 7 and introducing a fresh list of equations for the rooted merge case of Lemma 6.7. The preceding case has a different root.

The adversarial reviewer independently read all 3,470 lines and inspected all 35 pages. The review included the statement dependencies, examples, external inputs, both appendices and uniformity. No unsupported mathematical implication was identified. The reviewer pointed out that Gehrke, Grigorieff and Pin call the implication from \(u\) to \(v\) a [profinite equation](https://doi.org/10.1007/978-3-540-70583-3_21). The wording in §2 should reflect that usage. The recommendation on p. 2 was to avoid suggesting that one global prefix defines the whole fragment, leaving the formal convention in §2.

The architect compared the actual source with the reconstruction and the statement-use table. The table now also traces the logical result to the trivial base and specifies which images the auxiliary morphism distinguishes. There is no further structural objection.

The independent student began a separate full sequential reading of this revision. The final report will identify the completed scope and disposition of the student findings. No independent student approval is claimed at this point.

## Build

The 35-page PDF, the version without the abstract and the version beginning with the preliminaries all compiled. The 35 contents entries, 41 bookmarks, 289 reference uses and 24 citations to 13 entries were checked. All 41 statements had cross-references. The printed heading and hyperlink for Lemma 5.2 are on p. 18 even though its auxiliary label gave p. 17. The reference table uses the printed page. The opening of Appendix B falls at the bottom of p. 34, with the rest on p. 35. The next pass will keep the appendix together.

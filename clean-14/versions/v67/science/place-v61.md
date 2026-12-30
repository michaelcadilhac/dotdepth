# Place’s trees and profinite realizations

[Baseline source](../versions/v60/paper.tex) · [Baseline PDF](../versions/v60/paper.pdf) · [Earlier one-way argument](structure-v60.md) · [Rank conventions](../reviews/full-paper/ranks-v29.md)

This is the scientific justification for strengthening [Lemma 3.7 of v60](../versions/v60/paper.tex#L1082-L1116) and applying [Theorem 3.5](../versions/v60/paper.tex#L1005-L1015). Both implications and the computation below are established. The argument concerns the trivial base. The proof of Theorem 3.5 is independent of Lemma 3.7.

## Objects and quantifiers

Fix a finite alphabet \(A\), a morphism \(\mu\colon A^*\to M\) into a finite monoid, \(h\ge 0\) and a tuple \(\mathbf i=(i_1,\ldots,i_h)\) of positive integers. The base is \(\mathcal B=\{\varnothing,A^*\}\). Write \(\mathcal V_i\) for level \(i-\tfrac12\) over this base. For profinite words \(u,v\), \(u\le_i v\) means that \(u\in\overline H\) implies \(v\in\overline H\) for every \(H\in\mathcal V_i\).

Thomas Place, [*Separating Regular Languages with Two Quantifier Alternations*, LICS 2015](https://doi.org/10.1109/LICS.2015.28), writes \(\alpha\) for the morphism. Page references here are to the [author’s LICS text](https://www.labri.fr/perso/tplace/Files/LICS15.pdf).

* [Section IV.A, p. 5, Figure 2 and Remark 13](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=5) gives the finite sets of trees \(M(0)=M\) and \(M(r+1)=M\times 2^{M(r)}\). Keep the prescribed height as part of the type. In \((s,S)\) the root has label \(s\) and has one child for each member of \(S\). The set \(S\) can be empty even at positive remaining height.
* [Section IV.B, p. 6, Figures 6 and 7](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6) defines the witnesses recursively. At bound \(q\ge1\), a word at a vertex must have the indicated image. For each child there must be a word above that very word in the rank comparison for the next level, witnessing the child tree for the suffix of \(\mathbf i\) at the same \(q\). At height zero only the image is prescribed. The set \(T_{\mathbf i}[\mu]\) is the intersection of the sets \(T_{\mathbf i}^q[\mu]\) over all positive bounds.

For \(\tau\in M(h)\) draw its occurrences as a finite rooted tree with the root at depth zero. Give each edge from depth \(d-1\) to \(d\) the label \((i_d,1)\). Retain the tuple of prescribed vertex images separately, using any fixed order of the children. This gives an [input tree in Definition 3.4](../versions/v60/paper.tex#L956-L997). Distinct child trees can have the same root image. Occurrences below different parents are separate vertices. Empty child sets impose no extra conditions.

By induction on the remaining height, \(\tau\in T_{\mathbf i}^q[\mu]\) iff there is a simultaneous assignment of words to these vertices with their prescribed images and the rank-\(q\) implications on all edges. Indeed, with the parent word fixed, choose each child witness together with its recursive assignment and combine them on the disjoint subtrees. Conversely, restrict a simultaneous assignment to each child subtree. This induction also proves the correspondence if the root word is prescribed. A vertex has one word in its incoming comparison and in every outgoing comparison. The assignment may change with \(q\).

Conversely, an input tree with the indicated levels by depth and prescribed images can be represented in \(M(h)\) for any prescribed height \(h\) at least its greatest depth, with a level specified at each depth up to \(h\). Use an empty child set at a leaf above depth \(h\). Form child sets from the bottom up. When identical labelled child trees coalesce in a set, a witness for one occurrence can be copied into all occurrences, and from any solution one may retain just one copy. This argument applies recursively with the parent fixed, for words and for profinite words. Equal root labels alone do not warrant this identification.

## The two facts about sentences

[Place, §II.A, p. 2](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=2) uses all of \(A^*\), the order on positions and letter predicates. A \(\Sigma_i\) prefix with \(i\) nonempty alternating blocks starts with an existential block. With fewer blocks either initial quantifier is allowed. Thus a universal initial block uses the second of the manuscript’s \(i\) possibly empty blocks. Equality can be expressed by \(\neg(x<y)\land\neg(y<x)\). If a matrix contains truth constants and the prefix binds \(x\), use \(\neg(x<x)\) and \(x<x\) for true and false. A closed quantifier-free constant gives \(A^*\) or \(\varnothing\).

Let \(\mathcal P_i\) be the languages defined by Place’s \(\Sigma_i\) sentences at any finite rank. The two facts needed are

1. \(\mathcal P_i\subseteq\mathcal V_i\).
2. Every language of \(\mathcal V_i\) is a finite union of finite intersections of members of \(\mathcal P_i\), allowing the empty union and intersection.

Here is the justification, extending the [v52 direction](conventions-v52.md). Use [§2](../versions/v60/paper.tex#L598-L612) and [Appendix A.1](../versions/v60/paper.tex#L3213-L3237), with the Perrin–Pin correspondence as stated by [Place and Zeitoun, Theorem 13(2)](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=6), taking \(n=i-1\). The [earlier source check](voice-v49.md#two-conventions-for-first-order-logic) covers [§7.1 and Lemma 71](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=37).

On nonempty words a sentence in Place’s fragment has a prenex form with the stated prefix. Putting its matrix in negation normal form gives the path condition in §2. In the other direction, rename the bound variables of a sentence satisfying that condition apart. Assign each quantifier to the earliest block of its type respecting the order of its ancestors, allowing consecutive quantifiers of the same type in the same block. The path condition gives enough blocks. Pull quantifiers out of independent branches in block order, keeping the order on every branch. The variables being moved are absent from the other branches. These operations preserve truth on nonempty words. The resulting prenex sentences belong to Place’s fragment, with a possible increase in rank.

To obtain agreement on all words, first intersect with \(A^+\), defined by \(\exists x\,\neg(x<x)\) and equal to \(\bigcup_{a\in A} A^*aA^*\). At \(i\ge2\) one can then add \(\{\varepsilon\}\) if needed. It belongs to level one and is defined by \(\forall x\,(x<x)\), a prefix with fewer than \(i\) blocks.

At \(i=1\) the prefix can contain only existential quantifiers. This also holds of the quantifiers before pulling them out of branches in negation normal form, since pulling them out retains their types. Insertion of letters preserves atomic and negated atomic facts on the old positions, hence also conjunctions, disjunctions and existential witnesses. Thus an existential sentence true on \(\varepsilon\) holds everywhere. A marked product over the trivial base containing \(\varepsilon\) has no marks and equals \(A^*\), so the only member of \(\mathcal V_1\) containing \(\varepsilon\) is \(A^*\) as well. These arguments give the two facts using the lattice operations of \(\mathcal V_i\) in the first direction and finite unions and intersections of Place’s languages in the second. No assumption that a single prenex sentence works on the empty domain is needed.

[Place, §III.A, p. 3](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=3) measures rank by nesting depth in the formula. The comparison asks for implication from parent to child on every sentence of the indicated fragment of rank at most \(q\). Only finitely many different languages occur at this bound. Place states the finiteness observation with strict bound, for which one takes \(q+1\). For completeness, with finitely many free variables there are finitely many atoms up to renaming over the fixed finite signature. At rank zero there are finitely many Boolean functions of these atoms. At the next rank, also allow quantification of representatives of the preceding rank with one extra free variable, renaming the newly bound variable as needed. Boolean combinations of this finite family again have only finitely many meanings. Induction gives the claim for sentences. Restricting to a fragment preserves finiteness.

## Equivalence

For the tree and labels of \(\tau\) above,
\[
 \tau\in T_{\mathbf i}[\mu]
 \quad\Longleftrightarrow\quad
 \text{there is a profinite realization with all the prescribed images.}
\]

**From words to a realization.** For \(q=1,2,\ldots\) choose a simultaneous assignment at bound \(q\). Extract one subsequence on which the words at all vertices converge together, as in [Appendix A.3](../versions/v60/paper.tex#L3257-L3291). Their \(\mu\)-images persist. Fix an edge of level \(i\) and \(H\in\mathcal V_i\). By fact 2, the finitely many sentences used for \(H\) have a common rank bound. Constant cases are immediate. Once \(q\) exceeds this bound, membership in \(H\) passes from parent to child because the implication holds for every component and is preserved under finite unions and intersections. Regularity of \(H\) gives eventual agreement with membership in \(\overline H\) at the two limits. This gives the required implication at the limits. The rank bound can depend on \(H\). The subsequence was chosen for the entire tree before fixing \(H\) or the edge.

**From a realization to words.** Fix \(q\ge1\). Take the languages of all of Place’s sentences of rank at most \(q\) for the levels appearing on the edges. There are finitely many distinct languages and, by fact 1, they are regular. Include the finitely many fibers of \(\mu\) on words. At each vertex with profinite word \(u\) choose a single word \(w\) such that \(w\in H\) iff \(u\in\overline H\) for every language on this list. One can match the product of their finite recognizers by the definition of a profinite word, as in [§2](../versions/v60/paper.tex#L747-L785). The fibers give \(\mu(w)=\mu(u)\). Every sentence required on an edge of level \(i\) defines a member of \(\mathcal V_i\). The edge comparison in the realization therefore gives the required implication on the chosen words. They work simultaneously at all vertices, proving \(\tau\in T_{\mathbf i}^q[\mu]\). Since \(q\) was arbitrary, the result follows.

The proof uses no identification of the two syntaxes at the same rank. It does not require one word assignment valid for all ranks. When \(h=0\), both conditions reduce to occurrence of the one label in the image of \(\mu\). For an empty alphabet every vertex must have image \(1_M\), and the assignment of \(\varepsilon\) everywhere suffices.

## Effective consequence and scope

Given the multiplication table, the images of the letters and **one finite tuple of positive levels**, one can compute the entire finite set \(T_{\mathbf i}[\mu]\). Enumerate \(M(h)\) by the recursion above. For each candidate, form the corresponding input tree and retain the candidate iff its tuple of labels belongs to the set returned by Theorem 3.5. If \(\mu\) is not onto, first discard candidates with labels outside the submonoid generated by the letter images and apply the theorem with that submonoid as target. This is valid also for profinite words since every finite image of a profinite word is attained by a word. All comparisons concern the original fixed alphabet and morphism.

The trivial base satisfies the hypotheses uniformly even when \(A\) is supplied. Separation by the base holds iff at least one language is empty, and one can take the trivial morphism in Lemma 4.2. See [Proposition 7.1](../versions/v60/paper.tex#L2792-L2811). The decision uses Theorem 3.5. The equivalence alone gives no rank at which to stop searching, and computing the tree set does not require enumerating sentences or recovering profinite witnesses.

[Place, §III.B, p. 4, Lemma 9](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=4) explains alphabet compatibility. It means that a word’s image determines the set of letters occurring in it. [Sections IV.C and V, p. 7](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=7) and [Proposition 20, p. 8](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=8) use this hypothesis for Place’s algorithm computing \(T_{2,3}[\mu]\). Section IV.B gives the witness definition for a fixed morphism into a finite monoid. The equivalence and the computation above work for arbitrary such morphisms. Theorem 3.5 also permits independently chosen levels on edges at the same depth. Place’s tuple of levels assigns one level per depth.

## Status of this check

The source of v60 has SHA-256 `58d0c3d030b76f2ca1da6be865335291f716eeaa44d9cef476af9068345dfee0`. Its PDF has SHA-256 `b8fbed9b0aa92cea2e90ffdb530f115c5fc64a4882aeac255da5970ed2b2b8ae`. The source comparison and proof above concern the proposed extension. The revised manuscript still needs a check against this argument.

# Scientific recheck of v67

The [source](../versions/v67/paper.tex) and [PDF](../versions/v67/paper.pdf) preserve the mathematics of the [v66 scientific check](algorithms-v66.md). I compared the complete source diff, checked the affected proofs and inspected pp. 1, 3, 5–7, 18–24, 26–30, 32–34 and 37 of the PDF. I found no open proof obligation. One optional clarification of the overview is noted below.

| Frozen file | SHA-256 |
| --- | --- |
| Source | `dbbf90ec6c4fc2f21a8c58de6944737f8f5e5e33c03278c7bc58226953a1e305` |
| PDF | `b4fd79c58ba24ed6f578fbdf38ef528b6216a925c901289386cf1b3925f9e4cd` |

## Transfer and related work

The abstract identifies the hierarchy without imposing a stronger block convention. [Theorem 1.1](../versions/v67/paper.tex#L160-L204) retains both alternatives, fixed alphabet and base, and uniformity in \(j\ge1\). A language distinguishing two factorial membership sets also distinguishes the two idempotent images by its syntactic coordinate. Thus the finite choices described here suffice for [Lemma 5.2 and Corollary 5.3](../versions/v67/paper.tex#L1225-L1281). The emptiness criterion now explicitly concerns separation by the trivial base. Propositions 8.1–8.2 still give the extra inputs for varying bases.

I checked [Related work](../versions/v67/paper.tex#L233-L269) against [Place, §IV before §IV.A and the recursive definition in §IV.A](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=5). Identical labelled subtrees count once at a given parent. Empty child sets allow depth less than \(h\), as in Appendix B. The obstruction to independent pair computations precedes §IV.A. [Figure 6](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6) uses \(v_1\) with \(u,w_1,w_2\). Alphabet compatibility qualifies [Place’s Proposition 20 and its application](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=8). Corollary B.1 handles arbitrary morphisms into finite monoids.

## Recovery and computation

In [§2.2](../versions/v67/paper.tex#L486-L526), eventual periodicity gives \(rv=h,\ hr=r,\ h^2=h\). The exponents \(n!-1\) are eventually positive, so the same idempotent \(p\) occurs at \(r,h\). Lemmas 6.4–6.5 give \(h\le_k q=rzh\). Taking the flanks at \(r,h\) and the proposed middle at \(z\) gives \(emf\) above \(q\). Using it as the actual middle preserves the output because \(e(emf)f=emf\).

The finite tuple of a convergent sequence eventually stabilizes, giving generation by finite products after projection. On p. 6 one may make explicit that each occurrence allows **all** its letter and merge contributions together. A tuple can arise in both ways. The stated union over products with their generator choices has this meaning. [Algorithm 1](../versions/v67/paper.tex#L1794-L1846) and [§6.4](../versions/v67/paper.tex#L2060-L2212) implement it explicitly, including the empty product. Section 6.2 now introduces \(S'\) with the correct edge \((k-1,1)\) before testing \((m,p)\). Both algorithm environments are byte-for-byte unchanged from v66. Algorithm 1 fits on p. 19 and Lemma 6.5 stays together on p. 21. [Algorithm 2](../versions/v67/paper.tex#L2282-L2302) still projects both entries before testing disjointness on p. 24.

## Finite quotients and products

The [overview](../versions/v67/paper.tex#L544-L629) now restricts Lemma 7.4 to fixed \(T,S,k\) and all allowed multiplicities on the new edge. [Simon’s theorem in the form used in Lemma 7.9](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=28) applies to the finite alphabet of labels \((\beta(v),t)\). The height induction includes limits at each height. Lemma 7.6 splits at a binary cut. For more children, their common idempotent label ensures the same \(\beta\)-image for all factors, nonempty products, limits and idempotent powers. The refinement chosen for the idempotents therefore supplies one \(h\) for both inclusions throughout this class. Only its \(\alpha\)-image must agree.

In [Lemmas 7.8–7.9](../versions/v67/paper.tex#L2713-L2865), a separate application of Lemma 7.4 to the possible factors including limits gives the pieces and witnesses \(v\). Each cut exhausts one piece, so a subsequence can fix all block types and take their limits together. Without a split, the height induction supplies a solution in the common \(\alpha\)-class. A split reduces the number of remaining increases, giving a solution at \(v\) itself. The entire enlarged tuple transfers to \(h\) before merging. These finite quotients remain existential and impose no new algorithmic input.

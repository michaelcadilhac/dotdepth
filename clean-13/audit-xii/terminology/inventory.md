# Paperman XII · Terminology and dependencies

This update to the [previous inventory](../projections/inventory.md) follows the [brief](PROJECT-BRIEF.md) and [author’s decisions](../projections/review/author-decisions.md). The [scientific record](science.md) tracks the argument. Lines refer to the [revised TeX](../../paperman-xii.tex), SHA-256
`ea7453e311f7373d81cd2e8c8f9a1e1129090e97f9e994e0e36598a2797c5b09`.
The [baseline](baseline/paperman-xii.tex) has the same line numbers.

| Decision | Lines | Convention and use |
| --- | --- | --- |
| 1 T1, 8 T8, 20 P10 | 163, 74 and 205, 494 | Retain “Projection generation”, “relational morphism” with the unit condition and separate closed-graph assertion, and the scope of the finite search at a level-zero root. |
| 2 T2 | 167, 171, 178, 205–241, 306–337 | Define \(D_S(\uparrow_i u)\) directly by the union over \(u\le_i v\) for positive root level \(i\). No other set argument required \(D_T(X)\). Assembly still chooses representatives explicitly. |
| 3 T3 | 178, 243–251, 320, 330, 361 | “Merge without the condition \(p^2=p\)” retains \(h^2=h\) and generation of the joint premise at \(h\). Primitive merges require both idempotences. Formal merges still require \(p^2=p\) and actual merges also have a witness \(h=h^2\). |
| 4 T4 | 358, 539 | Replace “whole tree” by the zero root level of test trees and ordinary sources, also used for the uniform bound. Detached trees retain their positive root levels. |
| 5 T5, 15 P5 | 437–451 | Affected subtrees are attached at the source root and sent into the merged copy. At each affected \(a\), the subtrees attached by \(j\)-edges go into \(m[b]\), including a first step staying at \(b\). Higher subtrees have their own destination. |
| 6 T6, 7 T7 | 508–539 | “A common replacement” at \(i\ge1\) and “Replacement along a subsequence” at \(i\ge0\) replace “Compression” and “Sequences of higher trees”. The latter uses the former only at higher levels. |
| 9 T9 | 74, 205, 225–241, 251, 318–337 | Drop “powerset morphism”. Product equality holds at a fixed word for singleton root blocks and above a word at every positive root level. The value above \(\varepsilon\) can strictly contain the singleton identity. Failure uses the second equality on entries, including the images of \(\ell,p,z,r\). |
| 10 T10, 11 P1, 12 P2 | 107, 121–126, 273–284, 320–322 | “Factors with a common idempotent limit” replaces “Repeated ends”. Use “factor of” throughout. Equal ends requires an entry \(y_i\in F\) in every nonempty factorization, supplied in §5 by closure of the complement under products. |
| 13 P3 | 363, 395 | Sum unused multiplicities over distinct trees already attached at the root by ordinary edges. Duplication keeps this set and lowers the sum in both the substitution and the induction. |
| 14 P4, 16 P6, 24 P14 | 361, 371–375, 395–401 | Each level-\(j\) vertex of \(S\) gives a comparison independently of maps. For an actual merge, fix its witness \(h\), then choose \(z\) at the vertex in the generation of the middle above \(h\), including a singleton block. The fresh levels and distinct lower restrictions allow attachment by Theorem 4.6. |
| 17 P7, 18 P8 | 526–532, 539 | Choose \(x_n\) at \(a_n\) in the witnesses for generation of \(q_n\) above \(y_n\). The higher restriction is generated at \(x_n\), and so is \(q_n\) for a singleton root block. For the uniform bound choose profinite root words witnessing generation before extracting a subsequence. |
| 19 P9 | 489–494, 520, 528 | Each deleted subtree \(S\) at level \(j\) satisfies \(t_n\vert_S\preceq s_j\). The largest size at its parent drops. For ordinary \(i\)-subtrees at the root block, \(q_n\vert_S\preceq s_n\) by minimality. Both comparisons require the values and cost inequalities of Replacement. |
| 21 P11, 22 P12 | 151, 164, 221, 234–236 | “Multiplicity at most \(C\)” invokes Definition 3.4 even in premises. Splitting allows simultaneous deletion of subtrees attached at the root by ordinary edges as in the proof of Detachment. |
| 23 P13, 25 P15 | 133, 358, 479–484 | Read any \(t\in K_T\) as the tree \(T\) labelled by \(t\) from Definition 3.1. Remove the later convention. Traversals distinguishes the element \(t\) from a tree map \(f\) and uses the projection \(t\circ f\). |
| 26 P16 | 290, 311, 330–337 | Both strict containments name the larger setwise factor explicitly. Growth supplies the extra element for doubling. |
| 27 A1 | 101–103 | Initial cuts and transfers retain at least the prescribed memberships. Maximality excludes a gain on transfer. |
| 28 A2 | 176–179, 208 | Keep the flanks \(e,e'\). The words \(y_1,y_2\) occur at the roots of the two copies in the same premise realization, giving \(h=h^3\le_i y_1zy_2\). |
| 29 A3 | 62, 468–471, 554 | Corollary 7.2 invokes Theorem 1.1’s hypotheses when applying the ordinary decision procedure. |

The follow-up to the first reading shortened the lead-in to the equalities at 241 and made both singleton choices explicit at 397 and 530. The witnesses for \(m[a]\) at \(z\) and \(q_n\) at \(x_n\) may use profinite words.

The eight sections, preamble, illustration and external links are unchanged. All 82 internal references resolve among 50 distinct labels. The input reduction, both oracle alternatives, the two stopping rules and the applications retain their previous scope.

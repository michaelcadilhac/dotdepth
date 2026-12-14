# Joint Blondin–Pérez reading of clean-7 B

**Prefer B to clean-6 H for the stated problem. I retain A for precision, A for mathematical structure and A for economy.** I found no gap in the proofs. The contents now tell a reader where to find the finite algorithm, what its output means and why the greatest set occurs. The two reversals justify the shape of the input before Definition 15 introduces trees. The restriction to trees drops the old evaluation result for arbitrary prescribed rounds, as intended in the brief. I see no basis for a running-time comparison.

I read the complete frozen source in order, checked the bibliography and inspected both renderings, including the three trees and the table. The [B manifest](../records/b.sha256) matches the source and both PDFs. Line numbers below refer to that source. I compared the introduction with the local original article and checked Pin’s Theorem 4.1(3) in the local survey. I did not check external texts. The paper proves the logical correspondence with its own convention on empty words.

## Wording to improve

* **Abstract, lines 90–96.** “Count the distinct products \(FY\) as \(Y\) ranges over the subsets of the monoid. A strict enlargement by insertion decreases this number, and multiplication cannot increase it.” This identifies what varies and supplies the missing implication before deletion.
* **Page 7, lines 444–451.** An upper bound alone could always be \(M\). Keep both parts of (12) in the overview. “On each set of the cover we seek one \(F\) containing \(D(w)\) and belonging to the enlarged family at every word \(w\) in the set. One set contains a subsequence of finite words tending to \(u\), hence \(u\) itself. There the family is unchanged, so \(D(u)\subseteq F\in P(u)\) gives equality by Proposition 10.”
* **Page 13, lines 969 and 1019–1021.** “The old pair becomes \(e^\omega=e\), since \(e\) is the unit.” In general every other coordinate is powered. The three tree shapes and letter values are correct. State which permissions changed. “The level-one edge leads to a copy of the middle tree with insertion from \(\{e\}\) now forbidden on its level-two edge. Both level-three edges retain the restriction on \(\{1\}\).” In both editions the algorithm heading and lead-in sit alone at the foot of p. 13. Keep them with step 1.
* **Lines 1515–1518, 1790–1791 and 2299.** For the cyclic example specify one old level-two edge to a leaf allowing insertion from \(\{1\}\). Omit the empty-list case in the forest since \(D_X(v_e)\) contains \(\hat\beta_X(v_e)\). Cite Lemma 18 when reducing (14) to (9). The two displays use \(P_{X^-}\) and \(P_X\), respectively.

## Checks on the argument

* **Theorems 1, 3 and 5.** The two algorithms take a positive level and, respectively, automata or a finite multiplication table with generating letter images. Theorem 5 holds for any quotienting lattice. Formula (2) fixes a single lower word before choosing an upper witness per image. Examples 2 and 28 correctly keep the two sets at image zero separate. The finite-image query argument after Example 11 uses the same finite answers along the entire run at \(a^\omega\). It rules out uniform evaluation with that access. Sentence enumeration starts only after a positive decision. Proposition 29 retains empty factors until the final prenex conversion.
* **Examples 13–14.** The deepest test gives \((x^3,\{y^3,f\})\) since \(y^4=f\). Thus \(f\) is available above a word carrying \(x^3\). The next product gives \((g,\{x,e\})\), since \(x^4=e\). The profinite calculation uses \(a^4v=w\) and \(w^2=w\) to give \(aw(va^3)w=w\). Both restrictions survive the second reversal.
* **Lemmas 12, 16, 18 and 19.** Deletion preserves the whole tuple at each word, including when another insertion powers the selected coordinate. Compact generators suffice because products lift factor by factor and limits add no finite tuple. The lexicographic argument counts choices at the root only. Safety handles the potentially larger child. Remark 20 gives the simultaneous ordinary round bound independently of termination.
* **Theorem 21.** Exact projection and the greatest set for each old tuple imply both uses in §4. The proof splits at each prescribed cut, applies induction to the deleted tree at \(h\) and \(h^\omega\), then uses absorption to recover \(D_X(h^\omega)\). Lemma 26 reuses deletion on finite images. Passing to a common limit in \(U_m\) and checking all finite joins recovers the premise in the original closed submonoid. The forest requires agreement only at the chosen word. The rightmost disjoint short interval excludes its product from the suffix, giving the stated bound.
* **Theorems 32–34.** Every insertion retains the group condition on the same first word. The comparison reads the two original \(\delta\)-images. A regular language preserves each syntactic group image, which suffices by compact separation. The last step tests unrestricted occurrence and projects before taking subsets. In Example 35 the products give \(011\) and \(000\), confirming the need for the forward comparison.

I reran [the finite checks](../records/check-examples.py) with assertions enabled. They passed, including both cyclic calculations, 941 choices across 14 small tables and the 119 occurrences giving 430 pairs in the factor example.

## Verification of clean-7 E

**Prefer E to B. I retain A for precision, A for mathematical structure and A for economy.** I checked the revisions through C, D and E against the [frozen E files](../records/e.sha256) and inspected the affected pages in both editions. All the concerns above are resolved.

The abstract identifies the products counted in the deletion argument. The overview on p. 7 now explains why the bound belongs to the family at the limit and why the algorithm need never construct the finite morphism. In the two reversals, powering fixes the unit, and the text locates each forbidden choice in the drawing. Both editions keep all three steps of the algorithm together on p. 14.

The two leaf edges in the cyclic example make the loss under powering explicit. The forest argument uses the nonempty set of images above \(v_e\). In the full edition the group comparison keeps the same first word throughout, and Lemma 18 justifies the return to (9). I found no remaining correction.

## Verification of clean-7 G

**Prefer G to E. A for precision, mathematical structure and economy.** I checked the F and G changes in context and in [both editions](../records/g.sha256). The reminders distinguish computing \(\mathcal T\) from evaluating \(D(u)\) and specify which input set is forbidden on which edge. Section 4.4 now connects the test on \(O(Z)\) directly to its proof. In the full edition p. 28 ends with the verification of (14), leaving the automaton and its justification together on p. 29. I found no further correction.

## Verification of clean-7 H and I

**Approve I. A for precision, mathematical structure and economy.** I checked the H and I revisions against the concerns raised on G and inspected the affected passages in [both editions of I](../records/i.sha256).

The extra paragraph on p. 7 earns its space. The common idempotent image lets us use one enlarged family. Insertion takes place at \(h\), where every image in \(D(h)\) has a witness above \(h\) in the underlying lattice. For an intervening word \(y\) of image \(e\), the needed bound follows from \(FD(y)F\subseteq FD(h)F\). This matches the proof on pp. 22–24 without requiring \(h\) itself to have image \(e\).

Revision I corrects H's overly broad wording on covering. The quotienting lattice supplies the finite union for a one-language list and matches the argument after Lemma 7. The reminders distinguish word and tuple families, restore agreement at the chosen limit and specify the restricted families in (14). No mathematical correction remains. As optional polish, name \(\mathcal T\) alongside “common first witness” at the start of the covering paragraph.

## Verification of clean-7 J

**Approve J. A for precision, mathematical structure and economy.** I verified the [J files](../records/j.sha256) and inspected all three changed pages. Both editions now recall what \((s,F)\in\mathcal T\) means on p. 7 before stating that a cover exists exactly when the pair is absent. The shorter edition starts the paragraph on morphisms cleanly on p. 8. No further changes recommended.

## Verification of clean-7 K

**Approve K. A for precision, mathematical structure and economy.** Only p. 1 changed, identically in [both editions](../records/k.sha256). The abstract now asks whether obtaining \(F\) can require insertion from \(F\) before counting right products. This resolves J1. In the student's example the count drops from four to three, so further products cannot recover the original set.

## Verification of clean-7 L

**Approve L. A for precision, mathematical structure and economy.** I checked [both editions](../records/l.sha256). Section 1.3 resolves J2 by specifying what survives the second reversal. In Example 14 the lower word retains \((s',F')=x^3\) while the new set contains \((m',K)=f\). This motivates the tuple construction before the general recursion.

Page 7 resolves J3. Closure under products gives \(F\) at either block, and agreement of the enlarged families gives \(F\) at \(h\). The proof on p. 23 keeps both outer blocks and replaces only the intervening factors. Both editions now start the preliminaries on p. 8. No further correction needed.

## Verification of clean-7 M

**Approve M. A for precision, mathematical structure and economy.** I verified [both editions](../records/m.sha256). Page 21 recalls that the new edge is for \(\mathcal W=\operatorname{Pol}(\mathcal V)\) before \(U_m\) uses the comparison in \(\mathcal V\). On p. 28 of the full edition, (14) now clearly fixes \(t,m\) and asks for witnesses \(h,z\). Both reminders resolve the concerns raised on L without changing the argument.

## Verification of clean-7 N

**Approve N. A for precision, mathematical structure and economy.** I checked all four reminders in the [frozen editions](../records/n.sha256). On pp. 19 and 22 the indices range over the full tuple monoids, including tuples that never occur. The display \(M_Z=M_Y\times 2^{M_X}\) on p. 20 identifies the source of the idempotent sets in Lemma 26 on p. 21. In the full edition Theorem 34 explicitly builds \(M_X\) from \(\theta\). These changes resolve the four concerns raised on M.

## Verification of clean-7 O

**Approve O. A for precision, mathematical structure and economy.** Only p. 19 changed, identically in [both editions](../records/o.sha256). Before (11) the text now identifies \(Y\) as the tree whose root gains the edge to \(X\). This explains the role of \(P_Y(u)\) at its return and matches Theorem 21. No further correction needed.

## Verification of clean-7 P

**Approve P. A for precision, mathematical structure and economy.** I checked pp. 1, 2, 5 and 12 in [both editions](../records/p.sha256). The abstract, contents and §3.1 identify \(F\) as the input set. At (4) the inserted image \(m=\hat\mu(z)\) may lie outside \(F\). This resolves the ambiguity in O. The ban on all insertions with input \(F\) is justified because products and limits already give the result whenever the set stays unchanged.

## Verification of clean-7 Q

**Approve Q. A for precision, mathematical structure and economy.** I checked pp. 12, 16–17 and 20, which render identically in [both editions](../records/q.sha256). Lemma 12 specifies \(m\in H\). Remark 20 reinstates \(\mu\colon A^*\to M\) and counts right products in \(2^M\) before giving the round bound. The cyclic example names \(M\) as the group of order four before using \(D_X(a^\omega)=M\). Both concerns raised on P are resolved.

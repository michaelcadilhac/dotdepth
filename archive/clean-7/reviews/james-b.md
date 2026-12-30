# James review of clean-7 B

**Keep the structure and revise two explanations in the overview.** I grade B **A for structure, A for conceptual economy and A− for exposition**. Against clean-6 H the gain is that the very same deletion explains the finite call, the induction on generators and the finite approximation. The overview loses a link in the argument at limits. I found no reason to change the proof or the scope in the clean-7 brief.

I read the complete [frozen source](../build/b/main.tex) in order, checked the local bibliography and examined both renderings against [the manifest](../records/b.sha256). The source hash starts with 051c280f9cad. I inspected all 30 full pages and the nine short-edition pages with different images. The other 17 are byte-identical. This is a narrative review using local sources.

## Two places to repair

* **Page 1, lines 91–94.** The first “Hence” asks readers to infer that later products cannot undo the decrease. Give the range of the right factor and the missing implication. “Count the distinct products \(FY\) as \(Y\) ranges over subsets of the monoid. Multiplication on either side cannot increase this count, and insertion decreases it whenever the set grows. Thus in looking for \(F\) we may forbid insertion from \(F\).”
* **Page 7, lines 444–452.** “One bound on the images” leaves the reader free to take \(M\) everywhere. The cover matters because its bound must be available. “Fix \(u\). We may enlarge the families away from \(u\), preserving insertion and making them depend on a finite morphism. We cover the finite words by finitely many closed sets. On each we find one \(F\) belonging to the enlarged family at every \(w\) there and containing \(D(w)\). One set contains infinitely many terms of a sequence of finite words tending to \(u\), hence \(u\) itself. There \(F\) belongs to the unchanged family, so \(F=D(u)\) by Proposition 10.” Keep the short account of the last disjoint match. The proof supplies the numerical estimates.

## Reading the proof from the contents

* **Pages 3–11.** The last-letter question earns the gap at lines 122–143. Example 2 splits after the preimages, with the common subwords together on page 5. Definition 4 and Theorem 5 sit together. Example 11 and the finite-query argument explain precisely why the algorithm seeks occurrences anywhere.
* **Pages 12–17.** In Examples 13 and 14, \(x^4=e\) and \(y^4=f\) give the required memberships. The last drawing retains the level-three edge and adds a level-one edge to a copy with levels two and three. It explains the second set before Definition 15. Move the run-in “Algorithm” on page 13 to the list on page 14 if reflow permits. At lines 1138–1141 say “On each edge the inserted values come from its child tree. When that tree has edges of its own, these values are tuples.” Theorem 21 and its two immediate uses make the dependency on §5 explicit.
* **Pages 18–23.** The cyclic calculation motivates the second factor in Lemma 25. Lemma 26 keeps the exact tuples at one word. Equation (12) then carries the bound through a whole product and across the limit. Drop “For an empty list keep \(F\)” at lines 1790–1791. \(D_X(v_e)\) contains \(\hat\beta_X(v_e)\).
* **Pages 23–30.** Example 28 returns to the separate subsets. The nonempty-word step opens page 25 immediately before sentence construction. At line 2166 recall \(U_m\) as “the set of first words permitting insertion of \(m\).” At 2299 refer to the test of §4.4, since (14) uses \(X^-\) and (9) uses \(X\), equivalent by Lemma 18. The table on page 29 gives \(011\) versus \(000\), closing the question about the forward comparison at level two.

## Recheck of revision E

**Accept E. A for structure, A for conceptual economy and A for exposition.** I checked the changes from B through E against the [frozen source](../build/e/main.tex) and inspected the changed pages in both editions listed in the [manifest](../records/e.sha256).

Both gaps in the overview are closed. Page 1 gives the range of \(Y\) and explains why subsequent products cannot undo a strict decrease. Page 7 now says what makes the cover useful. One fixed \(F\) contains \(D(w)\) and belongs to the enlarged family at every \(w\) in the same closed set. A set containing infinitely many approximants contains \(u\), where the family is unchanged. The reader can now reconstruct the use of Proposition 10 and see why the algorithm need never find the auxiliary morphism.

On page 13 of both editions the enlarged drawing makes it easy to follow the two level-three edges and the new restriction at level two in the copy. The algorithm heading, instructions and test (7) stay together on page 14. The explanation of child values now covers tuples directly. The empty-list aside is gone.

In the full edition §7 recalls \(U_m\) when it is needed and invokes Lemma 18 to connect (14) with (9). Example 35 and its table stay together. I have no remaining narrative objections.

## Final check of revision G

**Accept G. A for structure, conceptual economy and exposition.** I checked both patches against E, verified the [manifest](../records/g.sha256) and inspected all changed pages in both editions. The reminders about \(\mathcal T\) connect Example 11 to the output on page 14. Section 4.4 now identifies the forbidden input \(t_e\) and names \(Z\) before using it. The reminders in Lemmas 22 and 25 make the two inductions easier to follow. In the full edition page 28 finishes the tests for (14). Page 29 keeps the automaton construction with its justification and still fits all of Example 35. No further changes recommended.

## Recheck of revision H

**A for structure, conceptual economy and exposition, with one local correction.** I verified the [H manifest](../records/h.sha256) and inspected every changed page in both editions. The extra space on page 7 earns its keep. Readers can see why inserting at one idempotent word \(h\) yields a bound throughout the preimage of \(e\). The argument needs agreement of the enlarged families and \(D(w)\subseteq D(h)\). It makes no assumption that \(h\) itself has image \(e\).

Definition 17 now gives the coordinate change with its premises. The proof of Theorem 21 recalls which old tuple to keep and where \(Q\) agrees with \(P_Z\) when taking limits. Both editions keep the algorithm together on page 14. In the full edition the two tests and the automaton fit on page 29. Example 35 continues on page 30, where the comparison \(011\) versus \(000\) and its consequence remain together.

On page 7, “a given class” in Related work needs the quotienting lattice hypothesis used after Lemma 7. Even the singleton case uses closure under finite unions.

## Verdict on revision I

**Accept I. A for structure, A for conceptual economy and A for exposition.** I verified the [I manifest](../records/i.sha256) and checked page 7 directly in both PDFs. “A quotienting lattice” resolves the covering issue. Only that paragraph reflows. All other page images match H, with 30 pages in the full edition and 26 in the logic edition. No further narrative changes recommended.

## Verdict on revision J

**Accept J. A for structure, conceptual economy and exposition.** I verified the [J manifest](../records/j.sha256) and checked all three changed pages in the PDFs. On page 7 of both editions the reminder that \((s,F)\in\mathcal T\) means a common first witness makes the subsequent criterion for a cover, \((s,F)\notin\mathcal T\), easy to read. In the logic edition the paragraph defining morphisms now starts intact on page 8. No further changes recommended.

## Verdict on revision K

**Accept K. A for structure, conceptual economy and exposition.** The new question gives readers a reason to count right products. They can now see why the count matters before the recursion begins. Once an insertion enlarges \(F\), subsequent products cannot restore the count needed to obtain \(F\). This anticipates §3.1 directly. I verified the [K manifest](../records/k.sha256) and checked page 1 of both PDFs. The extra line fits comfortably. All later page images match J.

## Verdict on revision L

**Accept L. A for structure, conceptual economy and exposition.** In §1.3 the second reversal now shows why the lower word must retain \(F'\) while collecting pairs such as \((m',K)\) above it. The reader sees why several set coordinates are needed before meeting trees. Page 7 names closure under products and then uses it. Multiplying the bounds makes \(F\) available at either block, and agreement of the enlarged families makes it available at \(h\) for insertion.

I verified the [L manifest](../records/l.sha256) and checked both PDFs. The page turn now separates the recursion on page 6 from the argument for the word rules on page 7. Both editions start §2 on page 8 and §5.4 on page 22. The revised contents and the shorter edition’s final page agree with the new pagination. No further changes recommended.

## Verdict on revision M

**Accept M. A for structure, conceptual economy and exposition.** Page 21 recalls \(\mathcal W=\operatorname{Pol}(\mathcal V)\) just before the comparison in \(\mathcal V\) defining \(U_m\). On page 28 of the full edition, readers now know before (14) that the insertion fixes the input tuple \(t\) and middle value \(m\), and that the test seeks the words \(h,z\). I verified the [M manifest](../records/m.sha256) and checked all three changed pages in the PDFs. Pagination is unchanged. No further narrative revisions recommended.

## Verdict on revision N

**Accept N. A for structure, conceptual economy and exposition.** Lemma 23 identifies the possible values of \(m\). The display opening §5.3 shows at a glance which coordinate of \(M_Z\) holds the old tuple and which holds a set. Page 22 recalls \(M_Y\) and \(M_X\) where they index the closed sets in Lemma 27’s application. Theorem 34 makes explicit that \(\theta\) now determines \(M_X\). I verified the [N manifest](../records/n.sha256) and checked the affected pages in both editions. All four reminders fit without moving a page break. No further changes recommended.

## Verdict on revision O

**Accept O. A for structure, conceptual economy and exposition.** Naming the root of \(Y\) before (11) makes it clear why the old tuple belongs to \(P_Y(u)\) and the new set is bounded by \(D_X(u)\). I verified the [O manifest](../records/o.sha256) and inspected page 19 in both PDFs. All other page images match N. No further changes recommended.

## Verdict on revision P

**Accept P. A for structure, conceptual economy and exposition.** The abstract now identifies \(F\) as the input set. The sentence after (4) names both roles, with \(m\) supplied by \(z\) and \(F\) available at \(h\). The heading of §3.1 asks the same question as the abstract, and the proof explains both the unchanged and enlarged cases. I verified the [P manifest](../records/p.sha256) and inspected pages 1, 2, 5 and 12 in both PDFs. The heading fits on one line in the contents and the text. No further changes recommended.

## Verdict on revision Q

**Accept Q. A for structure, conceptual economy and exposition.** Lemma 12 now specifies \(m\in H\). Remark 20 returns explicitly to \(\mu\colon A^*\to M\) and recalls the count of right products before using \(2^{|M|}\). Its conclusion still distinguishes the bound on rounds from the finite computation. Page 20 identifies \(M\) as the cyclic group of order four before using \(D_X(a^\omega)=M\). I verified the [Q manifest](../records/q.sha256) and checked pages 12, 16, 17 and 20. All four render identically in both editions. No further changes recommended.

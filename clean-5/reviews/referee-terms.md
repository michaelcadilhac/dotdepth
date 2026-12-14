# Independent referee report on I

**Approve I.** I read the complete source (SHA-256 prefix 8676a92c) and inspected all 31 pages (PDF 871ab5b0) before comparing with F (276295fa). The three patches G, H and I match the successive source differences exactly. I found no proof gap, loss of scope or material regression. I used local sources and did not independently verify every external citation.

## Grades relative to F

| Change | Grade and reason |
| --- | --- |
| Abstract and overview | Improved. The sequence keeps one set fixed. The idempotent example, the cover by closed sets and the separate adjacent-block case explain how the finite-word argument reaches the prescribed limit. |
| Limits and recognizability | Improved. One finite morphism determines a recognizable relation. The singleton at \(a^\omega\) distinguishes closedness from recognizability. Extracting witnesses proves the projection step without assuming continuity of the truth of an inequality. |
| “Full support”, “carries”, “collects” | Improved. Sections 3 and 5 connect the greatest member in Theorem 5 to Lemma 13. Fixing both \(u\) and \(l\) preserves the common witness. Taking \(J=F\) gives the upper bound and rules out extraneous first coordinates. Taking \(J=D(u)\) forces attainment even when \(D(u)\) is empty. No downward closure is assumed. |
| “Sound” and “strict update” | Improved. Equation (11) is a separate hypothesis for each round. It supplies witnesses at both powers in Lemma 26. An insertion producing a new triple still enlarges its set strictly, so Lemmas 17 and 19 retain their rank argument. |
| Marked cuts and letters | Improved. One subsequence gives both sides of the cut in Lemma 8. Taking the mark \(a\) proves Lemma 22 directly. Insertion at the empty word needs only the inclusion of the underlying lattice. The auxiliary language and the formula for products of sets of words are dispensable. |
| Refinement and forests | Improved. Finiteness in Lemma 18 makes the limit work for every set meeting a sufficiently late preimage. Lemma 19 preserves the family at one prescribed word. Theorem 16 still needs one bound throughout each product of preimages and applies (11) only upon return to the original relation. |
| Factorization property | Improved. The difficult inclusion is explicit. Recognizable products in Lemma 20 permit simultaneous approximation of finitely many prescribed cuts on a common subsequence. The same argument handles the final cut at a limit. |
| Copied rounds, reversal and output | Improved. Proposition 24 checks projection and the new bound separately. Equation (8) applies first to a singleton and finally to any requested subset. The safety induction still allows higher indices in the second argument. |
| Group extension | Improved. The comparison reads \(\delta\) from the values. The regular languages preserve each group image, and compact separation against \(X_r\) gives one witness agreeing with the empty word. Even an unchanged insertion gives an allowed empty transition, since Lemma 26 realizes its value at an idempotent. Projection back to the input morphism preserves the first word. |
| Final wording and typography | Equivalent. The displays, references and page breaks are readable. In §2.2, “factorizations of this length” means factorizations with the same number of factors. Stating the count explicitly would avoid a possible reading as word length. |

I also checked the examples, both directions of the logical correspondence including empty factors, the reduction for a prenex sentence on all words and the effective search for a separator. No correction is required for approval.

## Final comparison of J with I

**Approve J** (source 34fc6a13, full PDF 22b28398, logic-only PDF 928c3e2d). I verified that the J patch exactly reproduces the source difference, checked all changed passages and their dependencies, and inspected the changed pages of both editions. This local recheck follows the full review of I.

| Change | Grade and reason |
| --- | --- |
| §2.2 | Improved. The number of factors is explicit, resolving the wording concern above. Only the idempotent power needs a global definition. |
| Theorem 16, reduction and limit | Improved. The proof fixes \(u,l\), applies (11) to the original \(Q\), and explains how (12) bounds even values appearing only at the limit. |
| Theorem 16, length bound | Improved. The prefix through the first interval costs at most \(rk\) preimages. The second interval costs at most another \(rk\), with at most one for the gap. Each step eliminates its short product from the suffix. At most \(\lvert E\rvert\) steps and fewer than \(r\) final children give \(\lvert E\rvert(2rk+1)+(r-1)k\). |
| Lemma 23 | Improved. It states the fixed first coordinate and greatest second coordinate at each word. The proof distinguishes containment throughout the rounds from attainment. |
| §6 and level one | Equivalent. The union still ranges over profinite words. The logical base permits independent witnesses. The general construction of instructions retains its broader scope. |
| Lemma 26 | Improved. Compactness gives a subsequential limit \(v\) of the positive powers \(h^{n!-1}\) for \(n\ge2\). Continuity gives \(vh=u=h^\omega\), hence \(vhu=u\). Closedness of \(Q\) gives \(t\) at both \(v,u\), so (11) still supplies the two outside witnesses. No uniqueness of \(v\) is needed. |
| Theorem 3 and Example 37 | Improved. Both restate the relevant images at the prescribed word. The final subset test still uses one first witness, and the separator still excludes every word of image \(000\) above \(h\). |
| Spacing and pagination | Equivalent. The contents follow the new page breaks. The new bound and the proof of Lemma 26 are legible in both editions. |

## Page 13 of L

**Approve L** (source b3eb093c). Both reminders preserve the grade and improve readability. K recalls that the image \(s\) and set \(F\) are idempotent in (6), without imposing idempotence on the witness \(h\). L makes the domain of \(u\) in (8) explicit and preserves the pointwise quantifiers. Both patches match the source differences. Page 13 renders identically and clearly in both editions.

## Final comparison of M with L

**Approve M** (source f32b481c, full PDF 91f9652e). The patch matches the source difference. All five changed pages are legible, and pages 14, 18 and 21 render identically in the two editions.

* **Definition 14, improved.** \(B=Q\) expresses stability under insertion alone. The round separately takes the closed submonoid generated by \(B\).
* **Theorem 16, improved.** Lemma 15 permits different middle words at the same \(v_e\). Since \(Q\) is a closed stable submonoid, the simultaneous insertion belongs to \(Q(v_e)\).
* **Lemma 23, improved.** The generators are explicitly the pairs at the letters and the empty word. Products and limits generate the entire graph by §5.1.
* **Theorem 5, improved.** Lemma 23 and (13) already give both containment and attainment for \(P_b(u)\). Stability and minimality transfer the result to \(P=P_b\). The repeated appeal to Proposition 10 was unnecessary.
* **Theorem 36, input, improved.** Every starting morphism must retain \(\delta\) outside the sets, including in second arguments. Proposition 24 preserves this requirement, and the join with \(\delta\) supplies it in Theorems 34–35.
* **Theorem 36, transitions, equivalent.** Each qualifying pair still gives right multiplication by \(t[\{m\}]\) at every state. Lemma 26 justifies the empty label even when the value stays unchanged.

## Introductory outline in N

**Approve N, improved** (source e8a7a3f9, pp. 6–7). The reader now sees why the cover is needed before meeting \(\beta\). Finiteness puts a subsequence in one closed set. Its single bound applies at the limit \(u\), where \(P(u)\) is unchanged, so Proposition 10 gives equality. The patch matches the source change and both pages are legible.

**Approve O, improved** (source 51206424, pp. 28 and 31) because the group and finite comparison hypotheses end with §8 and the open question in §9 explicitly ranges over arbitrary quotienting lattices.

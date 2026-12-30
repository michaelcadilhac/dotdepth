# Joint Blondin–Pérez reading

## Version A

I read the complete frozen source in order, with all 29 pages of the full rendering. The source SHA-256 is e82620cfc8cf3e6e6d1809028c33741cc4d981fae2ab3067bc642cfd3e0466f6 and the PDF SHA-256 is 980cf008bb5ddb15e255e5db7c6a6e243f3ce013200513c17ff8350acc41c029. I used the local article for the authors’ voice. The passage from the last letter of a word to the two-block sentence and then the question for a prescribed number of blocks works well. I found no failure in the main argument under its intended hypotheses. The qualifications below concern A and need checking in the revised text.

### Changes requested

1. **Abstract, lines 53–69, p. 1.** The question is posed on \(A^+\), whereas the first insertion already needs \(\varepsilon\). “Insert a word” leaves the reader to guess what happens to the set at the original word. I would write “We work with the language classes on \(A^*\) whose restrictions to nonempty words give these fragments.” Then “At \(h^2=h\) carrying \(F^2=F\), we may enlarge \(F\) to all products \(f_0\hat\mu(z)f_1\cdots\hat\mu(z)f_k\), \(k\geq0\), with \(f_i\in F\), provided \(h\) lies above \(z\) at the preceding existential level.” Introduce \(\mu\) at the morphism and use “rounds of insertion” for what is bounded. The cyclic example needs arbitrary repetitions within one round.

2. **Lemma 8, lines 636–652, p. 9.** “Let \(\mathcal W=\operatorname{Pol}(\mathcal V)\)” relies on the earlier convention for \(\mathcal V\). State “Let \(\mathcal V\) be a quotienting lattice and \(\mathcal W=\operatorname{Pol}(\mathcal V)\).” The proof uses concatenation in Lemma 6. To test the omission, take the lattice \(\{\varnothing,A^*,\{ab\},\{cd\},\{ab,cd\}\}\) over \(A=\{a,b,c,d\}\). Every accepting marked product for \(abcd\) accepts \(abcbcd\). A restricted factor can force the prefix \(ab\) or the suffix \(cd\), and the two cannot both be forced since no marked position lies between them. I checked all accepting products by enumerating mark positions. Yet the cut \(ab\mid cd\) cannot transfer since the singleton tests force both parts. This example only diagnoses the missing qualifier.

3. **Introduction, lines 152–156, and Proposition 29, lines 1743–1757, pp. 3 and 23.** For a precise locator, Pin’s local survey *The Dot-Depth Hierarchy, 45 Years Later*, Theorem 4.1(3), identifies \(\Sigma_n[<]\) with the Straubing–Thérien half-level \(n-1/2\). The correspondence of polynomial and Boolean presentations is proved on p. 8. Consider adding “For the correspondence with half-levels see Pin, Theorem 4.1(3). We give the proof for our convention concerning the empty word.” Keep the historical credit for the logical correspondence. The next result in that survey, Theorem 4.2, concerns unambiguous products.

4. **Example 35, lines 2160–2167, pp. 27–28.** The first sentence breaks after “from” between the two preimages, leaving most of the example on the next page. If the break persists, keep the subsection heading and the example together.

### What I checked

* In Theorems 1 and 3 the inputs are automata and a positive block count, or a surjective morphism given by its letter images and a multiplication table, together with the level. Equation (2) requires one first word and permits a separate upper word for each requested image. Equation (3) tests singletons in the correct order. The proof of Theorem 1 constructs a sentence by enumeration after a positive decision. Remark 30 handles both placements of the empty word, including \(j=1\). The proof on p. 23 retains a genuine existence test for an empty interval when the bound variable disappears from the local formula.
* Theorem 5 and Proposition 10 give the two separate assertions that \(D(u)\) occurs and that every set obtained at \(u\) lies inside it. There is no downward closure requirement on the intermediate relations. Theorem 16 only needs a containing set before soundness. In Lemma 17 a strict insertion loses at least one right product, and the approximations are nested in the direction required for both multiplication and insertion. The finite forest argument covers limits by finite closed unions and excludes all finitely many candidate supersets simultaneously. The selected \(h\) need only have \(P_e\subseteq U_h\).
* In Lemma 18 absorption allows the intact copy to retain the insertion. In Proposition 22 the old and new coordinates remain distinct even for identical levels and arguments. Theorem 23 takes a finite tree of instructions with a soundness promise. Lemma 24 keeps \(t\) at both outside powers and supplies a middle word for each \(fmg\), without assuming the original \(z\) works at \(h^\omega\). Equation (16) uses both inclusions in (8) at the same \(z\). The lexicographic induction of Lemma 27 bounds only outer indices. Example 26 indeed has \(2r+1\) outer rounds. The paper makes no time bound claim.
* Theorems 32–34 keep the empty-word separation hypothesis and use the finite comparison only on the group class of \(\varepsilon\). The regular language for each value has the required images simultaneously for all syntactic group morphisms. Its words need not carry the value. The reserved \(\delta\)-coordinate belongs to the value, and the projection to the original monoid precedes taking subsets.
* I enumerated the finite examples independently. The only scattered subwords outside the factor monoid’s nonzero words are \(aa,bb\). Their supports are \(\{0,aba\}\) and \(\{0,bab\}\), so their union cannot be emitted as one set. In the cyclic group the first insertion of \(g^2\) gives \(\{1,g^2\}\) and inserting \(g\) gives both odd powers. The six maps in Example 35 in table order are \(012,022,001,011,002,000\), with images \(011,000,000\) for \(h,z,hzh\).
* I compared the closure, cut and insertion attributions against the local formulations in the authors’ sources. Simon supplies finite height and Kufleitner §2 supplies the numerical \(3|T|\) bound. For the two applications take the monoid as alphabet and evaluate its nonempty words. The local record of source checks in the first review of clean-1, item 5 and its forest check, supports the stated scopes of Place and Place–Zeitoun. I consulted local materials only. I did not retrieve outside papers or perform a literature search.

## Version B

I reread the complete frozen source, SHA-256 89159e051a9aba4448d4f771b4874542f18c46544740543c4d43a9806fe77860, and inspected all 29 pages of the full PDF, SHA-256 4b7beb83bedff982836972949075a39bb2b292c76d3f0000357988008f37151a. I then compared the changes in the recorded patch. This is a second reading of the same paper. It covers the full edition.

All four points on A are addressed. The abstract explains why the hierarchy includes the empty word, specifies both idempotence hypotheses, and allows any number of occurrences of the same middle value in one round. The direction at the lower level agrees with the complement calculation in (15)–(16). Lemma 8 now requires a quotienting lattice. Section 7.2 points to Pin, Theorem 4.1(3), and supplies the proof with the stated empty-word convention. Example 35 fits on p. 28.

I checked the positive-power restriction in Lemma 15, the use of containing sets in clopen approximations before returning to \(Q\), and the simultaneous insertions used for intervals of children. These agree with the construction in Sections 5–6. The output example now rules out the pair from Example 2 explicitly. In the group argument the projection to \(\operatorname{im}\delta\) survives every insertion, and the larger monoids may increase the number of rounds while preserving the moves of Lemma 27. I found no missing direction or common witness in these passages.

I have no remaining mathematical objection to B. Two local editing points arose in the new layout and abstract. On p. 1, lines 55–58, \(i\) denotes both the level and the factor index. Write “where \(a_1,\ldots,a_k\) are letters and \(L_0,\ldots,L_k\) are complements of languages at level \(i-1\).” On pp. 22–23, Example 28 now breaks after “we may” in its opening calculation. Keeping this short example together would help if the final layout permits.

## Version D

I read the complete integrated source 26a52dd8696f0ca1318a418cfc0d5758f4cd2fb1ba21f7b7bbeb38abba3b87f0 and inspected all 30 pages of the full rendering 1f905d6d45134734a310d98ccfb558d7cb32274a9180edeff68e583a31b83171. The index collision is gone. Examples 28 and 35 now fit on pp. 23 and 29 respectively. Lemma 8 and Proposition 29 retain the qualifications checked in B.

The overview now explains why the finite approximation may give a superset and how excluding every such set at one word gives a contradiction. The proof of Theorem 16 uses the same word throughout this final exclusion. The new presentation of Lemma 24 identifies the required middle values before choosing their witnesses. Its calculation includes the empty set. Section 8 returns to the two words in (15), distinguishes the extra base comparison from the reversed inequality and justifies why (17) is used only on the class of the empty word. The automaton proof uses the group image of \(h^\omega\), and the projection in the proof of Theorems 32 and 33 preserves the common witness. I found no failure in the proofs.

I requested two qualifications in D. In the abstract, “a given image” should be “a given idempotent image” because powering the witness must preserve its image. In §1.3, p. 6, the overview should include the adjacent case in the bound. With no intervening factors the product bound is \(FF=F\). Use \(F\cup FD(h)F\) to cover both cases, as the proof already does on p. 16.

## Version E, local recheck

I checked the complete changes from D to 6ee0589af35bf730eff1a6bfd2f2ac7e110571db4c66b7a67a43d2013f9a1bc9 and read the revised abstract and §1.3 with pp. 1 and 6–7 of the full PDF 31c744aa47be2042bad7d190ce89ab213371a4b9fcd10124e7d41864a10a5fa0. The working source and PDF matched these frozen copies. Only these passages changed. The abstract now restricts the question to an idempotent image, defines the rounds, and keeps the set at the same upper word. The overview invokes (5) and explicitly includes \(F\) for adjacent blocks. This agrees with both cases of the compact-set construction. Both requests are resolved. I have no outstanding objection under this reading.

## Version F, local recheck

I checked the three edits in the patch against frozen source 7601ad51 and pp. 13, 20 and 28 of PDF 12425752. Definition 14 and Proposition 22 use the same \(B\). The compact set supplied by (10) includes any pairs already in \(Q\), so I would drop “new” before “insertion pairs” on p. 20 to avoid suggesting a set difference. In §8.4 the change to \((m,K)\) preserves both directions of (8) at the same \(z\). No mathematical objection remains.

## Version G, local recheck

The patch, frozen source a750cef1 and pp. 13 and 20 of PDF c14238a6 confirm that Definition 14 and Proposition 22 now include all pairs supplied by insertion, even those already in \(Q\), resolving the ambiguity in the compactness argument.

## Version H, local recheck

I checked both reminders against frozen source c2dab8b1 and pp. 15–17 of PDF 6e813bce and found that the proof of Theorem 16 now clearly distinguishes the original closed stable submonoid \(Q\) from the arbitrary clopen stable submonoid \(R\) containing it, including when the proof returns to \(Q\) with \(u,l\) fixed.

## Version I, local recheck

I verified all three edits in frozen source 9d1205df and on pp. 15, 27 and 28 of PDF 57fc1d6f, where Theorem 16 keeps one bound on the supports of \(S\) throughout each \(K\) and §8.4 correctly distinguishes the base comparison \(h\leq_{\mathcal C}z\) from the reverse comparison \(z\leq_{\mathcal P_{i-1}}h\) at the preceding level for the same witnesses.

## Version J, local recheck

I checked all three edits against frozen source 69ed402a and pp. 7, 22 and 28 of PDF 25cfcf13. The covering criterion retains \((s,F)\notin\mathcal T\). In (16), containment of \(K\) in the full support suffices in one direction, and the full support itself occurs with \(m\) at the same \(z\) in the converse. Theorem 34 adds only rounds of index \(i-1\) with second argument \(Q\), as required by Lemma 27. I have no objection to these edits.

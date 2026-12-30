# Independent referee report on clean-8

**Verdict — approve E in both editions.** The proof establishes a single decision procedure with the number of quantifier blocks as input. It also justifies the search for a separating sentence after a positive decision. The result for group languages in the full edition retains its stated hypotheses. I found one misleading passage about the forest argument in B. The correction in C resolves it, and the subsequent edits in D and E preserve the proof. I have no outstanding objection.

## Scope

I read the entire [B manuscript](../records/b.sha256) before consulting previous reports. I checked the source, both PDFs and their text extractions, all 31 full-edition page images, the five different page images of the 27-page logical edition, and the bibliography. The other 22 shorter-edition pages were byte-identical as rendered. I then compared the argument with clean-7 Q and checked all changes from B through E. I verified the source patches, the four manifests and the correspondence of the PDF text with the archived extractions. I inspected every changed rendering. My verdict concerns these [E files](../records/e.sha256).

| File in build/e | SHA-256 |
| --- | --- |
| main.tex | c759d2d238678deb47b49e50d6abf5c01b2c7ce7f1d0bd26f473afccb399a4ba |
| main.pdf | b397ea5d1a7703f653fe0e4d330a56407a46c4fa2b5d9b04eac5495b1bf297cd |
| logic-only.pdf | 7bbd3df9024c86c1b464a1c93429783d43bbcb70ed8ae09426a4a8c7a550a439 |

I checked the half-level statement in Theorem 4.1(3) of the [local Pin survey](../../../doc/pin-45-years-dotdepth.pdf). The paper gives its own proof for the empty-word convention. I used no web source or author preprint. I checked how the manuscript uses the stated external results, without independently verifying priority or the remaining bibliographic locators. The principal external mathematical input is the factorization forest theorem with the stated height bound. Both applications meet its finite-monoid and nonempty-sequence hypotheses.

## The correction on page 7

In B, lines 486–487, “which we may now replace by a single factor of image \(e\)” could refer to the entire span of two blocks and the factors between them. The proof on pp. 23–24 keeps both endpoint blocks. The estimate \(FD_X(v_e)F\) uses both of their bounds. Availability of a tuple throughout \(K_e\) in the enlargement does not imply that its set bounds the upper values throughout \(K_e\).

Here is a test where the distinction matters. Work at \(\Sigma_1[<]\) with both \(X,Y\) initial. Let \(M=\{1,0\}\) with zero absorbing, and take \(\mu(a)=\mu(c)=0,\ \mu(b)=1\). A word containing \(a\) or \(c\) has \(D_X=\{0\}\), since every word above it must contain the same letter. For \(bb\) and \(b^\omega\) the set is \(M\), since prefixing \(a\) preserves all scattered subwords and changes the image to zero.

For a concrete instance of the proof, take \(d=1\) and the chosen word \(a^{10}c\) of old value \(0\). Let \(\alpha\) record the presence of \(c\). Use the following enlargement for the added coordinate.

* At words containing \(c\), allow only \((0,\{0\})\).
* Elsewhere allow \((0,\{0\}),(1,\{1\}),(1,M)\).

This is a recognizable stable submonoid. The first pair absorbs the other two in products. Insertion keeps \(\{0\}\) fixed and can enlarge \(\{1\}\) only to \(M\). The enlargement contains \(P_Z\) by (11) and the fact that every generated set contains its own word's image, which follows from the rules. It agrees with \(P_Z\) at the chosen word.

Let \(\beta\) refine \(\alpha\) by distinguishing \(\varepsilon\), the three individual letters, and words of length at least two. The latter split according to the presence of \(c\). This is a finite monoid quotient. In Lemma 27 use \(b^\omega\) for the long words without \(c\) and \(c^\omega\) for those with \(c\). Both are idempotent and dominate the required upper sets. No letter or unit generator meets either class. The singleton classes use their own representatives. Write \(e\) for the idempotent image of \(aa\), also the image of \(bb\).

Consider a node with five children \(aa\), followed outside the node by the final letter \(c\). **Each child is a binary product of two letter leaves.** Its retained product of preimages is \(K_{\beta(a)}K_{\beta(a)}=\{aa\}\). Its pair is \((e,0)\) and its bound is \(F=\{0\}\). Take children 1–2 and 4–5 as the two intervals. Even inserting every member of \(D_X(b^\omega)=M\) from \(F\) leaves \(F\) fixed. Replacing the middle child gives \(a^4K_ea^4\), where \(F\) is valid. Replacing the entire span by \(K_e\) admits \(bb\), for which \(1\in D_X(bb)\). The enlargement has no larger bound paired with old value \(0\).

Five children test the local replacement rule. To reach the later loop threshold \(r\), take \(r\) copies of \(aa\), the first and last as singleton intervals, and the chosen word \(a^{2r}c\). The same failure occurs if the endpoints are dropped.

[C](../records/c.patch) explicitly keeps the two blocks and replaces only the nonempty product between them. This also leaves the adjacent case intact, where \(FF=F\). I approve this correction in both editions. I checked the other changes on pp. 1, 14, 19 and 24. [D](../records/d.patch) removed an isolated final word on p. 24. [E](../records/e.patch) explicitly identifies the induction on height after the length estimate and the induction step for \(d\) after agreement at \(u\) and (11). These are the correct scopes. Only p. 24 changed in each of the last two revisions.

## Proof audit

**Witnesses, pp. 3–12.** The two automata give a single recognizing morphism. Intersection over excluded images followed by union over admitted images suffices, including empty index sets. The quotient construction in Lemma 6 handles coincident marks and empty factors. In Lemma 7 countability of regular languages lets the compactness argument for countable recognizable covers apply twice. The subsequent covering argument keeps one common first witness across the whole set of upper images. In Examples 2 and 28 every nonzero image has a singleton preimage. The lower witness of image zero below such a word can only be \(aa\) or \(bb\). This explains both maximal sets and why taking their union would be incorrect.

Lemma 8 works with and without a marked letter. Lemma 9 preserves the precise quotient containing the chosen interior copy, including the empty cut. Proposition 10 handles a possibly nonidempotent \(h\) by taking a limit \(v\) of \(h^{n!-1}\). The second copy of \(F\) in \(FF\{m\}F\) accounts for \(v\). The cyclic example gives a genuine increase at a limit. Finitely many adaptive queries at \(a^\omega\) have the same answers on a sufficiently late finite term. This rules out the specified pointwise algorithm without affecting the finite occurrence problem.

**Recursion, pp. 12–18.** In Lemma 12, equality of the two finite right ideals would make multiplication by \(G\) a permutation of \(FE\). The orbit starting at \(F\) stays above \(G\) after one step, contradicting periodicity. In Lemma 18 the extra tuples of count below \(d\) are available at every word. Products and powers cannot increase that count. Strict insertions excluded by the higher bound drop below \(d\), and unchanged sets give powers already available. Thus even equality with \(d\) preserves the entire input tuple at the required word.

The cyclic calculations give \(x^4=e,\ y^4=f\) and the simultaneous value \((x^3,\{y^3,f\})\). Both copies of \(X^-\) have bound \(16\). The second bound is \(2^{64}\). In Lemma 16 the lexicographic minimum controls just the displayed coordinates. Every permitted lower-level addition to \(X^-\) leaves the strict decrease at level \(i\) intact. Consequently the new level \(i-1\) coordinate is safe, and safety of the original coordinate covers its addition to \(Y\). Induction on the construction of the supplying problem then suffices for arbitrary finite inputs.

Lemma 19 uses the actual families for its generators. Their product closure followed by limits already satisfies each strict insertion because its premises belong to those families. In the algorithm, Lemma 18 licenses the change of bound before the recursive test. Theorem 21 places the new set at the same word as the old tuple, as required in (7). No step relies on treating arbitrary subsets as available premises.

**Greatest sets, pp. 18–24.** I checked the three new arguments with the underlying problems fixed.

1. In Lemma 22 finite approximations can respect two cuts simultaneously because each prescribed product of recognizable preimages is recognizable. The pieces of a split belong to the original families. This permits the intact copy of the inserted tuple in (10). The powered input already splits by products and limits, so the proof by minimality is valid.
2. In Lemma 25 the right-product count in the full direct product multiplies across factors. Both \(t\) and \(t^\omega\) have larger count than the strict insertion output. The induction hypothesis therefore applies at both words. From \(u=h^nv^n\) the idempotent \(D_X(h)^\omega\) fixes \(D_X(u)\) by left multiplication. This restores all missing upper values without changing the old result.
3. In Lemma 26 the maximization concerns only the new set coordinate. A fixed coarse projection detects the missing pair. For every finer approximation, some strict output factor projects outside the coarse submonoid, and its input has strictly larger count than the missing pair. Passing to one subsequence fixes the tuple and middle value. Closedness of \(U_m\) and nesting of the approximations give a limiting premise, which maximality places in the original submonoid. Stability contradicts the fixed coarse exclusion.

Lemma 27 gives a representative with the required coarse image, which suffices for availability in \(Q\). It also preserves the closed generator conditions and upper-set inclusions. For long products each step removes one short idempotent product from consideration in the suffix. At most \(2r\) child products and one extra preimage per step suffice. The resulting finite list of closed products gives (12) at the limit itself. Agreement at the selected word then makes (11) applicable. The auxiliary morphisms need never be computed.

**Logic and group bases, pp. 25–30.** Proposition 29 treats absent local disjuncts and conjuncts with the correct truth constants, so empty factors cause no spurious witnesses. Prenex conversion uses nonemptiness. The sentence enumeration terminates on positive instances, and Remark 30 handles the empty first block and \(j=1\). The shorter edition includes all of these arguments and has no unresolved dependency on the extension.

In the full edition, the first-word restriction permits all new insertions used for completeness, and old insertions recur at their original words. Equation (16) uses compact separation to obtain one common witness from the language intersection tests. Identity-labelled transitions in the automaton preserve every required group image. The final projection correctly tests ordinary nonemptiness. Example 35 gives \(011\) and \(000\) in the indicated order of composition, so reversal without the forward comparison would indeed contradict a base separator.

I also reran the [finite checks](../records/check-examples.py). They passed, including the two-coordinate tests on 1,239 pairs of bounds and the 119 occurrences yielding 430 pairs in the factor monoid. These tests check arithmetic and finite cases. The arguments above establish the relevant quantifiers over words and finite problems.

## Focused recheck of F

**Approve [F](../records/f.sha256) in both editions.** I verified that the [patch](../records/f.patch) covers the entire change from E, checked the hashes and extracted text, and inspected the three changed page renderings. All other page images match E. This recheck covers the two reminders and their immediate dependencies.

On p. 23 in both editions, the opening of the proof of Theorem 21 correctly identifies \(D_X(u)\) as the set of values of \(X\) available above \(u\). Equation (11) supplies containment. The proof must still obtain that entire set with each prescribed tuple in \(P_Y(u)\) at the same word. The new wording preserves both requirements.

On p. 28 of the full edition, \(c(t_k)\) counts the distinct products \(t_kS\) for \(S\subseteq M_Y\). Raising \(b_k\) to that count preserves the premise tuple at equality by Lemma 18 while preventing insertion from its set on the selected coordinate. The preceding sentences specify the joint morphism and agreement with the empty word for every insertion. Equation (14) retains those conditions on both witnesses. The revised pages are legible. I found no new issue.

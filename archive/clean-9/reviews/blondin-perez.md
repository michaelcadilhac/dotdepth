# Joint Blondin–Pérez reading of clean-9

## Revision A

**A− for precision, A for mathematical structure, A− for economy. Revise locally.** The proofs support the stated results. Two sentences about the finite approximations need more precise hypotheses. The first admits a false reading even on the running example.

I read the [A manuscript](../records/a.sha256) in order, from the abstract through the references, including the introduction, all 37 numbered items and the group extension. I checked the 32-page PDF against the layout-preserving extraction and compared the logical edition through Remark 30. The opening follows the progression of [the authors’ draft](../../../src/main-flawed.tex) from a formula on a small alphabet to a question about blocks, then to marked products. Here the pair \(a,ab\) shows at once which way separation fails.

### Focused changes

* **Page 6, lines 407–410, and p. 12, lines 924–933.** Distinguishing \(aa\) from \(bb\) alone need not remove \((0,\{aba,bab\})\) from the upper bound. Join the factor morphism \(\mu\) to the morphism recording the last letter, with \(\varepsilon\) the unit. In this nine-element image, \(\alpha(aa)\ne\alpha(bb)\), yet appending \(b\) gives \(\alpha(aa)\,R_1\,\alpha(aab)=\alpha(bb)\). Thus \(\alpha(aa)\) still lies below both target images. I checked the closure in this monoid. Say “Give \(aa\) and \(bb\) singleton preimages and send every other nonfactor to a new zero.” The proof in Example 12 can use “If \(xwy\) is a scattered subword of either word, so is \(w\).”
* **Page 13, lines 1002–1011, and p. 14, lines 1039–1042.** Comparability alone does not authorize (6). Also, the finite computation stores tuples, while (9) uses the stronger premise \(E\in P(h)\) of Definition 4. Write “In (6) we checked the reversed comparison on finite images at an idempotent. For a lower bound we need the same \(h\) for the input set and the comparison. For instance, to apply Definition 4 with \(h^2=h\) and \(E^2=E\), we seek …” After realization, explain that every projection is realized at the same \(u\), and that at depth one coordinate \((0,j)\) only requires \(t_{0,j}\subseteq D(u)\). Lemma 15 handles a possibly nonidempotent \(h\).
* **Page 18, lines 1427–1430.** Put the universal quantifier first. “For every \(u\), Lemma 21 and Theorem 20 give \(t\in O_1\) with \(\pi_0(t)=\hat\mu(u)\) and \(t_{0,j}=D(u)\).” This avoids suggesting that one tuple works for all \(u\).
* **Pages 6 and 8, lines 390, 406, 418, 428 and 546–553, 570–571.** Suppress the extra periods after the four question headings. The syntactic morphism is named only to recognize a special case of \(q\). Keep the argument for finiteness of the two-sided quotients, which does real work in Lemmas 6, 9 and 13.

### Checks on the argument

* **Theorems 1, 3 and 5.** The inputs are automata on \(A^+\) and \(j>0\), or a multiplication table, generating letter images and \(j\) for the relation. The choice in (2) is one \(u\) for all \(m\in E\), with \(v\) allowed to vary. The greatest member theorem holds for an arbitrary quotienting lattice without an effectiveness assumption. Example 11 rules out computing \(D(u)\) from finitely many coordinate queries. Proposition 29 retains the local constants on empty components until the final prenex conversion. Enumeration of sentences starts only after a positive decision.
* **Lemmas 13 and 15.** Projection preserves the generating pairs. A failure of preservation for a fixed language is witnessed by a generator for one of finitely many quotients. At the end of the argument all upper representatives converge along the same subsequence as the first representative. In Lemma 15, \(vh=h^\omega\) and \(E=EE\) supply the extra factor on the left of the inserted image. In (11) the one \(q\) suffices without a separate derivation of \(t\).
* **Lemmas 17–21 and 25.** The decrease is for right products in the selected power monoid. In the order-four example the counts along \(\{1\},\{1,g\},\{1,g,g^2\},M\) are \(16,10,6,2\). Deleting the input on one coordinate preserves the entire tuple at the same word. In Lemma 21 this permits the comparison with \(P^-\) after adding inputs at level \(i-2\). In Lemma 25 it permits repeating the old insertion at its original idempotent \(h\) with the idempotent new set \(D_S(h)\). The middle graphs stay fixed in both uses.
* **Theorem 20.** The pieces at a prescribed cut need only belong to the original family. The unchanged copy in the split is justified by (13). Lemma 26 preserves the coarser image only. The strict drop in Lemma 27 pays for that loss. In (16) the bound holds on the whole product of preimages, including its limit. At adjacent retained intervals \(EE=E\) handles the missing middle. Choosing the rightmost end of a bounded second interval rules out this product in the suffix.
* **Theorems 32 and 33.** The only oracle asks about separating \(\{\varepsilon\}\) from a regular language. The finite comparison in (18) is used on neutral witnesses. A single successful \(q\) supplies both sides of the reversed comparison. At a fixed depth all necessary strict outputs supply transitions, which yields the entire sequence of path labels in a single regular language. The final output uses reachability without neutrality and projects both components. The six maps confirm that reversing alone can admit \(011\) below \(000\).

### Evidence and scope

I reran the [finite checks](../records/check-examples.py). For the cyclic example both levels yield 64 pairs. In the factor example the 119 computed tuples yield 430 pairs, while the upper bound falls from 440 to 430 under the stated refinement. I also computed the right-product counts and tested the last-letter refinement independently.

I checked the half-level index directly in [Pin, Theorem 4.1(3)](../../../doc/pin-45-years-dotdepth.pdf). The height convention and the fixed-alphabet insertion reference agree with [the local formulation](../../../src/main-fix.tex) at lines 398–409 and 612–621. The scope of the covering results agrees with the [local source checks](../../clean-1/reviews/reviewer-v1.md) at line 19. The cuts citation is limited to the unmarked case, with both cases proved here. I used local sources only. I did not verify every original publication or assess priority.

## Revision C

**A− for precision, A for structure and A for economy. One local repair remains.** I verified the [C manifest](../records/c.sha256), compared the A and C sources, and checked every change in context in the 33-page PDF. The layout-preserving extraction matched the frozen C text.

All A objections are resolved. Pages 6 and 13 give singleton preimages for \(aa,bb\) and justify the product by closure under taking scattered subwords. Pages 14–16 distinguish the idempotents in (9) from the weaker realization used for (11) and Lemma 15. Theorem 3 now chooses \(t\) after \(u\). The unused terminology and extra periods are gone.

**Page 6, lines 399–401.** “These pairs form the monoid \(M\times 2^M\)” immediately follows “the pairs obtainable above a common \(z\).” The latter can be a proper subset. Example 2 excludes \((0,\{aba,bab\})\) even when \(z\) varies. Write “We multiply pairs in \(M\times 2^M\) coordinatewise.” This identifies the ambient monoid without claiming that every element is obtainable.

In the abstract, “we can enlarge \(E\)” would signal that the reversed comparison suffices for soundness. The finite procedure tests (11). On p. 17, “every tuple of \(P\)” would specify the domain before Lemma 19. The group preview runs onto p. 8 by three lines before a forced page break.

I checked that (4) holds without \(E^2=E\), and that the multiplication argument immediately following it uses \(E^2=E\) for all insertions from that same set. Example 28 now computes directly in \(M_1\) and correctly distinguishes the singleton output from the full relation. The updated comparison classes retain one joint \(q\), including the requirement \(q\in Z_{\ell+1}\) when \(z\) is neutral. The group stopping rule uses unrestricted reachability and projects both coordinates.

## Revision D

**Approve D. A for precision, structure and economy.** I verified the [D manifest](../records/d.sha256) and checked the C-to-D changes in the source and rendered text. “Lie in” resolves the ambiguity about \(M\times 2^M\). The abstract gives a sufficient condition for insertion, and the purpose of the generators is scoped to tuples of \(P\). Example 28 now explicitly squares the product, adding \(ba,aba,bab,0\) to obtain \(M\). Page 8 continues directly into the preliminaries. The depth-one set, the two uses of \(D(u)\) and the final projection preserve the required witnesses. No issues remain from this reading.

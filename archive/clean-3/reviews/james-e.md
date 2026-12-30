# James reading of E

I read the complete source (7e71d3cd), the bibliography and all 35 rendered pages. The question is earned at lines 118–131. The witness in \(a\) survives in \(ab\), and one more block expresses the missing test. Example 2 earns the shared first word. I found no gap in the proofs below. The essential repairs concern what the constructions mean.

## Essential

1. **The first detour is on pp. 6–7, lines 441–459.** The calculation with \(J\) interrupts the reversal before the reader knows why a relation is needed. Replace 446–452 with “Since we seek the enlarged set at *some* word of image \(s\), we may drop the requirement \(h^2=h\). Lemma 30 gives the enlargement at the idempotent power of \(h\), even when \(z\) itself cannot be used there.” Go directly to \(z\leq_{\Sigma_{i-1}[<]}h\). Keep the calculation in Lemma 30.

2. **Theorem 24, pp. 19–20, lines 1476–1502.** Put the analogue of Theorem 5 before the numerical bound. “For \(\mathcal W=\mathrm{Pol}(\mathcal V)\), \([B]\uparrow_{\mathcal W}S\) is the least relation containing \(B\uparrow_{\mathcal W}S\) whose graph is a submonoid and which is stable under insertion on the new coordinate.” Definition 19 already includes weakening and limits. Soundness gives stability and every such relation contains each round from the first start. Keep the more general start for the letters.

   Before Proposition 28 (p. 24, lines 1831–39), say why a new block follows *every* copied round. “Collecting commutes with an insertion on the old coordinate. Taking limits can introduce further values above a word, as in Example 18. Theorem 24 supplies these values by insertion on the new coordinate.” The equality for \(C_i\) and the application to \(B=Q\cup C_i(Q,S)\) now answer different questions.

## Optional

* **Theorem 3 and Example 35, lines 325, 2203–14, 2227–38.** “Equivalently, for each \(w\in A^*\), all the images \(m\) for which \(w\notin B_m\) must occur above one profinite word of image \(\mu(w)\). This word need not be \(w\).” Apply (3) to that set, and use weakening and disjointness for the converse. The algorithm gives \(\{m\mid w\notin B_m\}\subseteq\mu(L)\subseteq G\) for the good cover member through \(w\). In the example \(aaa\) misses \(B_{aba}\), but \(aa\) witnesses the joint set \(\{0,aba\}\).
* **Example 32, p. 26, lines 2017–28.** Replace the hypothetical second collection by the obstacle to termination. “Take \(C\) of index three. The call still has a round of index three, and if \(Q\) is given by a morphism alone and \(r>0\), the outer list has grown from one round to \(2r+1\).”
* **Theorem 42, p. 33, lines 2585–91.** After proving that the two sets meet the same group languages, bring out the intrinsic conclusion. “Thus the clopen extension of \(K_r\) and \(X_r\) meet exactly the same \(\equiv_{\mathcal G}\)-classes. Otherwise Lemma 7 would separate a singleton in one set from the other by a language of \(\mathcal G\). Taking the class of \(\varepsilon\) gives (26).”

## Recheck of F (db444386)

No essential issues remain in the revised passages. I checked them in the source and rendered pages. The introduction now reaches reversal directly. Theorem 24 states leastness and proves it from stability and induction, and Proposition 28 explains why limits can require further insertions. Equation (5) works in both directions and connects Algorithm 1 to Example 35, where the word is \(aaa\) and its common first witness is \(aa\). The depth bound, the downset product example, the count in Example 32 and the clopen extension argument for (27) check out. At lines 1337–38, “as subsets of the monoid \(M\)” would make the types of \(F,G\) explicit.

I checked all five edits in G (005a6da0) against the source and rendered pages and confirmed that they preserve the improvements in F while clarifying projection, the two least relations, the types of \(F,G\) and the ordinary case of (21).

## Recheck of H (9e452222)

The source and rendered pages address all four objections. Section 6.4 now identifies the outer rounds of \(R\) and their unchanged second arguments before explaining the extra insertions. If \(R\) has no rounds and \(T\) has one, (19) gives just the initial block of \(b\) outer rounds with \(T\) as second argument. On p. 20, \(J_e=S[U_e]\) precedes simultaneous insertion. Theorem 1 recalls what Algorithm 1 returns, and the closing question specifies one recognizing morphism and the shared witness condition.

All four edits in I (7c2e1430) read well in the source and PDF, especially the brief explanation on p. 7 of how placing \(z\) between two words with images in \(F\) supplies the middle words at the limit while leaving the calculation to Lemma 30.

In J (444a6d9f), the four reminders on pp. 15, 20–21 and 29 make it easy to follow the change from the image of the middle word \(z\) to a value in \(S(z)\), see which pair survives projection, and recall the level of \(B_m\) when checking Algorithm 1.

Both reminders in K (c972afa8) are accurate and concise in the rendered proofs. Page 21 identifies \(L\times\mathcal D(H)\) as the monoid of pairs \((l,F)\) used in projection, and p. 29 recalls \(\mathcal W=\Sigma_j[<]\) before using \(\mathcal W\) again after Example 35.

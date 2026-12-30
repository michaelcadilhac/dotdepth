# Joint Blondin–Pérez reading of E

I read the frozen source (SHA-256 starting 7e71d3cd), all 35 rendered pages and the bibliography. Locations below refer to that source. I found no gap in the main proofs. One qualification should travel with the statement that uses it.

## Essential for the statement

* **1967–1978, Lemma 31.** Begin “For a round \(\Phi_i(Q,S)\) as in Section 6, start with …”. Definition 22 permits more general rounds. Here Lemma 30 uses soundness to realize both outside values above powers of \(h\). Section 7 supplies the hypothesis in context.

  To test the omission, take \(i=3\), one letter, and \(S\) the graph of the morphism recording length capped at two. Let \(Q\) constantly offer all subsets of the singleton containing the identity, with trivial first coordinate. This coordinate of subsets is unsound. With \(h=z=a\), (20) would add the image of \(a\). Yet \(a\leq_{\Sigma_2}h\) forces \(h=a\) by the singleton test, and \(a\) is not idempotent. The other two images cannot multiply to the image of \(a\). No actual insertion supplies it.

## Optional local repairs

* **1008–1014, 1035, pp. 13–14.** The word “edges” stands alone at the top of p. 14. Keep the graph definition with its display. After the strict decrease add “In particular \(b<|E|=2^{|M|}\).” This is the promised uniform bound, since the number of right products is always positive. Keep the finer \(d(F)\) for (10).
* **1263–1273.** “Of these two words, only \(a^\omega\) carries \(F\) after one round.” This example distinguishes the two chosen words. Other words such as \(a^\omega a^4\) also carry \(F\) by multiplication. The example establishes dependence on the chosen word, without claiming a failed existential test.
* **1313–1323.** Give downward closure a concrete job. “In Example 2 take \(F=\{\varepsilon,a\}\), \(G=\{\varepsilon,b\}\). Then \(\{\varepsilon,ab\}\subseteq FG\), but no \(F'\subseteq F,G'\subseteq G\) have \(F'G'=\{\varepsilon,ab\}\). Keeping \(\varepsilon\) and \(ab\) forces both \(a\) and \(b\).” Thus the ordinary product of the principal downsets of \((1,F),(1,G)\) can fail to be a downset.
* **2232–2238, Example 35.** “For instance, \(aaa\) lies outside \(B_{aba}\), though \(aba\) is not above \(aaa\). The witness \(aa\) has the same image as \(aaa\).” This illustrates precisely why (3) quantifies over a preimage.

## Checks

* One \(u\) witnesses all of \(F\) in (2). Lemma 14 supplies one useful cover member per word. Lemma 17 takes finite images before lifting products and only then recovers the fixed word by closedness. The independent evaluation (22) makes (11) an effective stopping test. The same family \(B_m\) serves all \(s,F\). No time bound for producing automata is claimed.
* In Theorem 24 only the collected relation needs (13). The forest uses \(N\times L\) so the entire old value is idempotent. In (19) the new full support is idempotent at the very same \(h\). In (21) the middle value remains at \(z\) while a single \(h\) above it carries the entire old value. The termination argument counts outer rounds and leaves attached lists intact.
* The translation postpones prenex conversion until the domain is nonempty. The guards of Remark 38 handle both choices for \(\varepsilon\). In the extension, (23) is used only on words agreeing with \(\varepsilon\) on the group tests. The two equality coordinates are compared externally. Formula (25) is uniform in the syntactic morphism, and (26) uses the negative separation answer. Remark 36 supplies automata using the computation for **every** input morphism.
* I enumerated the 14 reachable states recording the eight-element image, the unused suffix of each finite target after greedily matching the input as a scattered subword, and both letter counts capped at two. Equation (3) holds on all 2,048 pairs, of which 430 occur. The maximal sets at \(0\) are \(\{0,aba\}\) and \(\{0,bab\}\). The separator is exactly \(X\cup\{aba,bab\}\). The order-four calculation and all six map images also check, with \(h,z,hzh\) mapping to \(011,000,000\).
* The local forest statement at src/main-fix.tex 397–409 matches the required \(3|T|\) height and leaf convention. The local article at src/main.tex 855–865 gives the cited factorization comparison in the variety setting. The fixed-alphabet argument here is direct. I used the local source record for the historical covering claims and did not verify external papers or priority independently.

## Recheck of F

I accept F (source db444386, PDF 0d16ad3d). The recorded patch matches the frozen sources. I checked all changes and the affected passages on pp. 1, 4–7, 14, 17, 19–21, 24–26, 28–29 and 33. Lemma 31 now invokes Section 6, including soundness. The graph, bound and examples resolve the remaining points above. When each \(B_m\in\mathcal W\) misses \(\mu^{-1}(m)\), (5) is equivalent to (3). The construction proves (5) with one suitable covering language per word. Theorem 24 derives leastness by induction from the specified start and keeps the alternative start separate. The new argument for (27) applies compact separation to closed sets and requires only the stated group tests. I found no outstanding issue.

I accept G (source 005a6da0, PDF 23c32d7f) after matching the F-to-G patch and checking pp. 5, 7, 14, 17 and 25–26, where the projection, both least relations, the downset example and the two components of the value at the same witness remain precise, with Lemma 31 still invoking the required soundness.

## Recheck of H

I accept H (source 9e452222, PDF f067286b). The G-to-H patch matches the frozen sources. I checked pp. 7, 19–20, 24–25, 31 and 35 against the four student objections. The finite rule now specifies \(J_e=S[U_e]\) before combining its updates. Section 6.4 copies only the outer rounds of \(R\), keeping each \(S\) intact. With no rounds in \(R\) and one in \(T\), (19) gives just the initial block of \(b\) rounds using \(T\). Each copied round adds one further block by (20). The logical proof restores the roles of \(j,B_m\), and the closing question specifies a single recognizing morphism and the common-witness requirement without reusing ambiguous variables.

I accept I (source 7c2e1430, PDF e89cdda9) after matching the patch and checking pp. 7, 26–28, 31 and 35 for the choice of one middle word per product, the regular constraint on the shared first witness, the role of the block count and the direction of separation between the two preimages in Example 43.

I accept J (source 444a6d9f, PDF fbfd68f4) after matching the patch and checking pp. 15, 20–21 and 29, where the reminders distinguish the image of the middle word from the values of the relation there, preserve the whole pair under projection and identify the class of each \(B_m\) correctly.

I accept K (source c972afa8, PDF 0673be1d). The patch matches the frozen sources, and the rendered reminders correctly place \((l,F)\) in \(L\times\mathcal D(H)\) on p. 21 and each \(B_m\) in \(\mathcal W=\Sigma_j[<]\) on p. 29.

# Joint Blondin–Pérez reading, terminology and precision

## Baseline F

I read all of `build/f/main.tex` (SHA-256 starts `276295fa1aaf`) in order, including the proofs, examples and group extension. I checked the bibliography and rendered pp. 12–14. **Articulation 8.5/10**, taking `src/main.tex` as 10 for articulation alone. The opening question, the two first witnesses of image zero and the return to them at output work well. The principal cost is translating the same goal between the theorem at a word, two inclusions and a greatest member again. I found no counterexample to the stated results.

1. **F 220–230, 606–644, 673–678.** The original at 431–452 motivates convergence by a test in each fixed monoid and immediately uses factorial powers. Keep the tuple representation shared with clean-4 (589–606) and F's sequential argument. Insert “How late we must go can depend on the morphism. For example, the words \(a^{n!}\) are distinct, yet under each fixed morphism their images eventually agree, since powers in a finite monoid are eventually periodic.” This supplies the sequence used at 816. At 640–643 one sentence suffices for the equivalence used repeatedly afterward. “A closed set retains the subsequential limits given by compactness, and in a compact set any converging sequence has a subsequence whose limit belongs to the set.”

2. **F 251, 373–384, 907–978.** Use “the images above \(u\)” and “the values of \(S\) above \(u\)” for \(D\). “Full support” adds little. Tie Definition 13 directly to the theorem at a word. “At every \(u\) the first coordinates in \(C(u)\) are exactly \(R(u)\). For each \(l\in R(u)\), \(D_{\mathcal W}^S(u)\) is the greatest member under inclusion of \(\{F\mid(l,F)\in C(u)\}\).” The first sentence rules out stray old values, even when \(R(u)\) is empty. Use attainment to pass from witnesses to a pair and containment for the converse at 976–978, 1817–1823 and 2330–2335. In 1952–1963 the two incomparable sets at image zero preclude any claim of a greatest member per image.

3. **F 982–985, 1058–1089, 1269–1281, 1755–1783.** Keep a separate name or explicit formula for the bound \(F\subseteq D(u)\) on the coordinate being enlarged. It alone supplies \(x,y\) in the power lemma. At 1061 use “For each \(l\in[B](u)\) we first seek some \((l,G)\in Q(u)\) with \(D(u)\subseteq G\).” Enlarging \(Q\) may introduce extra values. The forest argument requires one bound throughout a product of preimages, with the representative sharing only the coarser image. The round bound alone proves stability. Attainment also uses the generators.

4. **F 1667–1672, 1724–1728, 2271–2276.** Add “Given \(k>0\)” to the construction of instructions. Preserve the distinction between constructing instructions and evaluating them under the bound on each specified coordinate. The extension needs one regular \(K_r\) working for every \(\sigma\). Its words need only reproduce group images. Keep the reserved comparison on the values themselves.

## Revisions G and H

I read the full G source (afe09729) in order and inspected all 31 rendered pages (6ca209fd). I checked that the two patches match the source changes, then checked H (e66ab9e8) in context and its affected pages (55eeddd2). **Articulation scores are 9.2/10 for G and 9.7/10 for H** on the same scale. H gives the reader the uniform bound to seek before introducing the second morphism. The remaining effort is keeping track of which relation supplies the values above a word when the argument is reversed. The substitutions in (8) at both recursive calls make this explicit.

| Change and H lines | G assessment and H decision |
| --- | --- |
| Sequences, closed and recognizable sets, 224–232, 637–702 | G's witness subsequence and closed singleton work. The sentence about extending a restriction was tautological. H proves compactness and closedness equivalent here, states uniqueness by density and lets the point of eventual agreement depend on the morphism. Pass. |
| Marked split, 760–781, 1584–1610 | Pass in both. Countability suffices to list the languages. One subsequence works for both factors. Taking the mark \(a\) gives the letter calculation. The inclusion \(\mathcal V\subseteq\mathcal W\) supplies the needed direction of the comparison at \(\varepsilon\). |
| Greatest member and (8), 963–1010 | G was equivalent but compressed one implication. H proves both directions including absent first coordinates. Test \(J=\emptyset\) for the first projection and \(J=D(u)\) for attainment. Pass. |
| Inclusion (11), 1046–1059, 1104–1125, 1460–1469, 1780–1811 | G kept the bound as a separate input hypothesis. H explicitly limits the generator theorem to \(l\in[B](u)\) and states closedness of \(Q\) at the power lemma. Both powers use (11) without requiring attainment. Pass. |
| Insertion allowing equality, 1028–1083, 1155–1173, 1296–1300, 2373–2378 | Unchanged results are already present. An insertion producing a new triple forces strict growth. In the group automaton G left the idempotence restriction outside the cited display. H repeats it at the transition. Pass. |
| Finite approximation, 414–458, 1202–1249, 1305–1337 | The shorter refinement works because only finitely many closed sets are tested. At one fixed word all missing values can be excluded together. H motivates the uniform bound before the forest argument and explicitly cites Proposition 10 for equality. Pass. |
| Factorizations at a limit, 1513–1524, 1546–1552 | Pass in both. For each precision the finite intersection of recognizable products contains a tail. H states the common subsequence and the respective limits of its factors explicitly. |
| Recursion and output, 1666–1736, 1834–1847, 1946–1987 | G keeps the order of the relations in (8) and uses \(J=\{t\}\) for reversal, \(J=F\) at output. The two witnesses of image zero still give separate families of subsets. H specifies \(k>0\). Pass. |
| Group comparison, 2278–2355, 2398–2417 | Pass in both. The extra coordinate belongs to the first word. A single \(K_r\) works for every syntactic morphism in the statement. Compact separation applied directly to \(X_r\) suffices. |
| Remaining terminology and prose, 409, 1436–1440, 1557–1561 | H resolves G's loose antecedents and distinguishes generators from their words. Using \(D(u)\) and “values above \(u\)” consistently preserves the earlier distinctions. Pass. |

I find no regression in H against F in these groups. One layout detail remains in H. Page 10 opens with the single word “length.” This does not affect the argument.

**Revision I, local check (8676a92c), pages 9–13 (871ab5b0).** Both changes pass because the paragraph now ends on page 9 and the brackets in (8) render and extract correctly with the quantifier scope unchanged.

## Revision J, local check

All changes from I pass in context (34fc6a13) and on PDF pages 9–10, 17–18, 20–23, 25 and 30 (22b28398).

- The finite-word argument fixes the number of factors. In Lemma 26 the local subsequence has positive exponents, \(vh=h^\omega=u\), and \(t\in Q(v)\cap Q(u)\) by closedness. This suffices for both uses of (11).
- Theorem 16 again fixes \(u,l\) before approximation. At most \(|E|\) steps cost at most \(2rk+1\) preimages each, with at most \((r-1)k\) left. The bound holds throughout the product, including at the limit.
- Lemma 23 and the output proof keep the greatest set at each word. The shorter transitions preserve the scope of evaluation and the independence of the level-one witnesses. The final example correctly translates membership in \(D(h)\) back to a word above \(h\). Spacing changes leave the formulas intact.

**K and L, local check on L page 13 (b3eb093c).** Both reminders improve on J without changing the test. K specifies the insertion of \(m\) into \(F=F^2\) at image \(s=s^2\) for \(i>1\), and L makes \(u\in\widehat{A^*}\) explicit in Lemma 13. Both render clearly.

**M, local check (f32b481c).** All six changes maintain or improve the 9.7/10 articulation grade on the rendered pages (91f9652e). Page 14 distinguishes stability \(B=Q\) from forming the closed submonoid \([B]\). Page 18 makes simultaneous insertion at \(v_e\) explicit. Page 21 identifies the generators as pairs and derives the greatest member of \(P_b(u)\) directly from Lemma 23 before proving \(P=P_b\). Page 28 makes the \(\delta\) coordinate an explicit hypothesis on every starting morphism. Page 29 spells out right multiplication by \(t[\{m\}]\) on the \(\varepsilon\)-transition, with idempotence required of \(t\).

**N, local check (e8a7a3f9), pages 6–7 (324e325f).** N improves the motivation and retains 9.7/10. Before introducing \(\beta\), page 6 explains why one closed set captures a subsequence and its limit \(u\), where \(P(u)\) is unchanged and Proposition 10 gives \(F=D(u)\). The shorter forest argument keeps the common idempotent image and the bound on the number of preimages explicit.

**O, local check (51206424), pages 28 and 31 (446bfdf8).** O retains 9.7/10 and clarifies scope by limiting Theorem 35’s standing hypotheses to the rest of Section 8 and asking the separation question in Section 9 for an arbitrary quotienting lattice.

# Preservation review of the structured note, version 1

I compared all of [Paperman V](../science/paperman-v-eeb8153.md) at commit eeb8153 with the complete revised source and the reading order of all ten PDF pages. The copy in the build directory matched these SHA-256 hashes at review time. All revised line and page numbers below refer to these bytes.

| File | SHA-256 |
| --- | --- |
| structured.tex | 374c65be40013d3838d41f5e2d27e6cef3503a98f37b521050e7f6c26056a8f8 |
| structured.pdf | e47231f8879672f3b5c1bc1cdb1adbd3e024f26ac0aa0aff2313749046a91e07 |

**Finding.** The revised note retains the transfer theorem, the algorithm, the argument for attainment, uniformity and all applications. I found no lost case, new mathematical mechanism or change to the main hypotheses. One local dependency should be stated explicitly where the computation is now a separate proposition. Three further wording questions raised through the coordinator are recorded below. This review concerns structural preservation. It gives no verdict on proof validity or external results.

## Open clarifications

**C1. Availability of the separation procedure, pp. 5–6, lines 527–542 and 576–587.** The standing assumption at lines 182–184 fixes finite idempotent index and $\delta$. Lemma 3.9 gives an equivalence with two alternative nonseparation tests. To read Proposition 3.11 as a computation, the reader must also have a decision procedure for one of those tests. Theorems 1.1 and 1.4 and Proposition 5.1 retain this hypothesis. At the start of §3.2 or in Proposition 3.11, say that the procedure uses a decision procedure for $\mathcal V$-separation or for $\mathcal W_1$-separation. This would clarify an existing dependency without altering the recursion or imposing a separation hypothesis on the attainment argument. Status open in v1.

**C2. Scope of $R(u)$, p. 6, lines 603–609.** The formula is the union defined at lines 216–219. The phrase “possible readings on this edge” could also be read as the projection of $D_n(u)$ onto a position for any multiplicity. Lemma 2.2 gives only inclusion in this direction for general bounded trees. Example 3.5 illustrates the distinction, and the equality in Theorem 3.2 concerns a new edge with one position. Simply recalling $R(u)=\bigcup_{u\le_k v}D_S(v)$ from §2 preserves the intended meaning and the use of individual solvability in Proposition 4.4. Status open in v1.

**C3. The two leaves, p. 4, lines 362–366.** The fifth-rule observation in the baseline takes $T$ and $S$ each to consist of one vertex. Saying this explicitly recovers the original example and avoids a reading with two children of one parent. Status open in v1.

**C4. Blocks, p. 8, lines 836–844.** Parenthesizing the products in $U\cup (UU)\cup (UCU)$ leaves the three block types unchanged. Both ends of the last type still belong to the same piece $U$. This is a readability change. Status open in v1.

## Correspondence with the baseline

The identifiers at left refer to the [scientific record](../science/paperman-v-eeb8153.md), which gives the original source locations.

| Record | Revised text | Preserved content and changes |
| --- | --- | --- |
| 1a–1c | pp. 1–2, lines 39–138 | Theorem 1.1 fixes $A,\mathcal V$ and takes $j\ge1$ and two regular languages. Both separation alternatives remain. Lemma 1.2 retains the direction of the pair and sketches the two compactness steps. Definition 1.3 retains the diagram, independent subtree copies and common parent word. Theorem 1.4 computes the union over roots for input trees. The single-edge reduction now follows it immediately. |
| 1d–1e | pp. 1–2, lines 140–184 | Definition 1.5 retains ordered adjacent flanks and a separately supplied middle. Remark 1.6 keeps the diagonal obstruction and trivial-base example. Lemma 1.7 gives the finite morphism's implication for idempotent profinite words. Its effective choice is reserved for §5. |
| 2a–2c | pp. 2–3, lines 186–298 | Adjoining $\delta$ precedes the bound on every edge. Definition 2.1 retains the least family and the four rules, including the idempotent pair and fixed root. Lemma 2.2 treats all projections, both choices of retained flank, both cuts in $hh$, approximation with the two controls, and soundness on all bounded trees. Corollary 2.3 now states both directions of generation of $U(T)$ after forgetting the root. |
| 3a–3c | pp. 3–4, lines 300–421 | Lemma 3.1 keeps $edf=d$ separate from (2), recovers the output entry as a middle and handles both base agreement of powers and $z\le_{k-1}v$. Theorem 3.2 applies to a fresh multiplicity-one edge on bounded trees. The proposed fifth rule is now described in prose and recovered by the reverse inclusion. Corollary 3.3 retains $(d,p)\in U(S')$ and inherited multiplicities. Corollary 3.4 restricts realization completeness to input trees. Example 3.5 retains the one-edge and two-edge cases. |
| 3d–3e | pp. 4–5, lines 423–525 | Definition 3.6 tests the finite root entry at each insertion. Lemma 3.7 retains the inclusion at each root and equality of sets of powers for a fixed tuple, including both rotations in $P$ and the limit argument. Example 3.8 retains strict inclusion for the finite/cofinite base. Lemma 3.9 uses the actual merge to recover $h\le_1 z$ and applies the powers result separately to the two tuples in the converse. |
| 3e–3f | pp. 5–6, lines 527–594 | Both calls at level one and the single higher-level call remain. Lemma 3.10 retains arbitrary counts, minimality, the run without descents, level erasure including the level-two case, and finite branching. Proposition 3.11 follows termination. See C1. The proof of Theorem 1.4 projects away $\delta$ on input trees. |
| 4a–4d | pp. 6–7, lines 596–712 | Remark 4.1 retains arbitrary quotienting lattices at individual levels. Lemma 4.2 removes the tuple idempotence requirement at an idempotent root by the same factorization and deletions. Lemma 4.3 preserves both shortcut exclusions and the bound on expanded length. Proposition 4.4 requires one joint tuple retaining $t$. The induction includes all old root edges and the new edge, with exact conclusions for smaller sums at every root. |
| 4e–4f | pp. 7–8, lines 714–798 | Equation (3) covers every admissible $r$. Definition 4.5 distinguishes individual solvability at $v$, exclusion throughout the class and one joint solution at one root in the class. Lemma 4.6 covers marked and unmarked products and both extensions of a shortcut. Lemma 4.7 keeps the unit, letters and old-edge merge and explains why Lemma 4.2 applies to the joint premise. |
| 4g–4h | pp. 8–9, lines 800–879 | Lemma 4.8 retains the compact set, common idempotent tuple, neighborhood, both expansion cases and the bounded decomposition into blocks. Lemma 4.9 retains the forest induction, including binary and higher arities. The text now explicitly returns via Lemma 2.2(2) and (3) to the prescribed root, then applies the single equation to finish Theorem 3.2. |
| 5a–5e | pp. 9–10, lines 881–1002 | Proposition 5.1 specifies either effective separation procedure together with $\delta$ and distinguishes the proof quotients $\alpha,\beta$. Proposition 5.2 uses the exact count and specifically $\mathcal V$-separation. Corollaries 5.3–5.5 retain the eight named bases, the empty-word test, the effective finite base, the join conditional on group-base separation, and both set-of-letters applications with the original citations. |

## Sketches, outstanding checks and size

Six arguments are labelled as sketches. Lemmas 1.2 and 1.7 concern compactness and the profinite quotient. Lemmas 2.2 and 3.1 leave the product and limit closure checks and the unmarked-copy argument compressed. Lemmas 4.6 and 4.9 sketch the simultaneous factorization of the two flanks and the passage through bounded forest height. The final links to Proposition 4.4 and Theorem 3.2 are explicit. I found no additional missing dependency beyond C1 in the comparison. The [complete-proof checks](../science/paperman-v-eeb8153.md#deferred-justifications-and-checks) remain open, including the examples and all imported results.

The five sections remain in order. Numbered statements, cross-references, six labelled sketches and the separated conclusions account for much of the expansion. The article retains 11-point A4 with 20 mm margins and removes the forced page breaks. Length changes from eight to ten pages and from 34,234 to 45,061 source bytes.

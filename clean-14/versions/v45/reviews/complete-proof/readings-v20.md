# Complete-proof readings of v20

[Frozen source](../../versions/v20/complete.tex) · [PDF](../../versions/v20/complete.pdf) · [Plan](plan-v19.md) · [Build and comparison](build-v20.md) · [Stage record](README.md)

The audience is an algebraic language theorist familiar with the usual background and new to this argument. The mathematical change in §3.4 called for a fresh complete reading. The earlier [v17 assessments](readings-v17.md) and [v18 recheck](recheck-v18.md) remain evidence for the clarification of the separate issues raised there. Publication checks are recorded [separately](sources-v17.md).

## Scientist and independent auditor

**Scientist.** The [implementation check](../../science/complete-v20.md) compared the entire change with v18, its [derivation](../../science/product-v19.md), the rendered pages and downstream uses. It confirms that restriction and deletion give matching finite images without assuming the image of the entire product is idempotent. Recording handles the whole product and one shift at each merge. The variable \(u\) in the limit paragraph is bound anew. The [argument](../../versions/v20/complete.tex#L810-L875) works with independent recursive answers, empty cases and the possibility of changing the middle.

**Auditor.** After the [independent proof attempt](before-v19.md) and challenge to the author's argument, the auditor checked the implementation with the actual manuscript. Definition 1.5 preserves the root coordinate, Lemma 2.3 identifies it at each recovered root, and Lemma 2.5 applies using the very same premise as in Lemma 3.7. At level one both options permit recovery with equal powers, and the higher test uses the reversed pair and the separate proof of attainment. The auditor verified the inputs to Lemma 1.7, right absorption in \(P\), the two suffixes, all empty cases, closure and projection to the original morphism. The example and the calculations on pp. 6–9 were consistent. No unsupported inference was identified in this scope.

## Developmental comparison

**Adopt v20.** The returning reader compared the complete manuscript and all 15 rendered pages to v18, particularly pp. 8–9, taking into account the [earlier comparison with v16](readings-v17.md#developmental-comparison-with-v16). They found the new proof more natural. It keeps the exact guarantee needed by the level-one test, starts from the actual products \(v,w\) and states what remains to be proved before the shift.

The restriction gives the common finite images, idempotence of \(p_0\) explains \(\mu(af)=\mu(a)\), and \(f^2=f\) explains absorption. Managing the two suffixes takes a little extra care. With three factors at \(j=2\), the shift uses \(y=w_3\) and the prefix equality is multiplied by \(\pi(v_3)\) on the right. The reader found the distinction explicit, the calculation well placed between reconstruction and closure, the page turn harmless and Example 3.8 intact.

## Architect and simplifier

The architect checked the implemented [§3.4](../../versions/v20/complete.tex#L761-L911) against the [independent reconstruction](before-v19.md). The shared images are available before the fixed idempotent power is used. Both suffixes are explicit, compactness closes the induction and the next example uses the restriction correctly. The inline placement passes.

The simplifier compared v18 and v20. The extra eight source lines account for the two suffixes and the order of replacement. All local notation is bound, and the general contextual requirement is absent. The reader suggested optionally anticipating that the required idempotent image is the particular root entry of the premise. The construction specifies that entry on the same page and the product calculation shows both roles of the restriction. The language editor identified a separate ambiguity in that sentence, so the revision can specify the root entry at the same time.

## Independent student

**Acceptable at the complete-proof stage.** The isolated student read all 1,542 lines and all 15 single-column pages in order, with only the manuscript, student brief, general writing requirements, stage and audience. At the initial file handover this reader had opened only the first rendered page of v19. That page and the first page of v20 are pixel-identical. The reader started v20 from the beginning, without seeing the v19 source, any proof changes, other reports or explanations. The verdict covers the complete v20 text. The reader checked returning symbols including \(\pi,\delta,\mu,R_\rho,T^+,\alpha,\beta\) and the local uses of \(B\) and \(k\). No unresolved transition, first use or page break was identified.

| Pages | Examples and transitions checked in order |
| --- | --- |
| 1–3 | For the trivial base \(\varepsilon\le_1 a\) but not conversely. Two subtrees can share the root \(\varepsilon\). The single edge gives the directed separation test. With content tests, a trivial recognizer would collapse \(\varepsilon\) and \(a^\omega\), motivating the augmentation of \(\mu\). The two decreases governing the definition are explicit. |
| 4–5 | Omitting a merged entry drops both flanks. Retaining it first keeps both. The equations \(Lg=g=gR\) allow the split across \(hh\). Appending gives the output at \(vh\). The nonemptiness example shows why a doubled edge differs from two single edges, whose tuples multiply to \((0,1,1)\). |
| 6–8 | The reader checked the higher comparison in the order \((m,p)\), the effect of level erasure on a level-two attachment and the impossibility of an infinite tail of invisible decrements. One mark among four copies leaves a whole interior copy. The actual middle \(emf\) preserves the output without a requirement that \(m\) itself work at the same root. |
| 8–9 | A merge may contribute the empty word at a nonunit symbol. The intersection gives the required idempotent image. For \(w=ab\), a shift at the first factor uses \(ba\), while the suffix multiplied back is the still unreplaced \(v_2\). The reader distinguished membership of \(a\) in the neighborhood from the genuine root \(ah\) in Example 3.8. |
| 9–11 | The factorization \(LiV\) permits the merge at the idempotent \(i\). In the additive group of order three with \(F=\{0\}\), the equation \(0+p=1\) splits into two identity steps around \(1\). Distinct targets yield the bound. The limit \(a^{j!}\to a^\omega\) illustrates the need to allow new entries at a limit. |
| 11–13 | The old-edge and new-edge decreases and the two scopes of the exclusions are distinct. Assignments \(U,W,U,Z,W\) give blocks \(UWU,Z,W\). Compact bounded products cover the limits. The reader checked the idempotent label, the zero-sum case and the final specialization to \(n=1,x_1=1\). |
| 13–15 | The reader checked the exact idempotent count by lifting, the complement test and the role of \(\{\varepsilon\}\) in the group extensions. Restriction to atoms gives the join test. Left quotient of the scattered pattern \(aba\) by \(abb\) leaves \(a\). The commutative test cannot separate \(ab\) and \(ba\). For star with base \((1,0)\) and period \((0,2)\), the result is zero or \((m,2n)\) with \(m\ge1\). |

## Adversarial reading

**Pass.** The reviewer read the entire fixed TeX and all 15 pages in isolation. The common root survives both projections and splitting. Termination includes the substitution requests. The change of middle preserves the output at the fixed premise. The reviewer confirmed the hypotheses of the local calculation. In §4 both decreases in the induction sum are valid. When \(r>n\) the expanded list needs exclusions at \(v\) alone, whereas \(r=n\) retains the exclusions throughout the class. The bounded block decomposition and finite alphabet of labels justify the passage to limits without any closedness assumption on goodness. The reader checked both examples, the exact-count search and every application against the stated inputs.

The reviewer suggested as an option choosing \(\mu(a)\ne1\) in [Remark 1.6](../../versions/v20/complete.tex#L209-L216). This would force the displayed pair to be nondiagonal and ensure that two positions are available under the later multiplicity bound. The remark illustrates the unrestricted operation of Definition 1.5 and the comparison \(\varepsilon\le_1 a\), both valid as stated. It does not assert nondiagonality for every morphism. The bound on generation is imposed in §2. I kept the existing example within the authorized scope.

## Independent narrative readings

**Argument.** After reconstructing the order of statements the reader followed the source and all 15 pages, including diagrams, examples and applications. No unsupported transition was identified. The passage after Lemma 1.2 motivates a common witness. The separate middle and extra positions, the distinction between the semantic graphs and their computable images and the possible change of middle in Lemma 3.7 each have a visible purpose. The reader would keep both examples. The simultaneous equations lead to the multiplicity bound, the need for a nearby root precedes the limit argument, and §5 gives the necessary varying data.

**Precision.** This reader worked independently through the entire source and all 15 pages. The fixed premise, position and output and the freedom to change the middle are explicit, as is the dependence on the chosen contribution at each occurrence. The reader would retain the distinction between suffixes. The exclusions used in the two cases of Lemma 4.8, preservation of entire tuples, the distinction between occurrences with equal labels, the two examples and the separation of algorithm inputs from proof-only quotients all pass.

The precision reader noted that the second embedding argument in [Proposition 5.2](../../versions/v20/complete.tex#L1367-L1373) could be replaced by a finite list of separating contexts for each syntactic fiber. The existing compactness proof also gives the clopen pullback property and is correct. Replacing that argument falls outside the requested change.

## Language

The editor independently read all 15 pages and the complete source after the scientific and narrative readings. The language verdict was positive, with two local clarifications.

1. In [§3.4](../../versions/v20/complete.tex#L763-L772) the product just introduced is in \(K_T\). The image in \(P\) concerns the word \(w\) obtained by the substitution. Name that word in the motivation for the restriction. The scientist confirmed that the idempotent root entry works for every contribution, including an empty word. All premises contributing to the same \(g_j\) have the same root entry.
2. In [Corollary 5.3](../../versions/v20/complete.tex#L1414-L1421) the only additional information needed about an idempotent is whether it is \(\varepsilon\). The phrase about membership in \(\{\varepsilon\}\) may suggest uniqueness of the distinguishing language, though its complement also distinguishes. State directly that the remaining idempotents agree on \(\mathcal G^+\).

The editor also noted a possible repetition of “profinite words outside \(A^*\)” in place of “these nonwords” in Example 3.8. The antecedent is in the previous sentence and the meaning is fixed. I retained the existing example. The two questions in §4.2 continue to motivate different steps. No recurring terminology issue was identified.

The [focused checks of v21](recheck-v21.md) report the disposition of the two local ambiguities and the simplifier's suggestion.

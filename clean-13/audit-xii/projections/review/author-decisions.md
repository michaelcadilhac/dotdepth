# Paperman XII · Author’s decisions on terminology

[Manuscript reviewed](../../terminology/baseline/paperman-xii.tex) · [Full proposals and locations](proposals.md) · [Independent votes and reasons](verdicts.md) · [Terminology review](../../terminology-review.md)

These decisions apply to TeX `df08f3d0` and PDF `b582417e`. The [implementation record](../../terminology/README.md) and [diff](../../terminology/paperman-xii.diff) document their application to this baseline. The author approved 26 changes and retained the present wording on three. The author approved items 12, 15, 17, 18, 24, 25, 26 and 27 together because both readers endorsed them as written. All 29 decisions are recorded.

## How to read the decisions

The numbers follow the original ordering. The IDs match the detailed review. “Approve” supports the proposed change, “Amend” supports a modified version and “Keep” favors the current text. A star marks an item the reader considered important even in the expert note. The final column alone records the author’s decisions. R1–R3 were checks on existing wording and are outside the 29 proposals.

| No. | ID | Proposal | Student | Referee | Author |
|---|---|---|---|---|---|
| 1 | T1 | Replace “Projection generation” by “Block assembly and merge” | Approve | Approve | Keep “Projection generation” |
| 2 | T2 | Define \(D_S(\uparrow_i u)\) directly | Approve | Approve | Approve, condition met |
| 3 | T3 | Replace “Merge at an idempotent” by “Merge with an arbitrary premise” | Amend | Amend | Approve amended title |
| 4 | T4 | Replace “whole tree” by the level-zero root condition | Approve | Approve | Approve |
| 5 | T5 | Replace “\(j\)-continuations” by subtrees attached at \(a\) by \(j\)-edges | Approve ★ | Approve | Approve |
| 6 | T6 | Replace “Sequences of higher trees” by “Replacement along a subsequence” | Approve | Approve | Approve |
| 7 | T7 | Replace “Compression” by “A common replacement” | Approve | Approve | Approve |
| 8 | T8 | Drop “relational morphism” | Keep | Approve | Keep the term |
| 9 | T9 | Drop “powerset morphism” | Approve | Approve | Approve removal |
| 10 | T10 | Replace “Repeated ends” by “Factors with a common idempotent limit” | Approve | Approve | Approve |
| 11 | P1 | Specify the entries in Equal ends | Amend | Amend ★ | Approve amended wording |
| 12 | P2 | Use “factor of” for divisibility in §5 | Approve | Approve | Approve |
| 13 | P3 | Sum over the distinct trees already attached at the root by ordinary edges | Approve ★ | Approve ★ | Approve |
| 14 | P4 | Form a comparison for each level-\(j\) vertex of \(S\) | Approve ★ | Approve ★ | Approve |
| 15 | P5 | Identify “affected” at first use | Approve | Approve | Approve |
| 16 | P6 | Tie \(h\) and \(z\) to the same merge witness | Approve | Amend ★ | Approve amended wording |
| 17 | P7 | Choose \(x_n\) from witnesses of generation of \(q_n\) above \(y_n\) | Approve | Approve ★ | Approve |
| 18 | P8 | Extract root words witnessing generation | Approve | Approve | Approve |
| 19 | P9 | Use \(\preceq\) for the two restrictions requiring equal values and cost inequalities | Approve ★ | Approve ★ | Approve |
| 20 | P10 | Restate the scope of the finite search | Keep | Amend | Keep current wording |
| 21 | P11 | Say “multiplicity at most \(C\)” | Approve ★ | Approve ★ | Approve |
| 22 | P12 | Specify simultaneous deletion of subtrees attached at the root by ordinary edges | Approve ★ | Amend ★ | Approve clarification |
| 23 | P13 | “Each \(t\in K_T\) comes with its tree \(T\)” | Approve | Amend | Adopt the author’s convention in Definition 3.1 |
| 24 | P14 | Refer to the attachment bound of Theorem 4.6 | Approve | Approve | Approve |
| 25 | P15 | Distinguish an element \(t\in K_T\) from a tree map \(f\) | Approve | Approve | Approve |
| 26 | P16 | Repeat “a setwise factor of” in Growth under insertion and Failure of attachment | Approve | Approve | Approve |
| 27 | A1 | “Retaining at least the memberships” in Cut lifting | Approve | Approve ★ | Approve |
| 28 | A2 | Distinguish the roots of the copies from the flanks | Amend ★ | Amend | Approve combined wording |
| 29 | A3 | “Under the hypotheses of Theorem 1.1” in Corollary 7.2 | Approve ★ | Approve ★ | Approve |

## Details of the approved revision

- **1.** Keep “Projection generation”. At this point the reader has yet to encounter block assembly, and “merge” alone is too generic.
- **2.** The author made approval conditional on there being no other use of \(D_T(X)\). The condition holds in this manuscript. Beyond the definition at line 167, the only set arguments are principal upper sets. Define \(D_S(\uparrow_i u)=\bigcup_{u\le_i v}D_S(v)\) directly. Keep the notation \([u]_i\) for equivalence classes. The [earlier block formula](../../attachment/science.md#L22) used \(D_{T_b}([v]_i)\). The [present rule](../../terminology/baseline/paperman-xii.tex#L171) instead chooses each \(w_b\equiv_i w_r\) explicitly and uses \(D_{T_b}(w_b)\).
- **3.** Read the approval of items 3–7 as accepting the two readers’ agreed amendment for 3, “Merge without the condition \(p^2=p\)”. The premise still belongs to \(D_{T+2S}(h)\) with \(h^2=h\).
- **8–9.** Retain “relational morphism” and remove the name “powerset morphism”. Preserve the separate closed-graph property, the equality obtained by splitting under its two root-block hypotheses, and the caveat that the value at the identity can strictly contain the singleton identity.
- **11.** In Equal ends use “If in every factorization \(y=y_1\cdots y_n\) in \(H\), \(n\ge1\), some \(y_i\) belongs to \(F\), then …”.
- **13, 14, 19, 21, 22 and 29.** These are the six approved precision clarifications. For 22, the referee’s more precise reference is to the **proof** of Lemma 4.3, which treats simultaneous deletions. The displayed rule concerns one detachment. The approval concerns the mathematical clarification.
- **16.** In the proof of Actual merges use “Fix \(h\) witnessing the merge. Detach successively down to the block of \(a\). In its assembly take the representative \(z\) at \(a\), or its generating word for a singleton block. Thus \(z\ge_j h\), \(\tau_a\) is generated at \(z\) and \(m[a]\) above \(z\).”
- **20.** Keep the final sentences of Replacement. “At a level-zero root” already scopes the finite search in the following sentence.
- **23.** Immediately after introducing \(K_T=M^{V(T)}\) in Definition 3.1, allow a valuation to be read as a labelled tree. Suggested wording is “When convenient, we view \(t\in K_T\) as the tree \(T\) labelled by \(t\).” Omit the later convention in §6. This applies to every \(t\in K_T\), whether or not it is a projected realization.
- **28.** In the proof of Lemma 4.2 use “Multiply the restrictions of the first realization to the two copies of \(S\) around the realization at \(z\). For the profinite words \(y_1,y_2\) at the roots of these copies we have \(h\le_i y_1,z,y_2\).” Keep \(e,e'\) as the flanks in the rule and retain the inference \(h=h^3\le_i y_1zy_2\) in the proof.

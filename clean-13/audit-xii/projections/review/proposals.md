# Paperman XII · Questions for the two readers

Use the [fixed TeX](../../terminology/baseline/paperman-xii.tex) at `df08f3d0` and its [PDF](../../terminology/baseline/paperman-xii.pdf). Locations are TeX lines. Judge each item separately for this expert note. For T8 and T9 approval means **dropping** the name, while retaining the mathematical distinctions.

## Terms and headings

| ID | Lines | Change for consideration |
|---|---|---|
| T1 | 163 | Replace “Projection generation” by “Block assembly and merge” as the heading of §4.1. |
| T2 | 167 | Replace the general convention for \(D_T(X)\) by the direct definition \(D_S(\uparrow_i u)=\bigcup_{u\le_i v}D_S(v)\). |
| T3 | 243–247 | Rename “Merge at an idempotent” to “Merge with an arbitrary premise”. The premise must still be generated at \(h=h^2\). |
| T4 | 358, 539 | Drop “whole tree”. Specify level-zero roots for the trees under test and their ordinary sources, and for the finite-family argument. Keep the positive-level subtrees used in replacements. |
| T5 | 443 | Replace “\(j\)-continuations” by “subtrees attached at \(a\) by \(j\)-edges”. |
| T6 | 516 | Replace “Sequences of higher trees” by “Replacement along a subsequence”. |
| T7 | 508 | Replace “Compression” by “A common replacement”. |
| T8 | 74, 205 | Drop the name “relational morphism”. Keep nonempty values, product inclusion, the unit condition and the separate closed-graph assertion. |
| T9 | 74, 241, 330 | Drop the name “powerset morphism”. Keep product equality, the scope of splitting and the distinction between the unit condition and sending the identity to the singleton identity. |
| T10 | 273 | Rename “Repeated ends” to “Factors with a common idempotent limit”. |

## Local precision

| ID | Lines | Change for consideration |
|---|---|---|
| P1 | 107, 121, 126, 282 | In Equal ends say “If in every factorization \(y=y_1\cdots y_n\), \(n\ge1\), some \(y_i\) belongs to \(F\)”. Keep the same interpretation in the application. |
| P2 | 274, 282, 320, 322 | Use “factor of” consistently for the divisibility relation in place of “dividing”. |
| P3 | 363, 395 | Specify that the sum of unused multiplicities is over the distinct trees already attached by ordinary edges at the root. Refer back to this sum in the induction. |
| P4 | 371–375 | Begin the construction with “For each level-\(j\) vertex \(a\) of \(S\)” independently of any tree map. |
| P5 | 437–441 | At first use identify affected subtrees as the subtrees attached at the source root that map into the merged copy. |
| P6 | 375, 397 | Bind \(h\) as witnessing the actual merge and \(z\) as chosen in a witness to generation of the middle above \(h\). |
| P7 | 526, 530–532 | “Choose the representatives witnessing generation of \(q_n\) above \(y_n\), and let \(x_n\) be the one at \(a_n\).” Then pass to the convergent subsequence. Cover singleton blocks too. |
| P8 | 539 | Replace “extract convergent root representatives” by “choose \(x_n\) at which \(q_n\) is generated and take a convergent subsequence”. |
| P9 | 520, 528 | Use \(\preceq\) on each corresponding restriction in place of “map to” and “maps into” where the step requires the value and cost conditions. Keep the reason for the cost drop at 520. |
| P10 | 494 | Consider whether to state the level-zero restriction of the finite replacement search more explicitly. |
| P11 | 164 | Say “multiplicity at most \(C\)” in place of “up to \(C\) copies” to invoke Definition 3.4. |
| P12 | 234 | Replace “all root deletions” by “all deletions as in Lemma 4.3” or an equivalent reference to ordinary subtrees attached at the root. |
| P13 | 358 | Replace “We understand \(T\) to be given with \(t\in K_T\)” by “Each \(t\in K_T\) comes with its tree \(T\)”. |
| P14 | 399 | Replace the generic \(S\) in the last sentence by a reference to the attachment bound in Theorem 4.6. |
| P15 | 479 | Distinguish “an element \(t\in K_T\)” from “every tree map \(f\colon U\to T\)” in Traversals. |
| P16 | 290, 311 | In Growth under insertion and Failure of attachment replace “properly contained in one of …” by “properly contained in a setwise factor of …”. |

## Three additional readings

| ID | Lines | Change for consideration |
|---|---|---|
| A1 | 101 | Make the one-way condition of Cut lifting explicit, e.g. “retaining at least the memberships of \(x,y\) respectively”. |
| A2 | 176, 208 | Keep \(e,e'\) as the two flanks in the rule. In the proof write “the words \(y_1,y_2\) at the roots of the two copies” in place of “the roots \(y_1,y_2\) of the flanks”. |
| A3 | 468 | Add “Under the hypotheses of Theorem 1.1” to Corollary 7.2. |

## Checks on existing wording

| ID | Lines | Is the existing treatment sufficient? |
|---|---|---|
| R1 | 221, 236 | “Restrict the premise” distinguishes deletion from projecting a realization. |
| R2 | 482 | Sending each occurrence to its vertex describes the map in Traversals. |
| R3 | 449–451 | The witness on each affected source subtree has the specified values \(m(f(c))\), with independent choices even when two images coincide. |

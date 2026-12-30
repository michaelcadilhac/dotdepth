# Paperman XII · Independent decisions on terminology

[Revised manuscript](../../terminology/baseline/paperman-xii.tex) · [PDF](../../terminology/baseline/paperman-xii.pdf) · [Exact proposals and line numbers](proposals.md) · [Updated review by section](../../terminology-review.md)

The student and referee approved **21 of the 29 proposed changes as written**. Both wanted a refinement on three further items. Their votes differed on five. They found all three passages already changed under V1 sufficient. This review predates the [author’s decisions](author-decisions.md) and their [implementation](../../terminology/README.md).

Both readers considered the following six points important enough to resolve even in the expert note.

- **P3, P11 and P12.** Count ordinary attachments, sum unused multiplicities over the distinct trees already present, and say exactly which subtrees can be deleted simultaneously. P12 needs a reference to the proof of Detachment according to the referee.
- **P4 and P9.** Build comparisons for every level-\(j\) vertex before considering an individual tree map. In §8 use \(\preceq\) when the argument needs values and costs as well as a map.
- **A3.** Give Corollary 7.2 the hypotheses of Theorem 1.1 explicitly so it can stand alone.

## How to read the votes

A fresh `tcs_student` and `tcs_reviewer` read all eleven pages and the TeX in separate contexts. Each reported the initial reading before either received the same questionnaire. Neither saw the other's assessments. T1–T10 and P1–P16 exhaust the updated terminology proposals, including T10 and P16 from the longer earlier inventory. A1–A3 arose during these first readings. R1–R3 check existing text.

**Approve** favors the proposal as given. **Amend** favors the alternative described in the last column. **Keep** favors the current text. A star marks the individual reader's judgment that the point warrants action even at expert-note length. Votes concern wording and precision. Neither reader found a need for new mathematics.

## Terms and headings

| ID | Proposal | Student | Referee | Reason or amendment |
|---|---|---|---|---|
| T1 | §4.1 “Block assembly and merge” | Approve | Approve | Names the two operations and distinguishes the subsection from §4. |
| T2 | Define \(D_S(\uparrow_i u)\) directly | Approve | Approve | All later set arguments are upper sets. The union shows which witness is needed. |
| T3 | “Merge with an arbitrary premise” | Amend | Amend | Both prefer **“Merge without the condition \(p^2=p\)”** or equivalent. The premise must still be generated at \(h=h^2\). |
| T4 | Replace “whole tree” by the level-zero root condition | Approve | Approve | State the condition for tests, their ordinary sources and the finite-family argument. Keep the positive roots in Lemmas 8.4–8.5. |
| T5 | Replace “\(j\)-continuations” by subtrees attached at \(a\) by \(j\)-edges | Approve ★ | Approve | Their first edges determine the destination. Higher descendants belong to these same subtrees. |
| T6 | “Replacement along a subsequence” | Approve | Approve | The same replacement works on the selected subsequence. |
| T7 | “A common replacement” | Approve | Approve | One \(s\) serves all indicated \(q\). There is no assertion of a size decrease for every \(q\). |
| T8 | Drop “relational morphism” | Keep | Approve | The student values the standard term and the contrast with the possibly empty maps of Corollary 5.1. The referee would state the properties in Lemma 4.2 and dispense with the name. |
| T9 | Drop “powerset morphism” | Approve | Approve | The student would use “semigroup morphism into the powerset”. The referee would give equality with both scopes after Splitting and cite it in Failure of attachment. Both retain the unit caveat. |
| T10 | “Factors with a common idempotent limit” | Approve | Approve | Distinguishes the convergence of \(p_j,z_j\) in Corollary 5.1 from Equal ends. |

## Precision in the arguments

| ID | Proposal | Student | Referee | Reason or amendment |
|---|---|---|---|---|
| P1 | Specify the entries in Equal ends | Amend | Amend ★ | Both want the ambient monoid retained. “If in every factorization \(y=y_1\cdots y_n\) in \(H\), \(n\ge1\), some \(y_i\) belongs to \(F\)”. The factorization may use arbitrary elements of \(H\). |
| P2 | Use “factor of” for divisibility in §5 | Approve | Approve | Refers to the definition in §2, including when applied in the graph monoid. |
| P3 | State which unused multiplicities are summed | Approve ★ | Approve ★ | Sum over distinct trees already attached at the root by ordinary edges. Duplication preserves that finite set. |
| P4 | Form a comparison for each level-\(j\) vertex of \(S\) | Approve ★ | Approve ★ | The finite tests are independent of the particular map in soundness. |
| P5 | Identify “affected” at first use | Approve | Approve | Determines the index set for recursive calls before \(r(f)\) is defined. |
| P6 | Tie \(h\) and \(z\) to the same merge witness | Approve | Amend ★ | The referee distinguishes the root of the middle from a deeper \(a\). Fix \(h\), detach down to the block of \(a\), then take \(z\) there in the assembly. For a singleton use the generating word. |
| P7 | Choose \(x_n\) from witnesses of generation of \(q_n\) above \(y_n\) | Approve | Approve ★ | The representatives must witness generation together. This ensures generation of \(\tau_{a_n}\) at \(x_n\), also for singleton blocks. |
| P8 | Extract root words witnessing generation | Approve | Approve | Supplies the hypothesis of Lemma 8.5 at level zero. |
| P9 | Use \(\preceq\) on the restrictions at lines 520 and 528 | Approve ★ | Approve ★ | A tree map alone omits equality of values and the cost inequalities. Still give the reason for the strict drop at the parent. |
| P10 | Restate the scope of the finite search | Keep | Amend | The student finds “At a level-zero root” sufficient. The referee prefers “For \(Q\) rooted at level zero, the multiplicity bounds therefore give a finite search for \(s,\varphi\).” Same-level paths can be arbitrarily long at a positive root. |
| P11 | Say “multiplicity at most \(C\)” | Approve ★ | Approve ★ | Definition 3.4 counts ordinary attachments only. |
| P12 | Specify the deletions of Lemma 4.3 | Approve ★ | Amend ★ | The referee would say **“all simultaneous deletions as in the proof of Lemma 4.3”**. Its statement displays a single detachment. Both readers insist the root stays. |
| P13 | “Each \(t\in K_T\) comes with its tree \(T\)” | Approve | Amend | Both want to justify speaking of the root and size of \(t\). The referee suggests “We also view \(t\in K_T\) as the tree \(T\) labelled by \(t\).” This wording would bring back a form of the vocabulary retired by V1. |
| P14 | Refer to the attachment bound of Theorem 4.6 | Approve | Approve | Avoids the generic \(S\) where \(S\) already denotes the merged subtree. |
| P15 | Distinguish an element \(t\in K_T\) from a tree map \(f\) | Approve | Approve | The two functions in Traversals have different types. Only \(f\) obeys Definition 6.2. |
| P16 | Repeat “a setwise factor of” in the two conclusions | Approve | Approve | The larger set is a factor of the product. No inclusion in the product itself is asserted. |

## Additional points from the first readings

| ID | Proposal | Student | Referee | Reason or amendment |
|---|---|---|---|---|
| A1 | “Retaining at least the memberships” in Cut lifting | Approve | Approve ★ | Initial cuts may gain memberships. The maximization depends on that possibility. |
| A2 | Distinguish the roots of the copies from the flanks | Amend ★ | Amend | The student would also write “the restrictions of the first realization to the two copies of \(S\)”. The referee would specify “the profinite words \(y_1,y_2\) at the roots of the two copies”. The suggestions are compatible. |
| A3 | “Under the hypotheses of Theorem 1.1” in Corollary 7.2 | Approve ★ | Approve ★ | Preserves the base assumption and choice of procedure if the corollary is quoted independently. |

## Checks on wording already in place

| ID | Passage | Student | Referee | Reason |
|---|---|---|---|---|
| R1 | Restriction of the premise | Sufficient | Sufficient | The operation retains coordinates. P12 concerns which subtrees can be deleted. |
| R2 | Occurrence map in Traversals | Sufficient | Sufficient | Each occurrence has a vertex and mutual reachability supplies the paths. |
| R3 | One witness per affected source subtree | Sufficient | Sufficient | Line 449 fixes every projected value. Line 451 makes the choices separately even when images agree. |

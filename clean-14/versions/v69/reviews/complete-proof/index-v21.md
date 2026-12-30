# Complete proof v21 · powers of base images

[Manuscript](../../versions/v21/complete.pdf) · [LaTeX](../../versions/v21/complete.tex) · [Scientific record](../../versions/v21/science/README.md) · [Project brief](../../versions/v21/PROJECT-BRIEF.md) · [Review history](../../versions/v21/reviews/README.md)

**17 December 2026. Ready for the author’s assessment.** This authorial revision continues the complete proof from [v16](../../versions/v16/complete.pdf). The earlier [source](../../versions/v16/complete.tex), [review index](index-v16.md) and [archive](../../versions/v16/) are preserved, as are the [accepted v13 note](../../versions/v13/structured.pdf) and its [independent audit](../audit-v13/README.md). The target reader is an algebraic language theorist familiar with the usual background and new to this proof.

## What changes in this revision

The transfer theorem, uniformity hypotheses and applications remain unchanged. The algorithm still computes \(\operatorname{Im}D_T\). Two local statements and their proofs have changed since v16.

1. For a fixed actual merge at \(h\), the same idempotent premise at \(v\) gives the output at \(vh\), with \(\pi(vh)=\pi(v)^{\omega+1}\). The proof uses the left projection and recording at \(v^\omega,h\).
2. For a tuple \(t\) the algorithm returns a recognizable superset of its entire preimage. The sets of \((\omega+1)\)-powers of the base images on the two sets coincide. The first requirement lets an actual merge witness inseparability. The second lets either level-one procedure recover roots with equal powers. This needs no choice of a witness that works in all contexts.

Compared with v16 the single additional computational step is an intersection of recognizable sets, implemented by a finite product of recognizers. Apply it to a successful premise before using the regular trace in substitution, at any level. It keeps all genuine roots and gives each contributed factor the idempotent finite root image. It adds no tree call, oracle query or input parameter. A product recognizer can be larger. No complexity improvement is claimed.

For a merge factor \(w_j\), the reconstructed root \(v_j\) has image \(\pi(w_j)^{\omega+1}\). A diagonal letter stays unchanged. For every factor, the [proof in §3.4](../../versions/v21/complete.tex#L810-L875) now uses the common finite image \(\mu(v_j)=\mu(w_j)\). By recording, \(\pi(v^\omega)=\pi(w^\omega)\). With \(w^\omega\) fixed on the left, replace \(v_j\) by \(w_j\) from left to right. The shift uses the original suffix of \(w\). At each step multiply the resulting equality on the right by the image of the remaining suffix of \(v\). This removes the general product assertion and its two-rotation proof. The last step uses the compact image of the closed preimage. The [matrix-unit example](../../science/powers-v17.md#omitting-the-intersection) explains why independent choices satisfying the two promises alone do not justify skipping the restriction. It does not prove a minimality claim for all algorithms.

In the substitution proof \(U\) denotes a neighborhood for one premise, \(p_0\) denotes its root entry and \(f=a^\omega\) is local to the product calculation. There is no need to name the rotated power. Equation (2) retains its number, with the label `eq:powers` replacing `eq:contexts`. No additional relation, quotient or family of neighborhoods is defined. The original two-sided word contexts in the syntactic congruence arguments remain.

## What belongs to the preceding expansion

The [five sketches](audit-map-v14.md) had already been expanded before this revision. The proofs of Lemmas 1.2, 1.7, 4.6 and 4.9 remain. Lemma 3.7 uses equality of power sets directly in the level-one witness step, with the complete marked-product argument intact. The bounded-lattice convention, the distinction between generating a tuple and realizing it, termination of all calls, the induction and compactness arguments in attainment and the effective data for the applications are preserved.

The [publication checks](sources-v17.md) verify the assumptions of the polynomial closure and factorization forest results and the input representations for the imported decision procedures. The scientific reports check the reductions against those statements. The source proofs were not audited anew. The precise historical unit convention in Tilson's chapter has not been verified. The manuscript specifies its own monoid convention.

## Records by revision

| Revision | Changes and evidence |
| --- | --- |
| [v13](../../versions/v13/structured.tex) | Accepted structured note. [Independent audit](../audit-v13/README.md) and [scientific addendum](../../science/audit-v13.md). |
| [v14–16](index-v16.md) | Complete-proof expansion, publication checks and independent readings. [v16 manuscript](../../versions/v16/complete.pdf). |
| [v17](../../versions/v17/complete.pdf) | [Plan](plan-v17.md), [claims](claims-v17.md) and [proposed proof](proposal-v17.md). [Independent reconstruction and audit](before-v17.md), [scientific justification](../../science/powers-v17.md), [full verification](../../science/complete-v17.md), [student and editorial readings](readings-v17.md), [comparison](build-v17.md). |
| [v18](../../versions/v18/complete.pdf) | Seven local clarifications. [Scientific recheck](../../science/complete-v18.md) and [student verdict](recheck-v18.md). |
| [v19 working snapshot](../../versions/v19/complete.pdf) | [Product revision plan](plan-v19.md), [architect and auditor](before-v19.md) and [mathematical derivation](../../science/product-v19.md). The writer finished the wording in v20. |
| [v20](../../versions/v20/complete.pdf) | [Source](../../versions/v20/complete.tex), [scientific verification](../../science/complete-v20.md), [independent readings](readings-v20.md) and [build and length](build-v20.md). |
| [v21](../../versions/v21/complete.pdf) | [Source](../../versions/v21/complete.tex), [scientific recheck](../../science/complete-v21.md), [final focused readings](recheck-v21.md) and [build comparison](build-v21.md). |

## Comparison

The [section counts](build-v21.md) separate the five-proof expansion from the two authorial revisions. The accepted structured note has 11 pages. Versions 16, 18, 20 and 21 have 15 pages each in identical formatting. Version 21 adds 46 whitespace-delimited LaTeX tokens to v18 and 368 to v16. The product revision changes the proof alone.

## Assessment and stopping point

The scientist and independent proof auditor verified the implemented implications. The developmental reader preferred the direct calculation. The fresh student, adversarial reviewer and both independent narrative readers accepted the complete proof. The language editor identified two local ambiguities. The writer clarified the substituted word and its required finite root entry, and specified which idempotents agree on the extension of a group base. The [focused checks](recheck-v21.md) cover those sentences and the affected uses. No proof obligation remains identified. The external checks have the limits stated above.

The [architect’s answer on section structure](architect-sections-v21.md) distinguishes the case for a separate attainment section from the cost of leaving several results pending at the opening of §3. The architect recommends presenting the two inductive tasks together and giving the short deduction of Theorem 1.4 last. The section order is unchanged pending the author's assessment. The work stops at the complete-proof stage.

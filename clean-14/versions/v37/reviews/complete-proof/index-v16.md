# Complete proof of separation over bases of finite idempotent index

[PDF](../../versions/v16/complete.pdf) · [LaTeX](../../versions/v16/complete.tex) · [Scientific record](../../science/README.md) · [Project brief](../../versions/v16/PROJECT-BRIEF.md) · [Earlier reviews](../README.md)

**17 December 2026.** The author accepted [structured note v13](../../versions/v13/structured.pdf) and its [independent audit](../audit-v13/README.md). The delivered version is **v16**. The complete proof is for a researcher in algebraic language theory new to this argument. The [v13 archive](../../versions/v13/) retains the previous source, PDF, brief, scientific record and reviews.

## Mathematics

The transfer theorem, common-witness theorem, attainment theorem, algorithms, hypotheses and applications are unchanged. All five sketches now have proofs. The [audit map](audit-map-v14.md) pairs each sketch with its expansion and gives the other deductions supporting it. The [publication checks](sources-v14.md) distinguish external inputs from arguments supplied here.

- The lattice convention includes both endpoints. The text cites polynomial closure for quotienting lattices at the first use. This justifies the identification of the levels and the two product operations used to lift a cut.
- [Lemmas 1.2](../../versions/v16/complete.tex#L114-L131) and [1.7](../../versions/v16/complete.tex#L236-L275) supply the compactness and finite quotient arguments behind separation and recording idempotent powers.
- [Lemma 3.7](../../versions/v16/complete.tex#L665-L753) carries out both comparisons. An unmarked interior copy gives the polynomial preorder. The same premise can yield the proposed output with a different middle. The witness for a neighborhood member is chosen before either context.
- [Lemmas 4.6](../../versions/v16/complete.tex#L1033-L1084) and [4.9](../../versions/v16/complete.tex#L1184-L1252) supply a simultaneous factorization and the finite-label forest argument. The induction distinguishes the class-wide hypothesis for an unchanged list from the exact smaller-sum assertion for an expanded list. The proof covers zero remaining increases.
- [Section 5](../../versions/v16/complete.tex#L1254-L1482) spells out the data needed when the base varies, termination of the exact-count search, and the representations passed to the separation procedures. The algorithm and its oracle requirements are unchanged. No complexity bound is claimed.

## Exposition

The statement order, section and subsection titles, examples, diagrams and numbering are preserved. The additional notation is local, for example \(P_s\) for the products admitting a tree of height at most \(s\) and \(\Psi\) for the Parikh map. The only statement whose wording changes is [Lemma 4.8](../../versions/v16/complete.tex#L1125-L1132). It separates containment in an \(\alpha\)-class from condition (3) throughout \(V\). The latter is the assumption required by the proof and supplied by Lemma 4.9. There is no new central object or additional hypothesis.

The new [preview on p. 2](../../versions/v16/complete.tex#L219-L234) explains why the computation preserves contextual powers. It says precisely which roots the regular languages have to cover. The distinction between generating a tuple and realizing it matters already for [Example 3.4](../../versions/v16/complete.tex#L537-L551). The [higher comparison](../../versions/v16/complete.tex#L597-L602) explains the order of the attachment before the recursive call. [Corollary 5.4](../../versions/v16/complete.tex#L1379-L1406) spells out the finite presentation used in the proof.

## Length and build

With v13's 11-point A4 layout and 20 mm margins, the proof grew from 11 to 15 pages. The source grew from 6,407 to 9,659 whitespace-delimited tokens. The largest additions concern the proof of attainment and the applications. The [section comparison, build checks and hashes](build-v16.md) include all five sections, verification of the 47 labels, 123 reference uses and PDF destinations, and the rendering checks.

## Review record

| Version | Reports |
| --- | --- |
| v13 | [Accepted proof audit](../audit-v13/README.md) · [Scientific addendum](../../science/audit-v13.md) |
| v14 | [Architect, scientist and developmental reading](plan-v14.md) · [Expansion map](audit-map-v14.md) · [External results](sources-v14.md) · [Build](build-v14.md) |
| v14 | [Scientific verification](../../science/complete-v14.md) · [Two returning auditors](auditors-v14.md) · [Independent student and adversarial reviewer](reading-v14.md) · [Narrative and language reports](narrative-v14.md) |
| v15 | [Disposition of the first findings and new ambiguity](recheck-v15.md) · [Science](../../science/complete-v15.md) · [Build](build-v15.md) |
| v16 | [Final focused checks](recheck-v16.md) · [Science](../../science/complete-v16.md) · [Build and length comparison](build-v16.md) |

The independent student, adversarial reviewer, two narrative readers and language editor each read the complete v14 source and PDF in separate contexts. The later edits clarify existing steps. Their checks cover the revised passages and their dependencies under the installed scope rules. The first two readers checked each intermediate version. The narrative and language readers compared the final text directly with v14. One writer was responsible for every manuscript edit.

## Scope of the verdict

No unresolved mathematical objection was found under the stated hypotheses and the verified imported results. The reports document AI-assisted mathematical review. The cited publications supply the external theorems. Their proofs were not re-audited. The historical unit convention in Tilson's chapter was not checked. The manuscript states the monoid convention it uses explicitly. No new proof search or full-paper development was undertaken.

**Stop for the author's assessment of the complete proof.**

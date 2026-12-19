# Independent proof audit of the accepted structured note v13

[Manuscript](../../versions/v13/structured.pdf) · [Source](../../versions/v13/structured.tex) · [Project brief](../../PROJECT-BRIEF.md) · [Scientific addendum](../../science/audit-v13.md) · [Review history](../README.md)

**17 December 2026.** The author accepted v13 as the structured note and requested a proof audit only. The source, PDF and all earlier manuscript versions are unchanged. The object of the audit is the same 11-page text, including its five labelled sketches. The checks below assess the mathematical implications behind the text. They do not convert the note into a complete-proof manuscript.

## Verdict

**No blocking gap was found in the transfer theorem or its applications under the usual algebraic language theory conventions.** In particular, the audit found a valid way to carry out each sketch with the stated data. One scope convention is necessary. The first substantial implicit background theorem should also be identified when the proof is expanded.

| Finding | Evidence and effect | Status |
| --- | --- | --- |
| “Quotienting lattice” in [Lemma 1.2](../../versions/v13/structured.tex#L65-L81) and [Remark 4.1](../../versions/v13/structured.tex#L670-L673) | The lattice contains the empty and full languages. Dropping either endpoint can invalidate the pairs criterion for empty inputs. Dropping the full language can even invalidate the generalized attainment statement. | Standard bounded reading verified. The broader reading is false. State the convention once in a future revision. No change to the Boolean-base transfer theorem. |
| [Lines 49–52](../../versions/v13/structured.tex#L49-L52) and [Lemma 4.6](../../versions/v13/structured.tex#L830-L838) | Passing from the union of a class and its dual to their Boolean closure needs intersection closure. The flank argument also needs quotient closure and both kinds of product. | Covered by the [polynomial closure theorem for quotienting lattices](sources.md). A reference at its first use would make the dependence explicit. |
| [Lemma 3.7, lines 561–565](../../versions/v13/structured.tex#L561-L565) | A marked factorization must be aligned with repeated copies of a profinite idempotent. Finite approximations with \(s+3\) copies for \(s\) marks supply a single unmarked interior copy and limiting flanks. | Reconstructed in the [computation audit](computation.md). The text remains a sketch. |
| [Lemma 4.8, lines 897–913](../../versions/v13/structured.tex#L897-L913) | Expanded equations may exclude shortcuts only at one root. Using goodness of that root for the expanded list would be insufficient. | Resolved by the exact induction at [lines 782–787](../../versions/v13/structured.tex#L782-L787). Only an unchanged list uses class-wide goodness. See the [attainment audit](attainment.md). |
| [Lemma 4.9, lines 932–949](../../versions/v13/structured.tex#L932-L949) | The generating set can be infinite. Goodness is not assumed closed. | A finite alphabet of quotient and tuple labels and induction on bounded height cover the limits. The [source check](sources.md) identifies a sufficient forest theorem. |
| [§5](../../versions/v13/structured.tex#L965-L1097) | The uniformity data and all imported separation algorithms have to match the claimed problems. | The mathematical inputs were checked against direct sources. The precise historical unit convention in Tilson's chapter and the page numbers of the indirect group-base pointer were not independently verified. |

### What fails under the broader lattice reading

For the class \(\{A^*\}\), the empty language cannot be separated from \(A^*\), though no pair exists. The dual singleton class gives the opposite empty-input failure. More substantially, if the only base language at a level is \(\varnothing\) and polynomial closure uses unions and marked products, the associated order is universal. Use \(A=\{a\}\), two single-vertex trees and the monoid \((\{0,1\},\max)\) recognizing nonemptiness. The right side of the fresh-edge formula at \(a\) contains \((1,0)\) by choosing the empty child. The left side cannot contain it. Splitting at \(\varepsilon a\varepsilon\) forces a diagonal \(a\), hence child coordinate 1. This is a counterexample to extending Remark 4.1 beyond the convention used by the [background theorem](https://www.labri.fr/perso/zeitoun/research/pdf/boolpol-full.pdf#page=5). Every class in v13's actual hierarchy includes both endpoints.

## Dependency check

1. The semantic definition decreases height or remaining root multiplicity. Deletion and splitting supply prescribed-root information. Appending a justifying idempotent uses two rotations and the *same* premise, independently of the algorithm.
2. The simultaneous equations in §4 are solved by strong induction on remaining old and new multiplicities. The compactness arguments and forest bound need no separation procedure. This proves the fresh-edge theorem at every prescribed root.
3. Algorithmic termination is a different induction, on maximum level in an enlarged system. A minimal counterexample permits a path without descent. Erasure then projects it to a lower-level path. The actual calls branch finitely, including the additional \(T^+\) requests.
4. Induct on these calls. At level one either supplied oracle gives the necessary base agreement. At higher levels the attached tree uses the independently proved fresh-edge theorem. For a fixed edge, position and premise the *outputs* are exact. The tested middle can change. Finite projection computes the image. Regular substitution supplies a recognizable set for a requested tuple and one true witness for each member that works in every context.
5. The input-tree theorem recovers common witnesses at one parent. Projection to the original recognizer and a one-edge tree give transfer. The count argument uses base separation, while the varying-base theorem accepts either oracle together with the recording morphism.

## Evidence and limits of review

Two fresh auditors first received the same [statement packet](statements.md), containing the definitions, hypotheses, assertions and the calls whose termination was at issue. Each returned an independent attempt before receiving the proofs. A separate fresh reviewer read the entire accepted manuscript without earlier assessments. The continuous scientist checked the actual assertions against the durable record. These are separate AI-assisted mathematical checks. The reasons and counterexamples in the reports supply the evidence.

| Record | Scope |
| --- | --- |
| [Challenge A](attainment.md) | Theorem 3.2, §4 and semantic prerequisites, including the first attempted obstruction and its resolution. |
| [Challenge B](computation.md) | §§1–3 and §5, using Theorem 3.2 as the independently checked premise. Both oracles, both examples, all five application and uniformity results. |
| [Adversarial review](reviewer.md) | All 1,099 lines and eleven pages. The first implicit result and a counterexample to the broader lattice convention. |
| [Scientific addendum](../../science/audit-v13.md) | Continuous check, adjudication of hypotheses and supporting derivations. |
| [External inputs](sources.md) | Identified source statements and bridges for polynomial closure, factorization forests and the separation procedures. This does not include a reproof of those publications. |

The five sketches remain in [Lemmas 1.2](../../versions/v13/structured.tex#L71-L81), [1.7](../../versions/v13/structured.tex#L172-L187), [3.7](../../versions/v13/structured.tex#L515-L578), [4.6](../../versions/v13/structured.tex#L822-L853) and [4.9](../../versions/v13/structured.tex#L928-L949). No claim, proof, terminology, layout or length changed in v13. A future complete-proof version would still have to put the relevant details and source references into the manuscript. This audit stops for the author's assessment.

## Identity of the materials

| Artifact | SHA-256 |
| --- | --- |
| Source | 3c52e570278dbf4e4d54ca83b30e8c9940a9b16cd468c8855cd225d55cafac88 |
| PDF | 1d741caa9e27253268e4ad034e19ed599adbc8e5d9809fcf76cec68ee19f1ed7 |
| Statements disclosed before the proofs | db19e11cdb02d17168f539c179b991053c4d8f81d0daca5d964a3574852f4cf7 |

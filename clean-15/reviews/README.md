# Expansion and review record

The [brief](../PROJECT-BRIEF.md) identifies the [mathematical source](../../clean-13/paperman-xii.tex), the [voice and abstract sample](../../src/main-flawed.tex), and the [comparison with earlier work](../../clean-14/paper.tex). See the [input checksums](../versions/SOURCES.sha256), [scientific record](../science/README.md), [source checks](../science/sources.md) and [notation, terminology, definition and algorithm inventory](../inventory.md). All review summaries here are the coordinator's, except where the record identifies another author. Paths in review comments refer to the indicated snapshot.

## Assignments and independence

The project uses TCS-writer revision 26a453d. The named roles were used without generic substitutes. The local user configuration requests fast service. The delegation interface provides no per-agent service status or switch.

| Role | Assignment |
| --- | --- |
| `tcs_writer` | Sole writer of the paper and the corresponding working inventory. |
| `tcs_scientist` | Continuing record of the mathematics, hypotheses, algorithms, witnesses, examples and sources. |
| `tcs_auditor` | Three independent attempts at portions of XII, followed by proof checks and checks of the expansion. A fourth independent attempt concerned the finite-rank correspondence for Place's trees. |
| `tcs_argument` | Four separate architectural readings. Each received the statements and setup, then the corresponding proofs after the initial reconstruction. |
| `tcs_student` | Developmental reading as the sections became available. A different, fresh student received the complete paper for a sequential reading. |
| `tcs_reviewer` | Independent complete-paper referee, separate from the readers of the drafts. |
| `tcs_build` | TeX, BibTeX and rendering checks, including the fixed PDF supplied to readers. |

## Development and mathematical checks

* [Initial audits](initial-audit.md) record the independent attempts from the [note's statements](../versions/xii-claims.txt) and the subsequent checks against the actual proofs.
* [Opening and preliminaries](front.md), [trees, generation and attachment](generation.md), [ordinary recursion](ordinary.md) and [general case and applications](general.md) record the structural passes. The statement extracts and snapshots are preserved for each reading. These are scoped readings of developing material.
* [Developmental reading](development.md) records changes requested during expansion, including the reconstruction of both algorithms before their proofs. These notes are historical. The complete-paper reading below is independent.
* The independent check of the added comparison with Place's trees verified enumeration with set-valued children, consistency of witnesses at each rank, finite tests in both directions, and the conventions on emptiness and prefix conversion. The passage specifies ranks before conversion. No common finite rank bound is asserted. The auditor checked the original conference references, chains and junctures, and the withdrawal notice. See [the scientific argument](../science/README.md#places-finite-rank-trees).
* The mathematical source has 8,427 text words on 15 pages in the note's own format. The new format is LIPIcs. The expansion supplies the finite-coordinate proofs, examples, tree constructions, explicit algorithms, termination and soundness arguments, and a new consequence for the trees of Place. The mathematical hypotheses for the two decisions are those of XII. The abstract uses the source paper's wording where consistent with them. There is no complexity claim or priority claim from the earlier version.

## First complete reading

The [first full-paper review version](../versions/v1/paper.pdf) is fixed by [17 input hashes](../versions/v1/SHA256SUMS). The SHA-256 of that manifest is `3159769cfa0b1f94d4de22ab643817cc2dc45541267c290495fef0ebcff60aef`. The paper has 46 A4 pages, 21,184 text words plus 213 words in headings by TeXcount. All citations, references and bookmarks resolve. The page 37 vertical underfill was inspected in the PDF. This is the first complete reading version, distinct from the earlier [developmental draft](../versions/draft/).

[Complete first reading](complete.md) gives the order of the v1 review, its independent verdicts and repairs. [Review after the handoff](revision.md) covers v2, the byline, examples, entry at the preliminaries, appendix, and reconstruction from statements and then from the full text.

## Three algorithms

The [algorithm review](algorithms.md) follows the decision to present only the three principal computations as numbered algorithms. The [v2–v3 diff](v2-v3.diff) also contains the local corrections still pending after the v2 reading.

Further named assignments included separate `tcs_argument` readers in architecture and progression modes, a `tcs_precision` reader for meanings and dependencies, and `tcs_auditor` for the product construction and its applications. Additional `tcs_student` assignments separated complete reading, entry at the preliminaries and an exercise withholding the principal correctness proofs.

## Delivery

The [final paper](../paper.pdf) and [complete source archive](../paper-source.zip) match [version 5](../versions/v5/SHA256SUMS). See the [v2–v5 comparison](v2-v5.diff) for the change from seven procedures to three algorithms and completion of the earlier review. The [v3–v4](v3-v4.diff) and [v4–v5](v4-v5.diff) comparisons distinguish the local clarifications from the final layout adjustments.

An independent `tcs_language_editor` read v3 in full and rechecked the wording of v4. Four `tcs_typesetter` readers examined all 51 pages and the reflow. The [algorithm review and final verification](algorithms.md) identify the scope of each pass. There were no profile substitutions.

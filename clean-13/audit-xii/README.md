# Paperman XII · Projected realizations of comparison trees

[Manuscript](../paperman-xii.tex) · [PDF](../paperman-xii.pdf) · [Scientific record](science.md) · [Changes from XI-first](paperman-xii.diff)

## Brief

Prepare a short expert note for a specialist in algebraic language theory familiar with separation, polynomial closure, finite monoids, Simon's theorem and profinite words through sequences and finite morphisms. Assume no knowledge of this proof. The main result computes projected realizations of arbitrary finite comparison trees. Preserve the hypotheses for fixed and varying bases, both choices of oracle, the two separation results and covering. Use the [project conventions](../../AGENTS.md) and the existing author samples for voice. Preserve the typography and diagram. Aim for the previous length without sacrificing the argument.

Start from the [first XI source](../audit-xi/unified/baseline/paperman-xi.tex) and its [PDF](../audit-xi/unified/baseline/paperman-xi.pdf). Their SHA-256 hashes are f28b5fb5cd03d256d755dcb2294952634d12422a3b6222221dbdcc687616c3ad and e5fa87b6620dcdb4a6ef885909c61b21a93d1d604b804cc0a8f7462febabb0d3. All previous versions are protected.

## Decisions for the merger

* Keep the [opening and attainment proof of X](../paperman-x.tex) as carried over to XI-first. Motivate the extra coordinate when introducing it.
* Use direct comparisons through §5. In §4 state the spelling argument in a form that can be used again on trees with bounded root branches. Generate each actual comparison once. Use the [later XI](../paperman-xi.tex) for the motivation of empty paths and the full scope of a dependency step.
* Keep a separate ordinary decision at the identity map. Only after the traversal argument in §6 introduce replacement. Restore the [implications of IX](../paperman-ix.tex) for the extended tests, distinguishing one finite set from a set for each number of rounds. Use the source paths of the composite map to check rank decrease. Account for all replacements in the dependencies and thresholds. Reuse §4 in the finite-family proof.
* Check the mathematics first and on the written revision. Obtain separate assessments from the returning student and argument reader and two isolated fresh readers. Stop at the expert-note stage.

## Mathematical checks

The first XII source was `953e7985f4f94062cfc8256d60626b7c99754018061721f4ee4cc2e252d8f456` and its eight-page PDF was `814ae742b2edb7c56c4f6f809d8415175f5433b6619070d5223d798152df2f06`. The sole manuscript editor was `tcs_writer`. The `tcs_scientist` verified the merger before editing and checked the [written proof and its consequences](science.md#verification-of-the-written-revision).

**Independent proof audit.** Before seeing the proposed argument, `tcs_auditor` received the definitions, hypotheses and claims, with attainment, the direct map induction, traversal criterion and compression bound as dependencies. The auditor independently reconstructed the shared spelling argument, comparison witnesses, radius induction and extension by composition. After that report the auditor checked the written revision against XI-first, including both oracles and downstream applications.

A comparison can exceed the bound on the output tree at higher levels. The finite set passing its own tests is obtained for the modified tests. The rank recursion then includes all composites, with a separate choice of replacement for each comparison. Rejection from failure at the prescribed round requires reduction. A later failure requires a larger radius. The auditor found all these conditions satisfied and requested no mathematical repair.

## Returning readers

Both original readers confirmed retaining their earlier comparisons and retrospectives. They read all eight pages and the corresponding source independently.

**Student.** Preferred XII to XI-first and X for the note and for expansion. The successive duplications explain the distance induction. The reader recovered the two uses of the branch bound and distinguished the computed threshold for the identity from the thresholds needed in the general proof. The display after traversal clarified the quantifiers. The reader favored the local extension over a parameter for arbitrary collections of replacements.

**Argument reviewer.** Preferred XII to XI-first and X for both purposes. The augmentation anticipates the calculation at the common root. Repeating a singleton motivates collapsed arrows and the extra copy at a comparison. The two displays serve different stopping arguments. The local extension keeps source paths fixed and makes reuse of the rank induction apparent.

Both readers found no missing mathematical step at this stage. Both reserved an example distinguishing permission from the weaker comparison used in lifting for a future full paper. Both suggested removing the isolated proof-ending sentence on page 7.

## Final revision and build

The writer moved the square to the last equality of §4 and removed “This proves the claim.” The [scientist](science.md#final-check) and independent auditor verified that the mathematics is unchanged. Both returning readers checked pages 6–8 again. Section 5 opens page 7 and the compression claim remains together. Both cleared the reflow.

* [Source](../paperman-xii.tex) · SHA-256 `2ff477099f3300e9c2f13ea9e11384199c6fdaf4f963253be614c98199775f7b`
* [Rendered note](../paperman-xii.pdf) · SHA-256 `ef158e1f883a26e3b703dec7f14929cac19d4f660abaa416899dcace71ff9e8a`

The `tcs_build` agent built the note from `clean-13/` with the following commands.

```sh
latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
cp build/paperman-xii.pdf paperman-xii.pdf
```

XI-first and XII both occupy eight A4 pages. TeXcount gives 4,510 and 4,609 words of text respectively. The final build had no unresolved references, warnings or box diagnostics. The PDF passed `qpdf --check`. The rendered pages were inspected on the first build and the affected pages again after reflow.

## Independent readings of the final revision

The two fresh readers received the final XII source and PDF in isolated contexts, with the intended audience and expert-note criteria. Neither received previous assessments or other drafts.

**Argument reviewer.** Passed all eight pages. The common source motivates trees. The continuation equations and successive limits explain the bounds and common idempotent. The reader recovered both rank decreases and the reason a traversal-dependent threshold leads to a search for one finite set of merges. Recommended retaining the ordinary decision before the extension to arbitrary trees in the full paper.

**Student.** Read all eight rendered pages in order, including the diagram and corollaries, then the entire source. Reconstructed the square bound, the order of the limits, the path rank decrease, and both stopping rules. Checked a one-edge instance over the trivial base. The reader distinguished the finite set, compression bound and modified thresholds used in the proof from the data computed by the algorithm. Recommended preserving the change from per-round finite sets to one finite set and the two cases for the limiting representative in compression. Found no obstacle to expansion.

## Status

The expert note has no outstanding objection from these checks. The two student readings used `tcs_student` and the two progression readings used `tcs_argument`. All named profiles were instantiated directly, with no substitutions. The assessment covers this expert note only. No full-paper referee verdict or language review was sought.

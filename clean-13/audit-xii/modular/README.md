# Paperman XII · Modular proof of attachment

[Project brief](PROJECT-BRIEF.md) · [Source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Frozen TeX](baseline.tex) · [Frozen PDF](baseline.pdf)

[Notation and terminology](notation.md) · [Working definitions](definitions.md) · [Scientific record](science.md) · [Previous review](../structured/README.md)

## Scope

The author selected the fully modular variant of the previous proof comparison. Retain three results on profinite monoids and derive attachment in a single induction. Check notation, definition order, terminology and the status of the algorithms throughout. Preserve the expert-note stage and the mathematical content of the other sections.

The baseline is the reviewed structured note, MD5 `ad97b7db4a82dbe9edcbbf9901ec11bb`. Its ten-page PDF has MD5 `ed1b6e04c65c7f6d9f5d1efcb8e6ae8e`. TeXcount reports 5,184 prose words, including 1,118 in §3. Comparisons use the same page geometry, font sizes and counting method.

## Before editing

The installed skills and profiles resolve into the submodule at `9cda586d5358e4defa19d6d075ffb93cc2504994`. The coordinator reopened the installed instructions and role briefs. The previous search included an independent comparison of the modular alternative. The assignment here is integration of the author's choice.

The continuing scientific record links to the earlier justifications. The scientist established the new §3 and identified its downstream dependencies before the writer started. The writer recovered the notation, terminology and definition inventories before changing the manuscript. The pre-edit SHA-256 values were `14395b03095e7a2999ac730e950ce1ecc6a98343495a7543e96409f842d3a4d2` for notation and `358a8a05fc0520e85cc8d13d7a2c7a0d63bda9314f77be07cc183e60f429af18` for definitions. They are working records, updated with the manuscript.

The independent auditor first received the hypotheses, the statements of the two existing toolbox results, pre-attachment material and the new claims. The auditor reconstructed the least-depth and repeated-ends argument. For simultaneous attachment the first attempt obtained the closed set of failures and the common limit. It left open why doubling is allowed for every setwise factorization. The auditor then received the proposed derivation to check that implication and the remaining steps.

## First integrated revision

[Review TeX](first-reading/paperman-xii.tex) · [Review PDF](first-reading/paperman-xii.pdf) · [Scientific checks](science.md)

The first revision has SHA-256 `499e7bfccc349858c69d31798cba449a9edaf63ed4d842c7e49b76e6d11dc3cb`. The PDF has SHA-256 `8e3af55a31470e337de3cdd7fafed3bcf00d61a32155082005b452efd433ca67`. It has ten pages, with seven lines remaining on page 10. The final build pass reported no unresolved reference or box diagnostics. TeXcount reports 5,170 prose words, including 917 in §3.

* **Science.** Verified the complete integrated argument including both oracle choices, all recursive calls, the two stopping conditions and the role of projection. Make the ambient monoid of the equality of powers explicit at the beginning of the tree-map argument.
* **Audit.** The auditor checked the whole source and the baseline diff. In particular, the strict enlargement applies to every setwise factorization and one late index works for every list. The implication is in the [scientific continuation](science.md#single-induction-for-simultaneous-attachment). The two flanks and the middle have the same order in the figure, derived rule and applications. There was no capture or changed quantifier. No removed statement supplies a premise in the downstream arguments.
* **Progression.** The reader reconstructed the route from the statements, then read all six sections and the PDF. The three profinite results feed the graph application in order. The reason for quantification over every middle set becomes clear in the enlargement calculation. The reader suggested an optional earlier reminder. The finite projection and limits play no algorithmic role.
* **Precision.** The reviewer checked all source lines and ten rendered pages. At line 58 the specialist convention that a quotienting lattice consists of regular languages should be explicit. The intersections argument uses countability and eventual membership, and every application is to regular languages. The first version's terminology distinguishes generation at and above a profinite word, as well as regular languages of spellings and their closures.

### Independent student reading

The fresh reader had only the general role and writing instructions, expert prerequisites and the fixed manuscript above. The reader covered all ten pages in order, resuming the same reading record after interrupted sessions. No review reports, solutions or inventories were supplied.

* Before the decision proofs the reader identified the given morphism, product with the fixed coordinate, the ordered query and how to obtain the coordinate from the exact idempotent count with base separation. The two-element example tracking a letter distinguishes the supplementary coordinate from the trivial map. At the initial description of the finite language the reader recovered the monoid preimage and recursive regular substitution, including the empty spelling. For radius one the query precedes deletion. For radius two one round comes first.
* Before the §5 proof the reader gave the ordinary procedure as computing the threshold on the identity, starting at radius one more than the threshold, performing exactly the threshold number of deletions and testing nonemptiness. On one ordinary edge over a trivial monoid the threshold is three. Before the §6 proof the reader gave the replacement procedure, including trying the next radius if a query first fails at stabilization. A block labelled by units can still succeed without any surviving merge. The proofs confirmed both accounts.
* The first reading withheld acceptance on first-use and reminder grounds. At p. 2 explain the need for extra copies before referring to flanks. At p. 7 recall the vertex level bound in the path rank. At p. 9 recall the root reset and higher subtrees in the compression proof and reintroduce the recognizing morphism after projecting off the extra coordinate. Replace the distant bound in the actual-merge argument on p. 6 with its explicit cardinality. The reader could reconstruct all substantive mathematical inferences.
* After collecting the independent findings the coordinator asked the writer for these local changes, the scope clarification in §1, the base quotient reminder in §4 and local prose economies. Keep the proof order. The argument reader's additional suggestion about the maximum size of a middle set is optional. The note uses the condition on every middle set directly, with the doubling motivation immediately before it.

## Revised manuscript

[Source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff)

| Measure | Frozen | Revised |
| --- | ---: | ---: |
| Pages | 10 | 9 |
| Prose words, whole note | 5,184 | 5,177 |
| Prose words, §3 | 1,118 | 915 |
| Inline formulas, §3 | 214 | 166 |
| Displays, §3 | 9 | 6 |

TeXcount measures source prose and counts formulas separately. Some of the reduction in §3 allowed scope clarifications, reminders and explicit input conventions elsewhere. The shorter page count also reflects fewer displays and better use of line endings. Page geometry, font sizes, display spacing and theorem style are unchanged. The three toolbox statements occupy page 4, and the simultaneous attachment lemma and its application fit on page 5.

* **Version.** SHA-256 `44a0c7bfc14bb79479ca4cd631336a540a41590096d4a9d0db188e13cca6aacd` for the source and `2ab5f1924abcb2ab9deacedc58e7a9574c9215482ee6f36a970bb952bd74260b` for the PDF. Applying the delivered unified diff to the frozen source reproduces these TeX bytes.
* **Scientific review and audit.** The scientist verified the nineteen local line changes, within the scope of the prior full scientific check. The independent auditor rechecked the hypotheses, witness choices, bounds, decreases and both decisions. Neither reported an outstanding mathematical issue.
* **Progression and precision.** The readers returned to the affected text in the new rendering. They confirmed the reason for two copies before the larger multiplicity bound, the correct scope of the lattice of languages, unchanged orders of choice and the separation of proof witnesses from computed values.
* **Writer and build.** The writer updated both working inventories and inspected all nine rendered pages, including primes and the merge diagram. The build profile ran `pdflatex -interaction=nonstopmode -halt-on-error paperman-xii.tex` twice in a separate build directory. The final log has no unresolved references, warnings or box errors. All 76 source references have targets among 44 distinct labels. The set of external links is unchanged.
* **Student.** After the independent reading of v1 the same reader checked the revised passages, their lead-ins, later uses and the reflow to nine pages. All first-reading objections were resolved. The reader found the notation natural, especially the distinction between generation at a fixed root \(D_S(u)\) and generation above it \(D_S(\uparrow_i u)\). The reminder of the level reset in \(\tau_a\) removed the need to look back in the compression proof. Both decision procedures survived the trims. This was a focused follow-up on v2.

## Assignment and coverage

The seven installed profiles used were `tcs_scientist`, `tcs_writer`, `tcs_auditor`, `tcs_student`, `tcs_argument` in progression mode, `tcs_precision` and `tcs_build`. There were no substitutions. The assessment concerns the expert note. Full-paper refereeing, a separate idiom review and a separate layout review were outside the assignment.

During the review the installed framework advanced from `9cda586` to its successor `32a693f`. The assignment table and profiles stayed the same. The coordinator reopened the skill and checked the changed references. The writer reopened the updated instructions and rechecked all six sections, including unchanged passages, analogous notation in independent proofs, alternative wording, the merge diagram and indirect dependencies. The scientist also reopened the updated instructions and traced the status of the constructions through the correctness proofs, termination arguments, indirect callers and uniformity claims. Both confirmed that the two procedures agree with the scientific record.

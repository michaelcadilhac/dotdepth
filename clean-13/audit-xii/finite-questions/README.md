# Paperman XII · Finite lists of questions in §8

[Delivered TeX](../../paperman-xii.tex) · [Rendered note](../../paperman-xii.pdf#page=11) · [Unified diff](paperman-xii.diff) · [Scientific record](science.md) · [Inventory](inventory.md)

This expert-note revision implements [formulation Q](proposals/Q.md) and the [direct compression argument](proposals/direct.md) for single trees. The [brief](PROJECT-BRIEF.md) records the scope and the [previous review](../root-languages/README.md) covers the unchanged §6. The manuscript changes are confined to §8. The statement and proof of Traversals, Definition 8.2, the final proof of Theorem 1.1 and the applications to covering and to individual bases are unchanged.

## The argument

For each reduced lift, emptiness at any depth in the original §6 calculation decides rejection. For acceptance the algorithm enumerates finite lists of questions. A merge contributes its premise language when every question of that merge occurs on the list. For verification a level-one pair calls the supplied separation procedure. A higher-level question already contains the comparison with the premise. That question and the input each require a replacement with nonempty language.

Lemma 8.3 proves soundness using the rank of §6.6. Lemmas 8.4–8.5 and Corollary 8.6 give the finite family of replacements directly. The proof keeps the higher parts of equivalent representatives in a single bidirected block and attaches entire trees from strict successors. Lemma 8.7 uses this family to prove that one list suffices for every generated input at fixed parameters. The decision procedure needs neither the family nor a bound on the list. It uses no higher-level separation call, modified depth calculation or stabilization of a table of languages.

## Revisions and checks

| Revision | SHA-256 prefixes for TeX and PDF | Pages | TeXcount body words | Changes |
| --- | --- | ---: | ---: | --- |
| [Baseline](baseline/paperman-xii.tex) | 85551905 / [90b80fdb](baseline/paperman-xii.pdf) | 13 | 7,092 | Before this task |
| [First reading](round-1/reading.md) | 0fb02bd2 / [02fbb0b0](round-1/paperman-xii.pdf) | 14 | 7,531 | [Integration](round-1/changes.diff) |
| [Clarifications](round-2/paperman-xii.tex) | 26b10fe3 / [f5f94cb1](round-2/paperman-xii.pdf) | 14 | 7,636 | [Scope, reminders and purpose of the bound](round-2/changes.diff) |
| [Wording](round-3/paperman-xii.tex) | 97bbb7f9 / [8aafc130](round-3/paperman-xii.pdf) | 14 | 7,656 | [Four lines on the checks and their witnesses](round-3/changes.diff) |
| [Delivered source](final/paperman-xii.tex) | f7518d49 / [82e43620](final/paperman-xii.pdf) | 14 | 7,650 | [Leastness argument at the page break](final/changes.diff) |

The note gained 558 text words. The new text gives separate constructions for the two outcomes, states which comparisons are needed and supplies the argument for arbitrary passing lists. It also spells out the simultaneous finite choice of conditions. The preamble, fonts, margins and spacing are unchanged.

The installed TCS-writer revision was `32a693f`. The continuing `tcs_scientist` established the argument before integration and checked the written proof and consequences. The sole `tcs_writer` edited the note and maintained the inventory. An independent `tcs_auditor` returned a [first attempt](proposals/audit-task.md) before seeing the integration. Fresh `tcs_student` and `tcs_argument` profiles read the note independently, the latter in progression mode. The `tcs_build` profile compiled each snapshot. There were no substitutions. No full-paper referee or independent typography review was requested.

## Resolution of the readings

The [first reading](round-1/reading.md) and the scientist’s account distinguish the original checks from the later focused reviews. The second snapshot records the first clarification pass. The next four wording refinements and the one-line reflow fix received a combined local recheck by the student, argument reviewer and proof auditor.

* **Student.** The student reconstructed the algorithm and tested it on a unary example before seeing the proof. The full first reading and subsequent checks on pages 11–14 confirmed that account. The reminders now identify the premise, middle, conclusion, duplicated source and the two maps used at a merge. The input instruction and both checks fit together. The last sentence of the leastness argument now ends on page 13.
* **Proof auditor.** The opening of §8 now fixes targets rooted at zero while retaining unreduced maps in Traversals. The higher question may use a different target because postcomposition preserves the decrease on the source. Lemma 8.7 restricts generation only on bounded targets. Every application of the merge rule into such a target has a bounded premise and every question of that application is listed. The final wording and both choices of separation procedure passed.
* **Argument reviewer.** The bound now has a purpose before the replacement definition. It applies to the languages needed to witness successful checks. The reader is told why these witnesses exist and why their bound need never be supplied to the computation.
* **Scientist.** The [final check](science.md#final-check) covers the revised proof and its consequences for the corollaries and uniformity conditions. The inventory now specifies that the recursion computes the depth and that the rank proves termination. No scientific objection remains within the reviewed scope.

## Build and verification

From `clean-13` the builder used

```sh
latexmk -norc -pdf -outdir=build/finite-questions -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
```

The final build reported no warnings, unresolved references or box issues. All 144 source references resolve among 55 distinct labels. The PDF passes `qpdf --check` and all 144 internal links have destinations. Pages 1–10 match the baseline pixel for pixel at 90 dpi. The coordinator inspected rendered pages 11–14. The source patch applies in both directions with zero fuzz and reproduces the frozen files byte for byte. Its paths are relative to the repository root.

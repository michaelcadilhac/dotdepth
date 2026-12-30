# Paperman XII · Terminology revision

[TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [All 29 decisions with line numbers](inventory.md) · [Scientific checks](science.md)

The [author’s decisions](../projections/review/author-decisions.md) are implemented in the expert note. Of the 29 proposals, 26 changed the text. The heading “Projection generation” (1), the term “relational morphism” (8) and the final sentences of Replacement (20) remain. The [brief](PROJECT-BRIEF.md) records scope and prerequisites.

Definition 3.1 now permits reading a finite map as its tree with the corresponding vertex values. Generation above a word is defined directly by a union over the words above it. Splitting states the two product equalities under their respective hypotheses, retaining the caveat at the identity. The proofs specify which generation witnesses, subtrees and replacement inequalities they use. Both algorithms, their hypotheses, multiplicity bounds and stopping rules are unchanged.

## Revisions and checks

| Version | TeX SHA-256 prefix | PDF SHA-256 prefix | Pages | TeXcount text words |
|---|---|---|---|---|
| [Baseline](baseline/paperman-xii.tex) and [PDF](baseline/paperman-xii.pdf) | `df08f3d0` | `b582417e` | 11 | 5,665 |
| First reading | `27651df2` | `60ee09a1` | 11 | 5,805 |
| Delivered | `ea7453e3` | `b16cf090` | 11 | 5,801 |

TCS-writer revision `32a693f` was used with the following named profiles and no substitutions. The assessments cover this expert-note revision.

- **Scientific review.** The continuing `tcs_scientist` checked the choices before editing, then the integrated proof and its dependencies. The returning `tcs_auditor` independently checked the changes against the earlier audited text. Both verified the three final changes. The shared witness of a merge, the distinct source occurrences, the finite sum of unused multiplicities and both uses of the replacement relation retain the required quantifiers.
- **Writing and precision.** The sole `tcs_writer` maintained the [inventory](inventory.md). The returning `tcs_precision` checked all 29 decisions, the diff and all 11 pages, followed by a check of the three revised passages on pages 4, 7 and 10.
- **Readability.** The same `tcs_student` and `tcs_reviewer` who evaluated the original proposals independently rechecked the implementation. The student read the entire first revision in order. The referee followed the affected claims and proofs through both algorithms. The student identified a possible finite-word reading of “generating word” in the singleton cases. The final wording at lines 397 and 530 specifies where generation holds without imposing finiteness. At line 241 a shorter lead-in keeps both equalities together. Both readers checked the final passages in context and accepted the revision within scope. No unresolved objection remains.
- **Build.** The `tcs_build` profile compiled both versions using the command below in `clean-13/`. The final PDF matches the build byte for byte. The final log has no warnings, unresolved references or box diagnostics. The 82 internal links resolve, with separate destinations for the two equations in §6. The preamble, diagram and external links match the baseline. The diff reproduces the final TeX and reverses to the baseline with zero fuzz.

```sh
latexmk -norc -pdf -outdir=build/terminology -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
qpdf --check build/terminology/paperman-xii.pdf
```

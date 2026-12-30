# Paperman XII · Projections and preliminary reduction

[Current source](../../paperman-xii.tex) · [Compiled PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Terminology review](../terminology-review.md)

[Independent decisions on each terminology proposal](review/verdicts.md)

## Order of work

1. Freeze the [original source](baseline/paperman-xii.tex), [PDF](baseline/paperman-xii.pdf) and [terminology review](baseline/terminology-review.md). The [merged brief](PROJECT-BRIEF.md) records the order of precedence. It combines V1, V2 and V3 with the later preliminary reduction A.
2. Check the reduction, integrate it once at the beginning of §6, and verify both decision procedures. [Scientific record](science.md) and [definition and notation inventory](inventory.md).
3. Build the revised note. The manuscript for the subsequent terminology review is fixed at TeX `df08f3d0` and PDF `b582417e`.
4. Refresh the terminology review on that version and collect separate assessments of the [proposed edits](review/proposals.md). These assessments do not authorize further changes to the manuscript.

## Scope

The most recent proposal replaces V2's standalone augmentation lemma. Both algorithms normalize and reduce an original map, then try its lifts to the product image. The proofs use the refined bounds throughout. A successful lift suffices to output the original map. The two alternative constructions from the [augmentation search](../augmentation-search.md) remain separate.

## Checks

| Artifact | Original | Revised |
|---|---|---|
| TeX SHA-256 prefix | `a30402b4` | `df08f3d0` |
| PDF SHA-256 prefix | `5d087654` | `b582417e` |
| Pages | 10 | 11 |
| TeXcount text words | 5,344 | 5,665 |

The preamble, margins, font size and spacing settings are unchanged. The final page begins with the proof of Theorem 3.2. All 78 internal references resolve to unique targets among 50 labels. The two displayed conditions in §6 have distinct PDF destinations. The log has no box or reference warnings. The PDF passed `qpdf --check`. The diff reproduces the new TeX from the original and the original from the new TeX, with zero fuzz.

To reproduce the build, run the following in `clean-13/`.

```sh
latexmk -norc -pdf -outdir=build/projections -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
qpdf --check build/projections/paperman-xii.pdf
```

## Assignments

The project used the installed TCS-writer revision `32a693f`. The named profiles for this integration were `tcs_scientist` for scientific continuity, `tcs_auditor` for independent verification, `tcs_writer` for the TeX, and `tcs_build` for compilation. A new `tcs_precision` reading updated the terminology assessment. A fresh `tcs_student` and `tcs_reviewer` read the fixed manuscript independently, with their verdicts limited to the requested terminology questions. There were no profile substitutions.

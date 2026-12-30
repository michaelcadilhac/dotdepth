# Paperman XII · Shortest partition in §3

[Brief](brief.md) · [TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Baseline](baseline/) · [Scientific record](science.md)

## Revision

The [previous revision](../simultaneous-generation/README.md) supplies the frozen baseline. Only the three paragraphs treating nodes of arity greater than two in the proof of profinite factorization changed. Each child determines a chain of unions over its successive finite classes. A shortest partition with matching end chains has at most one piece per chain. This bounds the number of pieces before taking limits. At the two ends of a piece, the limiting values eventually belong to the same chain, which gives the required comparison.

The new proof can give a larger auxiliary bound on decomposition depth. Neither algorithm uses its value. The theorem, the bound on multiplicities, simultaneous generation and the application to trees are unchanged.

## Review of the expert note

The preceding proof search supplied the independent comparisons by `tcs_argument` and `tcs_student` and two mathematical checks by `tcs_auditor`. The argument reviewer preferred choosing a bounded partition before extraction and proposed stating the reason for comparing the two ends. The revised passage gives that reason when introducing the chain.

The `tcs_scientist` established the argument before integration and [verified the actual revision and its applications](science.md#verification-of-the-written-revision). The `tcs_writer` alone edited the note. A returning `tcs_auditor` checked the source and diff, including the use of the result in simultaneous generation. The finite coordinates witnessing membership of the two limiting values can differ. Each chain eventually contains both values. With at most M chains, Simon height h gives depth at most Mh, and taking least depths gives the required strict decreases. No repair was required.

An independent `tcs_student` read pages 1–9 of the final PDF in sequence and checked the notation against the matching source. The student reconstructed §3, including transfer of all flanks at one idempotent, the uses of attainment in §§4 and 6 and both decisions. The note was acceptable for the stated specialist, with no required repair.

## Build and checks

The `tcs_build` profile used the [project build](../README.md#final-revision-and-build). The PDF passed qpdf. The LaTeX log has no warnings, box diagnostics or unresolved references. The coordinator checked the rendered pages and reproduced the revised source byte for byte by applying the patch to the frozen source. All assignments used the installed named profiles without substitutions.

| Measure | Baseline | Revised |
| --- | ---: | ---: |
| A4 pages | 9 | 9 |
| TeXcount text words | 4,624 | 4,611 |
| Inline formulas | 821 | 816 |
| Displays | 26 | 27 |

Source SHA-256 `6015fcf4fe2e779fe4196f8c68e076ac3d12f367ba8a5f832b6d013775a3a32c`

PDF SHA-256 `419f5dafdb2eb89214404c2ebeb203c230e6eb4c9203f99da4eded1e450db1e0`

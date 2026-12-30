# Paperman XII · One witness per factor

[Brief](brief.md) · [Source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Diff](paperman-xii.diff) · [Frozen baseline](baseline/) · [Scientific record](science.md) · [Separate transfer investigation](transfer.md)

## Integration

The only changes to the [preceding version](../minimal-partition/README.md) are in the proof of simultaneous generation, lines 216–234. Fixing the factor determines one witness that works for every tuple. The binary case multiplies the witnesses. At a ternary decomposition the smaller factor supplies its witness whenever its set contains the requested set. Otherwise the original growth calculation permits twice as many flanks at one idempotent. The theorem on profinite factorization, the finite transfer argument, the bound and the algorithms are unchanged.

## Checks

The proposal had already been compared by the student and argument reviewer and checked by two auditors in the preceding search. The `tcs_scientist` verified the mathematics before editing and [checked the written revision and affected applications](science.md#verification-of-the-written-revision). The `tcs_writer` alone edited the manuscript. A returning `tcs_auditor` verified the final source against the patch. In particular, failure of the first case forces the strict enlargement needed for the numerical bound. The tree application and later uses at lines 293, 409 and 418 remain valid.

A fresh `tcs_student` independently read all nine pages of PDF `560a3178` in order and checked the matching source `be00fa5d`. The reader reconstructed simultaneous generation, both rank decreases, finite replacement and the distinction between rejection and increasing the search radius. No repair was required for the specialist audience.

## Build

The `tcs_build` profile ran the project build and checked the log and PDF. There were no errors, warnings, unresolved references or box diagnostics. The PDF passed qpdf. The coordinator checked the rendered pages, including the break in the argument between pages 4 and 5. Pages 1–3 and 9 rendered identically to the baseline. Applying the patch to the frozen source reproduces the final source byte for byte.

| Measure | Baseline | Revised |
| --- | ---: | ---: |
| A4 pages | 9 | 9 |
| TeXcount text words | 4,611 | 4,607 |
| Displays | 27 | 27 |

Source SHA-256 `be00fa5db351cb0b19b72ce97548ed47779398ac52162a857f70ceadb72f19fb`

PDF SHA-256 `560a3178e52c2b1c7fa19e0ae0e3f818d90929cb47a0f24579e6235696b5c8b4`

## Search kept separate

Two returning `tcs_searcher` profiles investigated ways to remove the idempotent refinement. Two `tcs_auditor` instances independently derived the key steps and checked the alternatives. The returning `tcs_student` and `tcs_argument` compared both proposals with the integrated version in independent contexts. Their [preferred argument](transfer.md) is recorded separately. No alternative from this investigation was applied to the paper. All assignments used the named profiles without substitutions.

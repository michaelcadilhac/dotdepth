# Paperman XII · Finite transfer and simultaneous generation

[Brief](brief.md) · [TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Baseline](baseline/) · [Scientific record](science.md)

## Revision

The [previous revision](../exponential-bound/README.md) supplies the frozen baseline. The proof changes are confined to §3. The final text also recalls the meaning of $\pi$ in §4 and $\tau_v$ in §6. In the profinite version of Simon's theorem the finite image controls the three factors and the relation supplies a single endpoint for the two flanks. Finite transfer supplies the common idempotent with the prescribed coarser image. The simultaneous generation lemma applies to actual factors of a fixed target. The last calculation in that lemma uses transfer at the target to obtain an exact factorization even after enlarging the middle set.

The application to trees checks the generators by induction on unused multiplicities of existing root types. A merge leaves the word unchanged. Consequently the permitted set and the bound for the extra entries are unchanged. The two algorithms, the multiplicity bound and the hypotheses on the base are the same as in the baseline.

## Checks

The prior proof search supplied the comparison by the `tcs_student` and `tcs_argument` profiles and two independent mathematical checks of the proposed architecture. The `tcs_scientist` profile established the argument before integration, then [verified the written proof and later applications](science.md#verification-of-the-written-revision). The `tcs_writer` profile alone edited the manuscript.

Two `tcs_auditor` instances verified §3 on the revised source at `87441c14`. One returned from the earlier search. The other first attempted the claims from their statements. In that attempt, taking limits of endpoint values from a finite factorization forest did not suffice, since different memberships could appear at the two limits. The independent check of the written proof resolved this issue. The last qualifying child belongs to both a varying class and a fixed class at the limit, and these two classes are nested. A later occurrence of the same first-limit value would contradict the cut. This gives the bound on the number of pieces.

Both audits found the exact factorization at the prescribed target and the transfer of the entire tuple sufficient. The later uses in §§4 and 6 respect the bounds even when some other root types are at capacity. Neither decision requires computing the finite morphisms in §3 or a bound on the decomposition depth.

The independent `tcs_student` read the nine-page rendering at `e362d771` together with its [matching revision](reading.diff) of the source. The student reconstructed the two inductions for simultaneous generation, the last qualifying child argument, the application to old merges, and both decision procedures through covering. The reader requested reminders of the initial tree and notation where they recur. The [five local changes](reminders.diff) add these reminders and make the simultaneous quantification and the choice of the product coordinate explicit. A returning proof auditor and the scientist checked all five changes. The same student checked pages 4–8 of the final rendering with the revised source, including the page breaks and later uses, and accepted the result at the expert-note stage.

## Artifact checks

The `tcs_build` profile used the [project build](../README.md#final-revision-and-build) and checked the final PDF with qpdf. The log has no warnings, box diagnostics or unresolved references. The coordinator inspected the revised pages, checked that the [full patch](paperman-xii.diff) reproduces the final source byte for byte, and compared the sections outside §3 against the baseline. The two reminders are the only changes there. All assignments used the installed named profiles without substitutions.

| Measure | Baseline | Final |
| --- | ---: | ---: |
| A4 pages | 9 | 9 |
| TeXcount text words | 4,713 | 4,624 |
| TeXcount text words in §3 | 1,396 | 1,297 |
| Inline formulas | 823 | 821 |
| Displays | 25 | 26 |

Source SHA-256 `174fc60ac6b96b079f44e4208a345ae33d1839ada43c2d52075611354fd8eace`

PDF SHA-256 `3a7443588ee0b326b2a926df06d6d96659e2490da81bee4ff25963ed8b2899f0`

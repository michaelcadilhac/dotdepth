# Paperman XII · One request and the grouped proof

[Brief](brief.md) · [Source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Diff](paperman-xii.diff) · [Writing guide](../../ONE-TO-MANY.md) · [Baseline](baseline/) · [Earlier scientific record](../cuts/science.md)

## Changes and scientific check

The writer changed only the opening of §3 and the introduction of the equations and groups. When $S$ is absent at the root of $U$, a merge into $U$ has its extra copy on another type. Restoring it leaves all the new labels untouched. The source remains idempotent. The enlarged premise might lose idempotence, so the justification depends on the arbitrary-premise lemma at line 162, invoked at line 198.

The first request is now $1p=m$. Coinciding intermediate targets allow an exchange of suffixes. This motivates the condition on pairs within one group. Each group initially contains one equation. Distinct groups can have equal targets. The conclusion at lines 175–180 still quantifies over arbitrary groupings, and the proof still needs a joint solution. The hypotheses, bound, inductions and applications are unchanged.

## Independent readings

All four readers examined §§1–6 including applications and assessed the [original writing note](baseline/ONE-TO-MANY.md) against the writing brief. The first round used source 598ecbb0 and PDF e53021e3. The sole subsequent change clarified the possible loss of idempotence in the opening paragraph. The profiles were instantiated directly, with no substitutions.

* The `tcs_scientist` verified the group condition, the bound, both transfers and the later uses of attainment. The scientist also checked the final paragraph and cleared the final guide at 3887c121.
* The `tcs_reviewer` found the expert-level argument recoverable. The focused referee check covered the explanation in §3 and opportunities for concise exposition throughout. The reviewer checked the revised guide and the last change at line 137.
* The `tcs_argument` reader in progression mode raised the timing of the nonidempotent-premise argument. The `tcs_writer` made that dependency explicit. The reader checked the final paragraph and closed the objection.
* The `tcs_student` read all nine rendered pages in order, then checked final pages 2–4. The student reconstructed the bound and the old merge, and illustrated how one calculation for distinct parents covers all choices of children.

The guide now concerns writing the existing proof at full length. It removes the alternative induction for requests, sequential reconstruction of branch realizations and induction on blocks. It offers representative calculations and explains which choices are shared. The additional suggestions remain outside the expert note.

## Build and scope

The `tcs_build` agent used the [project commands](../README.md#final-revision-and-build). The PDF passed qpdf and the LaTeX log had no warnings, unresolved references or box reports. Both versions have nine A4 pages. TeXcount reported 5,005 and 5,060 text words. We inspected the reflow on pages 2–9. Only page 2 changed in the final clarification. This is an expert-note revision and a writing consultation, with no full-paper assessment.

| Revision | SHA-256 |
| --- | --- |
| Initial source | `b97c0ad50714919eb7a885487c5a78306cac8e15a76cacae1855a72135240e56` |
| Final source | `ccbc45f2a4f7e69b605f54baaf4a705f8012c2346185619ca295a16bcb18a241` |
| Final PDF | `d5e1801c87b9a00cb07aaa8c59a18e982d82040362eef7d78ebc30493ce45125` |

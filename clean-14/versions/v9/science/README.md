# Scientific record for the structured note

The [project brief](../PROJECT-BRIEF.md) sets the scope. The reader at this stage is an algebraic language theorist new to this proof. The [stage criteria](../../.agents/skills/tcs-writing/references/STAGES.md) distinguish structural preservation from verification of the complete proof.

| Revision | Record | Scope |
| --- | --- | --- |
| Paperman V, `eeb8153fa80a6f4132cde05e31952d4311da4b3a` | [Baseline arguments and obligations](paperman-v-eeb8153.md) | Claims, types, proof locations, dependencies, examples and open checks in reading order. |
| Structured note v1, source SHA-256 `374c65be40013d3838d41f5e2d27e6cef3503a98f37b521050e7f6c26056a8f8` | [Preservation review](../reviews/scientist-v1.md) | Comparison with Paperman V over all ten pages. Clarifications C1–C4 open at this revision. |
| Structured note v4, source SHA-256 `d79cfbb6a351da246014e1e40e01b77619d600d5df2f480626b93c3a4ef2273e` | [Focused recheck](../reviews/scientist-v4.md) | All source changes since v1 and affected dependencies. C1–C4 resolved, successful candidates and both nonempty-product conditions retained. |
| Authorial revision v5, assessed against [frozen v4](../versions/v4/structured.tex) | [Relational morphisms and generation](relational-v5.md) | Proposed equivalences, combined deletion and induction proof, splitting, insertion, quotient alternative and affected dependencies before implementation. |
| Authorial revision v5, proposed induction and applications | [Focused independent audit](../reviews/auditor-v5.md) | Independent challenge to the proposed mathematical steps. |
| Structured note v5, source SHA-256 `868bf3be5a02058fbb9436982962bd5875865ed77cccddf48cbce2c72ad5220c` | [Implementation check](../reviews/scientist-v5.md) | Comparison with frozen v4 and the v5 arguments. Two clarifications pending in the attainment text at this revision. |
| Structured note v6, source SHA-256 `4f8359562db84b0f302d3d1fc40769b8fd307028d8ba5a155ea64e6372d8eaa4` | [Focused recheck](../reviews/scientist-v6.md) | Four local changes checked against frozen v5. Both pending clarifications resolved. |
| Authorial revision v7, assessed against [frozen v6](../versions/v6/structured.tex) | [Direct computation of the finite image](direct-v7.md) | Proposed recursion, equality of outputs and of word values, distinct tests on a middle, powers, computation, local generation and downstream dependencies before implementation. |
| Authorial revision v7, proposed direct construction | [Focused independent audit](../reviews/auditor-v7.md) | Independent mathematical assessment of the proposed changes to the computation and proof. |
| Structured note v7, source SHA-256 `8cae0b900ed9e50a85bca27e42fa3995e4a98fa953f1a41dcdeffb84f57f1853` | [Implementation check](../reviews/scientist-v7.md) | Comparison of the source and ten rendered pages against v6 and the direct construction. One correction to the scope of the powers claim and one optional clarification about the image. |
| Structured note v8, source SHA-256 `ed6a6dfb59a11283694fa69d4e0ff1c6441c6677f80aa763b7a927f8c8ad0cbe` | [Focused recheck](../reviews/scientist-v8.md) | All changes since v7 and affected dependencies. Both v7 findings resolved. Optional clarification of finite branching in the actual recursion. |
| Structured note v9, source SHA-256 `1bfceb0265564598096a68b742fec7f1dffdd93fa8f6fd93fae3156854bfd937` | [Focused recheck](../reviews/scientist-v9.md) | Three changes on pages 5, 8 and 9 checked against v8. Finite branching clarified and both attainment reminders verified. |

Preserve each entry with its own source identifier. A comparison with a later revision should identify the changed passages, their downstream effects and any outstanding checks. All mathematical claims in the baseline entry are attributed to the expert note. The independent audits for v5 and v7 cover the respective proposed changes. A full independent proof audit and external verification remain pending.

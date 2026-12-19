# Staged expansion of Paperman V

**Status.** Complete proof v27, ready for assessment after the [two additions to Example 3.8 and §4.3](reviews/complete-proof/recheck-v27.md). The [v26 archive](versions/v26/) preserves the revision implementing the author’s [writing notes](../.codex-attachments/c637d32d-177d-4943-b267-43d9612496ca/edd834dd-ae31-4fa9-aca3-b5c25c75d521/complete-writing-notes.md). [Source](complete.tex) · [PDF](complete.pdf) · [Scientific record](science/README.md) · [Review record](reviews/complete-proof/README.md). The [v23 archive](versions/v23/) preserves the preceding proof, its brief, scientific record and reviews. Stop for the author’s assessment before the full-paper stage.

The author accepted the [v13 structured note](structured.tex), [its PDF](structured.pdf) and the [independent audit findings](reviews/audit-v13/README.md). The [archive of v13](versions/v13/) preserves the manuscript, brief, scientific record and reviews at that point. The [previous comparison](reviews/comparison-v9.md) records the earlier work.

The [v16 source](versions/v16/complete.tex), [PDF](versions/v16/complete.pdf), [brief](versions/v16/PROJECT-BRIEF.md) and [reviews](versions/v16/reviews/complete-proof/README.md) preserve the preceding complete proof. The [plan for the two power statements](reviews/complete-proof/plan-v17.md) continues that stage. The [plan for the product proof](reviews/complete-proof/plan-v19.md) revises only §3.4 of the [v18 manuscript](versions/v18/complete.pdf). The [architect’s preferred order](reviews/complete-proof/architect-sections-v21.md) was adopted in v23. Version 26 strengthened the neighborhood statement and simplified regular substitution. Example 3.8 now shows why an exact preimage can fail to be recognizable. Section 4.3 uses the same example to motivate finite precision.

## Authorial conventions

A lattice of languages contains \(\varnothing,A^*\) and is closed under finite unions and intersections. Quotienting requires closure under both left and right quotients by words. The polynomial closure of a quotienting lattice of regular languages is again such a lattice and is closed under marked and ordinary concatenation. This is used both in the identification of the levels and in the factorization argument in attainment.

Use relational morphisms \(\tau\colon M\rightsquigarrow N\) between monoids with nonempty values, \(\tau(m)\tau(m')\subseteq\tau(mm')\) and \(1_N\in\tau(1_M)\). Write \(\operatorname{Im}\tau=\bigcup_{m\in M}\tau(m)\).

Keep \(D_T\colon\widehat{A^*}\rightsquigarrow K_T\) central. Define its graph by closed generation from the diagonal letter pairs and actual rooted merge outputs. Order the definition by height, then by the remaining multiplicity increases on root edges. Prove deletion by induction on the source tree. For a cut of a merge output, split the premise and project both factors. When the same idempotent premise of an actual merge at \(h\) is also available at \(v\), appending the idempotent \(h\) gives the merge output at \(vh\) with \(\pi(vh)=\pi(v)^{\omega+1}\). Use the idempotent root entry and the recording morphism.

Compute \(\operatorname{Im}D_T\) for every tree satisfying the bound. Preserve the distinction between that image, the value at a prescribed root and the realization images on input trees. Compare an idempotent premise \(p\) with an arbitrary middle \(m\). For a fixed edge, position and premise, identify exactly the possible output tuples. With flanks \(e,f\), the actual middle can be \(emf\). At level one test inseparability by \(\mathcal V\) or by \(\mathcal W_1\), in the order of the premise and middle. The tests can accept different middles. At higher levels test \((m,p)\in\operatorname{Im}D_{S'}\) on the attached tree.

For each requested tuple \(t\) with root entry \(t_0\), compute a recognizable neighborhood \(C\) with
\[
D_T^{-1}(t)\subseteq C\subseteq\mu^{-1}(\{t_0\}),\qquad
\{\pi(u)^{\omega+1}:u\in C\}=\{\pi(u)^{\omega+1}:t\in D_T(u)\}.
\]
The level-one comparison uses coverage and equality of powers. The upper inclusion supplies the finite image of every substituted factor. The higher comparison needs only the image on the attached tree. Constructing a neighborhood can also require a neighborhood for \(p\) on \(T^+\).

Use the regular trace of each recursive neighborhood directly in substitution. For each symbol \(g\) keep every contribution. Letters have its root entry as their finite image. Merges retain the root entry of the premise, which determines the image of every word in its trace by induction. Coordinatewise multiplication and clopenness give the upper inclusion, also for the unit. Allow empty factors. Recover a root for each merge output whose base image equals the \((\omega+1)\)-power of the factor's image.

For \(w=w_1\cdots w_d\) and the product \(v=v_1\cdots v_d\) of the recovered roots, deletion and the root entry of each contribution give \(\mu(v_j)=\mu(w_j)\). Apply the recording lemma to get \(\pi(v^\omega)=\pi(w^\omega)\). With \(w^\omega\) fixed on the left, change \(v_j\) to \(w_j\) from left to right. For \(w=xay\) with \(a=w_j\) a merge factor, shift \(xa\) past the idempotent power of \(w\) and use right absorption of \(\pi(a^\omega)\) by \(\pi((yxa)^\omega)\). The suffix \(y\) is from the original word. Multiply the equality of prefix images on the right by \(\pi(v_{j+1}\cdots v_d)\). Keep this calculation in the proof of regular substitution. Use compactness of the set of genuine powers for the closure step.

Distinguish semantic recursion, termination of the computation, and induction in the proof of attainment. The latter uses the semantic relations alone. For varying bases keep the effective data explicit. With the exact idempotent count and base separation, enumerate surjections onto monoids with that count and test the point preimages. See the [scientific record](science/README.md) for the argument under the current conventions and the earlier versions it supersedes.

Keep separation as the main result. The remark after the one-edge proof derives covering with a common root and one separate edge per forbidden language. Keep the recording lemma in §1 and introduce the reason for preserving powers where the neighborhood lemma is stated. In §4 preserve the order of the first split, the forward shortcut condition and the multiplicity bound. Explain exclusions throughout the quotient class before the definition of goodness, and distinguish \(r=n\) from \(r>n\) in the limit argument.

## Section 3

For common witnesses, first identify what the generated tuples represent on input trees. Give Attainment, its consequence for input trees and the example with two positions together. State the computation of the image and the recognizable neighborhood result in §3.1. Both tasks use the same recursive comparison of merge outputs. Give the image part of their joint induction in §3.3 and close both parts after the substitution in §3.4. Keep the strict-inclusion example beside that construction. Conclude §3 by recovering the realization images for the original input morphism. The independent proof of the reverse inclusion in Attainment belongs in §4.

## Mathematical objective

Develop *Separation in concatenation hierarchies over bases of finite idempotent index* into a full paper. Preserve the transfer theorem, the uniformity statement and the applications in Paperman V. The accepted authorial conventions above govern the construction and proof.

For a fixed finite alphabet and a quotienting Boolean algebra of regular languages whose profinite quotient has finitely many idempotents, the theorem transfers decidability of separation from the base to all positive half-levels, uniformly in the level. Decidable separation at the first positive half-level also suffices. Preserve the distinction between this result and uniformity when the alphabet and base vary. Section 5 specifies the additional effective data. Keep the scope of each application explicit.

The manuscript credits Thomas Place’s trees and the earlier compatible sets of chains of Place and Zeitoun. For the future introduction retain the [substantive comparison and its compactness argument](science/place-introduction-v24.md), including the LICS 2015 conference citation. The [publication record](reviews/complete-proof/sources-v24.md) identifies the editions and pinpoint references for the bibliography.

## Sources and boundaries

- The accepted mathematical baseline is [the source](../clean-13/paperman-uniformity.tex) and [its eight-page PDF](../clean-13/paperman-uniformity.pdf) at [commit eeb8153](https://github.com/michaelcadilhac/dotdepth/commit/eeb8153fa80a6f4132cde05e31952d4311da4b3a). Use the source for statements and notation and the PDF for the reading order. Acceptance fixes the starting point. Each expanded argument still requires verification.
- Preserve the baseline, earlier drafts and PDFs, annotations, bibliography sources and research records. Use the accepted structured note for voice and notation. Only the scientist may consult an earlier argument to recover a specific missing justification. Record the reason and check its applicability against Paperman V. Never consult the arXiv version of the flawed manuscript. Keep the history of the search outside the manuscript.
- Put future authorized sources, rendered versions, build products and review records under this directory. Give each stage a distinct source and PDF. Build the new source explicitly with LaTeX and latexmk. Leave all earlier versions untouched. No submission format or page limit has been selected.

## Stage and workflow

The complete proof is for a researcher in algebraic language theory who knows the usual prerequisites and is new to this proof. It supplies the five arguments left as sketches in v13, the intervening deductions and the exact conditions for the imported results. The [scientific addendum to v13](science/audit-v13.md) and the [complete-proof check](reviews/complete-proof/README.md) identify the corresponding justifications. Stop for the author's assessment. A full-paper introduction, broader background, related work and conclusion remain deferred.

Use the installed tcs-writer framework as the sole guide for structure and editing.

- Follow [tcs-writing](../.agents/skills/tcs-writing/SKILL.md), its [stage criteria](../.agents/skills/tcs-writing/references/STAGES.md), [writing standards](../.agents/skills/tcs-writing/references/WRITER.md), [scientific continuity procedure](../.agents/skills/tcs-writing/references/SCIENTIST.md) and [installed research profiles](../.codex/agents/).
- Use [mathematical-structure](../.agents/skills/mathematical-structure/SKILL.md) with the [architect](../.agents/skills/mathematical-structure/references/ARCHITECT.md) and [simplifier](../.agents/skills/mathematical-structure/references/SIMPLIFICATION.md) briefs.
- Apply the [student scope rule](../.agents/skills/tcs-writing/references/STUDENT.md#choose-the-scope-of-the-reading), [adversarial review](../.agents/skills/tcs-writing/references/REVIEWER.md), [independent narrative readings](../.agents/skills/paper-narrative-review/SKILL.md), [language review](../.agents/skills/tcs-writing/references/LANGUAGE_EDITOR.md) and [typesetting workflow](../.agents/skills/mathematical-typesetting/SKILL.md) under the conditions in the framework.

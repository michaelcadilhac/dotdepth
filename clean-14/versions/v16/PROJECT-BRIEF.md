# Staged expansion of Paperman V

**Status.** Complete proof, v16, ready for the author's assessment. [Source](complete.tex) · [PDF](complete.pdf) · [Scientific record](science/README.md) · [Review record](reviews/complete-proof/README.md). Stop before the full-paper stage.

The author accepted the [v13 structured note](structured.tex), [its PDF](structured.pdf) and the [independent audit findings](reviews/audit-v13/README.md). The [archive of v13](versions/v13/) preserves the manuscript, brief, scientific record and reviews at that point. The [previous comparison](reviews/comparison-v9.md) records the earlier work.

## Authorial conventions

A lattice of languages contains \(\varnothing,A^*\) and is closed under finite unions and intersections. Quotienting requires closure under both left and right quotients by words. The polynomial closure of a quotienting lattice of regular languages is again such a lattice and is closed under marked and ordinary concatenation. This is used both in the identification of the levels and in the factorization argument in attainment.

Use relational morphisms \(\tau\colon M\rightsquigarrow N\) between monoids with nonempty values, \(\tau(m)\tau(m')\subseteq\tau(mm')\) and \(1_N\in\tau(1_M)\). Write \(\operatorname{Im}\tau=\bigcup_{m\in M}\tau(m)\).

Keep \(D_T\colon\widehat{A^*}\rightsquigarrow K_T\) central. Define its graph by closed generation from the diagonal letter pairs and actual rooted merge outputs. Order the definition by height, then by the remaining multiplicity increases on root edges. Prove deletion by induction on the source tree. For a cut of a merge output, split the premise and project both factors. When the same idempotent premise of an actual merge at \(h\) is also available at \(v\), appending the idempotent \(h\) gives the merge output at \(vh\) and preserves the base \((\omega+1)\)-powers in all two-sided contexts. Keep both rotations.

Compute \(\operatorname{Im}D_T\) for every tree satisfying the bound. Preserve the distinction between that image, the value at a prescribed root and the realization images on input trees. Compare an idempotent premise \(p\) with an arbitrary middle \(m\). For a fixed edge, position and premise, identify exactly the possible output tuples. With flanks \(e,f\), the actual middle can be \(emf\). At level one test inseparability by \(\mathcal V\) or by \(\mathcal W_1\), in the order of the premise and middle. The tests can accept different middles. At higher levels test \((m,p)\in\operatorname{Im}D_{S'}\) on the attached tree.

For the level-one comparison use a recognizable neighborhood of the preimage of a requested tuple. Require inclusion of the whole preimage and one genuine supporting root for each member of the neighborhood, valid for every pair of contexts. Use regular substitution on words, retaining all contributing premises for each symbol. Allow the empty product and empty word substitutions. Use ordinary finite submonoid generation for the image. The higher comparison needs only the image on the attached tree. Constructing a neighborhood can also require a neighborhood for \(p\) on \(T^+\).

Distinguish semantic recursion, termination of the computation, and induction in the proof of attainment. The latter uses the semantic relations alone. For varying bases keep the effective data explicit. With the exact idempotent count and base separation, enumerate surjections onto monoids with that count and test the point preimages. See the [scientific justifications](science/single-v10.md) and the [verification of the complete proof](science/complete-v14.md).

## Mathematical objective

Develop *Separation in concatenation hierarchies over bases of finite idempotent index* into a full paper. Preserve the transfer theorem, the uniformity statement and the applications in Paperman V. The accepted authorial conventions above govern the construction and proof.

For a fixed finite alphabet and a quotienting Boolean algebra of regular languages whose profinite quotient has finitely many idempotents, the theorem transfers decidability of separation from the base to all positive half-levels, uniformly in the level. Decidable separation at the first positive half-level also suffices. Preserve the distinction between this result and uniformity when the alphabet and base vary. Section 5 specifies the additional effective data. Keep the scope of each application explicit.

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

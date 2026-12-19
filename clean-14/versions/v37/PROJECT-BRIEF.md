# Staged expansion of Paperman V

**Status.** The author requested a sequence-based revision of the full paper. The [v36 archive](versions/v36/) preserves the source, PDF, brief and records preceding this change. The [scientific justification](science/sequences-v37.md) and [review of v36](reviews/full-paper/recheck-v36.md) give its starting point. The [v32 archive](versions/v32/) preserves its source, PDF, brief, scientific record and reviews. The [revision plan](reviews/full-paper/plan-v33.md) records the scope. The author accepted the [complete proof v27](complete.pdf) and [source](complete.tex). The [v27 archive](versions/v27/) preserves both and the entire brief, scientific and review records at acceptance. The [full-paper plan](reviews/full-paper/plan-v28.md) records the original scope. The [v27 review](reviews/complete-proof/README.md) concerns the complete proof.

The author accepted the [v13 structured note](structured.tex), [its PDF](structured.pdf) and the [independent audit findings](reviews/audit-v13/README.md). The [archive of v13](versions/v13/) preserves the manuscript, brief, scientific record and reviews at that point. The [previous comparison](reviews/comparison-v9.md) records the earlier work.

The [v16 source](versions/v16/complete.tex), [PDF](versions/v16/complete.pdf), [brief](versions/v16/PROJECT-BRIEF.md) and [reviews](versions/v16/reviews/complete-proof/README.md) preserve the preceding complete proof. The [plan for the two power statements](reviews/complete-proof/plan-v17.md) continues that stage. The [plan for the product proof](reviews/complete-proof/plan-v19.md) revises only §3.4 of the [v18 manuscript](versions/v18/complete.pdf). The [architect’s preferred order](reviews/complete-proof/architect-sections-v21.md) was adopted in v23. Version 26 strengthened the statement about the recognizable superset and simplified regular substitution. Example 3.8 now shows why an exact preimage can fail to be recognizable. Section 4.3 uses the same example to motivate finite precision.

## Presentation of the full paper

The author chose [the earlier presentation](../src/main.tex) as a sample of the authors' voice for the general TCS audience. Use it for exposition only. Let the reader solve one example in words, logic and marked products. Pose the difficulty before introducing the object that resolves it. Preserve the current transfer theorem, mathematical development and precise historical scope.

The abstract reports the decision problems, main results and applications. Omit the machinery of the proof, including profinite words. Introduce the problem and conventions in the introduction independently of the abstract. Give the complete mathematical vocabulary and hypotheses again from Preliminaries onward, so the body can be read independently of both. Keep run-in paragraph headings in Preliminaries, use subsections for distinct mathematical tasks and give substantive arguments explicit statements and proofs. Short transitions, local setup and explanations of choices belong in prose.

## Standing prerequisite for all versions

The authors require a development by sequences and finite tests. Use [the repository convention](../AGENTS.md) and the presentation of convergence around [line 424 of the voice sample](../src/main.tex#L424) for this purpose. Do not assume a background in topology or introduce general topological vocabulary such as open or clopen sets, open covers, Hausdorff spaces, metrics and compactness. Supply the actual finite-monoid or sequence argument at each use, including simultaneous choices of witnesses, cuts, limits of products and effective inputs.

Start from eventual stabilization under each finite morphism. A profinite word may be represented by its finite coordinates. Define continuity by preservation of limits, closure by limits of sequences, and recognizability by finite monoids. Justify simultaneous extraction of convergent subsequences. Distinguish an existence proof using a countable list of regular tests from the effective inputs to an algorithm. Keep the abstract free of profinite machinery. This preference applies in subsequent sessions and manuscript versions.

## Authorial conventions

A lattice of languages contains \(\varnothing,A^*\) and is closed under finite unions and intersections. Quotienting requires closure under both left and right quotients by words. The polynomial closure of a quotienting lattice of regular languages is again such a lattice and is closed under marked and ordinary concatenation. This is used both in the identification of the levels and in the factorization argument in attainment.

Use relational morphisms \(\tau\colon M\rightsquigarrow N\) between monoids with nonempty values, \(\tau(m)\tau(m')\subseteq\tau(mm')\) and \(1_N\in\tau(1_M)\). Write \(\operatorname{Im}\tau=\bigcup_{m\in M}\tau(m)\).

Keep \(D_T\colon\widehat{A^*}\rightsquigarrow K_T\) central. Define its graph as the smallest submonoid stable under limits containing the diagonal letter pairs and actual rooted merge outputs. Order the definition by height, then by the remaining multiplicity increases on root edges. Prove deletion by induction on the source tree. For a cut of a merge output, split the premise and project both factors. When the same idempotent premise of an actual merge at \(h\) is also available at \(v\), appending the idempotent \(h\) gives the merge output at \(vh\) with \(\pi(vh)=\pi(v)^{\omega+1}\). Use the idempotent root entry and the recording morphism.

Compute \(\operatorname{Im}D_T\) for every tree satisfying the bound. Preserve the distinction between that image, the value at a prescribed root and the realization images on input trees. Compare an idempotent premise \(p\) with an arbitrary middle \(m\). For a fixed edge, position and premise, identify exactly the possible output tuples. With flanks \(e,f\), the actual middle can be \(emf\). At level one test inseparability by \(\mathcal V\) or by \(\mathcal W_1\), in the order of the premise and middle. The tests can accept different middles. At higher levels test \((m,p)\in\operatorname{Im}D_{S'}\) on the attached tree.

For each requested tuple \(t\) with root entry \(t_0\), compute a recognizable superset \(C\) with
\[
D_T^{-1}(t)\subseteq C\subseteq\mu^{-1}(\{t_0\}),\qquad
\{\pi(u)^{\omega+1}:u\in C\}=\{\pi(u)^{\omega+1}:t\in D_T(u)\}.
\]
The level-one comparison uses coverage and equality of powers. The upper inclusion supplies the finite image of every substituted factor. The higher comparison needs only the image on the attached tree. Constructing the set for \(t\) can also require a recognizable superset for \(p\) on \(T^+\).

Use the regular trace of each recursively constructed superset directly in substitution. For each symbol \(g\) keep every contribution. Letters have its root entry as their finite image. Merges retain the root entry of the premise, which determines the image of every word in its trace by induction. Coordinatewise multiplication and eventual agreement under the finite morphism give the upper inclusion, also for the unit. Allow empty factors. Recover a root for each merge output whose base image equals the \((\omega+1)\)-power of the factor's image.

For \(w=w_1\cdots w_d\) and the product \(v=v_1\cdots v_d\) of the recovered roots, deletion and the root entry of each contribution give \(\mu(v_j)=\mu(w_j)\). Apply the recording lemma to get \(\pi(v^\omega)=\pi(w^\omega)\). With \(w^\omega\) fixed on the left, change \(v_j\) to \(w_j\) from left to right. For \(w=xay\) with \(a=w_j\) a merge factor, shift \(xa\) past the idempotent power of \(w\) and use right absorption of \(\pi(a^\omega)\) by \(\pi((yxa)^\omega)\). The suffix \(y\) is from the original word. Multiply the equality of prefix images on the right by \(\pi(v_{j+1}\cdots v_d)\). Keep this calculation in the proof of regular substitution. For a sequence from the substituted language converging to \(u\), choose genuine roots with matching powers. Extract a convergent subsequence of these roots. Stability of the graph under limits and continuity of the power give a genuine root with the required power for \(u\).

Distinguish semantic recursion, termination of the computation, and induction in the proof of attainment. The latter uses the semantic relations alone. For varying bases keep the effective data explicit. With the exact idempotent count and base separation, enumerate surjections onto monoids with that count and test the point preimages. See the [scientific record](science/README.md) for the argument under the current conventions and the earlier versions it supersedes.

Keep separation as the main result. The corollary after the one-edge proof derives covering with a common root and one separate edge per forbidden language. Keep the recording lemma in §1 and introduce the reason for preserving powers in the lemma about the recognizable superset. In §4 preserve the order of the first split, the forward shortcut condition and the multiplicity bound. Explain exclusions throughout the quotient class before the definition of goodness, and distinguish \(r=n\) from \(r>n\) in the limit argument.

Use finite tests in the proof of attainment. For each class of a finer quotient meeting a specified set stable under limits, one root in that set must agree with the class on the original quotient and supply all required inclusions. The root may lie outside the finer class. Apply this argument first to the prescribed root, then to the pieces of a set of factors and to all idempotents. These choices are existential. The algorithm does not compute the quotients used for attainment.

## Section 3

For common witnesses, first identify what the generated tuples represent on input trees. Give Attainment, its consequence for input trees and the example with two positions together. State the computation of the image and the result on recognizable supersets in §3.1. Both tasks use the same recursive comparison of merge outputs. Give the image part of their joint induction in §3.3 and close both parts after the substitution in §3.4. Keep the strict-inclusion example beside that construction. Conclude §3 by recovering the realization images for the original input morphism. The independent proof of the reverse inclusion in Attainment belongs in §4.

## Mathematical objective

Develop *Separation in concatenation hierarchies over bases of finite idempotent index* into a full paper. Preserve the transfer theorem, the uniformity statement and the applications in Paperman V. The accepted authorial conventions above govern the construction and proof.

For a fixed finite alphabet and a quotienting Boolean algebra of regular languages whose profinite quotient has finitely many idempotents, the theorem transfers decidability of separation from the base to all positive half-levels, uniformly in the level. Decidable separation at the first positive half-level also suffices. Preserve the distinction between this result and uniformity when the alphabet and base vary. Section 5 specifies the additional effective data. Keep the scope of each application explicit.

The manuscript credits Thomas Place’s trees and the earlier compatible sets of chains of Place and Zeitoun. The [prepared comparison](science/place-introduction-v24.md) informs the introduction. Section 1 justifies the simultaneous extraction of word assignments after defining finite tests and realizations. The [source checks](reviews/full-paper/sources-v28.md) and [rank conventions](reviews/full-paper/ranks-v29.md) document the historical claims. The [publication record](reviews/complete-proof/sources-v24.md) identifies the editions and pinpoint references for the bibliography.

## Sources and boundaries

- The accepted mathematical baseline is [the source](../clean-13/paperman-uniformity.tex) and [its eight-page PDF](../clean-13/paperman-uniformity.pdf) at [commit eeb8153](https://github.com/michaelcadilhac/dotdepth/commit/eeb8153fa80a6f4132cde05e31952d4311da4b3a). Use the source for statements and notation and the PDF for the reading order. Acceptance fixes the starting point. Each expanded argument still requires verification.
- Preserve the baseline, earlier drafts and PDFs, annotations, bibliography sources and research records. Use the accepted structured note for voice and notation. Only the scientist may consult an earlier argument to recover a specific missing justification. Record the reason and check its applicability against Paperman V. Never consult the arXiv version of the flawed manuscript. Keep the history of the search outside the manuscript.
- Put future authorized sources, rendered versions, build products and review records under this directory. Give each stage a distinct source and PDF. Build the new source explicitly with LaTeX and latexmk. Leave all earlier versions untouched. No submission format or page limit has been selected.

## Stage and workflow

Use the full-paper audience of the installed framework. Assume a first-year theoretical computer science doctoral student oriented toward ICALP Track B with standard undergraduate foundations in discrete mathematics, algorithms, automata and formal languages, computability, reductions, elementary complexity and logic. Explain the specialist algebra needed here. Assume no prior knowledge of topology. Preserve the author's scope, notation and proof order. Keep the five fully expanded arguments and the effectiveness conditions in v27. The [scientific addendum to v13](science/audit-v13.md) and [complete-proof review](reviews/complete-proof/README.md) identify their basis.

Include an abstract, introduction with related work and a proof overview, necessary preliminaries, the complete mathematical development and a conclusion. The [scientific record](science/README.md) and [earlier review records](reviews/README.md) continue under their original versions. Stop for the author's assessment of the full paper.

Use the installed TCS-writing framework as the sole guide for structure and editing. At the author's request, omit the superseded separate narrative workflow.

- Follow [tcs-writing](../.agents/skills/tcs-writing/SKILL.md), its [stage criteria](../.agents/skills/tcs-writing/references/STAGES.md), [writing standards](../.agents/skills/tcs-writing/references/WRITER.md), [scientific continuity procedure](../.agents/skills/tcs-writing/references/SCIENTIST.md) and [installed research profiles](../.codex/agents/).
- Use [mathematical-structure](../.agents/skills/mathematical-structure/SKILL.md) with the [architect](../.agents/skills/mathematical-structure/references/ARCHITECT.md) and [simplifier](../.agents/skills/mathematical-structure/references/SIMPLIFICATION.md) briefs.
- Apply the [student scope rule](../.agents/skills/tcs-writing/references/STUDENT.md#choose-the-scope-of-the-reading), [adversarial review](../.agents/skills/tcs-writing/references/REVIEWER.md), [language review](../.agents/skills/tcs-writing/references/LANGUAGE_EDITOR.md) and [typesetting workflow](../.agents/skills/mathematical-typesetting/SKILL.md) under the conditions in the framework.

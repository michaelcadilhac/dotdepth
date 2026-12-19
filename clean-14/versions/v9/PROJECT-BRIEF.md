# Staged expansion of Paperman V

**Status.** Structured note, version 9. The [current source](structured.tex) and [PDF](structured.pdf) revise [version 6](versions/v6/structured.tex). Its [PDF](versions/v6/structured.pdf), [scientific record](versions/v6/science/README.md) and [reviews](versions/v6/reviews/README.md) are preserved. Stop for the author's assessment before the complete-proof stage.

## Authorial conventions

Use \(\tau\colon M\relto N\) for a relational morphism with nonempty values and \(\tau(m)\tau(m')\subseteq\tau(mm')\), requiring \(1_N\in\tau(1_M)\) for monoids. Write \(\operatorname{Im}\tau=\bigcup_{m\in M}\tau(m)\).

Present \(D_T\) as a relational morphism with closed graph. The computational objective is its finite image \(\operatorname{Im}D_T\). Keep values at a prescribed profinite root distinct from this image. Each recursive call computes a finite description of \(B_T\) on words using subsets of \(K_T\). Give effective recognizing morphisms for the level-one languages, the continuous extension to profinite words and a direct calculation of the image.

For each eligible edge compare an idempotent premise \(p\in K_{T^+}\) with an arbitrary middle \(m\in K_S\). The comparison serves every position on that edge. For fixed edge, position and premise, identify the set of resulting tuples with the set of actual merge outputs. With flanks \(e,f\), the middle \(emf\) can give the required output even when \(m\) is unavailable at the chosen root. Test preservation of the root entry separately at each multiplication.

Induct on the terminating recursive calls. Use correctness for the smaller calls to justify the comparisons, then prove the relational morphism property, \(D_T\subseteq B_T\) and equality of the possible base powers for each tuple. Deduce \(\operatorname{Im}D_T=\operatorname{Im}B_T\) by nonemptiness. Use closed generation locally in attainment after the factorization forest argument. See the [scientific record](science/direct-v7.md) and [review index](reviews/README.md).

## Mathematical objective

Develop *Separation in concatenation hierarchies over bases of finite idempotent index* into a full paper. Preserve the transfer theorem, the algorithm and its proof, the uniformity statement and the applications in Paperman V.

For a fixed finite alphabet and a quotienting Boolean algebra of regular languages whose profinite quotient has finitely many idempotents, the theorem transfers decidability of separation from the base to all positive half-levels, uniformly in the level. Decidable separation at the first positive half-level also suffices. Preserve the distinction between this result and uniformity when the alphabet and base vary. Section 5 specifies the additional effective data. Keep the scope of each application explicit.

## Sources and boundaries

- The accepted mathematical baseline is [the source](../clean-13/paperman-uniformity.tex) and [its eight-page PDF](../clean-13/paperman-uniformity.pdf) at [commit eeb8153](https://github.com/michaelcadilhac/dotdepth/commit/eeb8153fa80a6f4132cde05e31952d4311da4b3a). Use the source for statements and notation and the PDF for the reading order. Acceptance fixes the starting point. Each expanded argument still requires verification.
- Follow the [architect brief](../.agents/skills/mathematical-structure/references/ARCHITECT.md) to expose the proof structure and the [simplifier brief](../.agents/skills/mathematical-structure/references/SIMPLIFICATION.md) to assess mathematical economy.
- Preserve the baseline, earlier drafts and PDFs, annotations, bibliography sources and research records. Use version 6 for voice and notation. Only the scientist may consult an earlier argument to recover a specific missing justification. Record the reason and check its applicability against Paperman V. Never consult the arXiv version of the flawed manuscript. Keep the history of the search outside the manuscript.
- Put future authorized sources, rendered versions, build products and review records under this directory. Give each stage a distinct source and PDF. Build the new source explicitly with LaTeX and latexmk. Leave all earlier versions untouched. No submission format or page limit has been selected.

## Stages and stopping points

Use the installed tcs-writer framework as the sole guide to structure and editing. Follow its [writing workflow](../.agents/skills/tcs-writing/SKILL.md), [stage criteria](../.agents/skills/tcs-writing/references/STAGES.md) and [research profiles](../.codex/agents/).

1. **Expert note.** Paperman V is complete as the baseline. Preserve it verbatim.
2. **Structured note.** Write for an algebraic language theorist new to this proof. Preserve the mathematical order and notation wherever possible. Use theorem, lemma, proof and remark environments to expose dependencies. Distinguish definitions, examples and corollaries where useful. Mark sketches and missing justifications. Defer background, historical context and introductory expansion. Stop for structural review.
3. **Complete proof.** Supply the deferred arguments for a researcher in the field. Verify both directions of equivalences, all cases, termination, examples and external results against their precise hypotheses. Resolve substantive gaps before calling the proof complete.
4. **Full paper.** Write for a first-year TCS doctoral student with undergraduate foundations in automata, languages, logic, algorithms and discrete mathematics. Introduce specialist prerequisites as needed. Develop the motivation, overview, examples, related work and applications around the verified proof. Keep the transfer result central.

## Scientific review

- Have an independent architect reconstruct the route from headings, definitions, statements, dependencies and central ideas before reading the proofs. Use the [structural review](../.agents/skills/mathematical-structure/SKILL.md) to compare that account with the actual argument. Justify any new concept or change of order.
- The scientist maintains a versioned record of claims, hypotheses, full justifications, sources and unresolved issues. For a pivotal claim, give an independent auditor the definitions and exact statement first. Ask for a proof attempt or counterexample before revealing the proposed proof. Record the first unsupported implication and recheck all affected claims.
- Check shared witnesses, the distinction between input trees and recursive trees, and the passage from tuples at a prescribed profinite root to finite computable sets. Check precisely what level-one insertion preserves, the recursive comparison, termination, the multiplicity bound and simultaneous attainment through limits. Track where finite idempotent index and each separation procedure enter. Never infer effectiveness from existence alone.
- Keep one writer responsible for changes. Compare each revision with its predecessor for changes in mathematical content, exposition and length separately. Record which revision each reader examined. Retain unresolved objections until addressed in the text and checked again.

## Exposition and final review

Use a developmental student to compare explanations. Obtain independent [argument and precision readings](../.agents/skills/paper-narrative-review/SKILL.md) of the full draft before comparing findings. The [language editor](../.agents/skills/tcs-writing/references/LANGUAGE_EDITOR.md) checks the revised text before typesetting. Prefer direct mathematical reasons, established terminology and “preimage” for the inverse image of a point under a recognizing morphism. Distinguish words from profinite words. Keep standard technical names and quotations intact.

For final acceptance require scientific verification, an adversarial review and an independent student reading under the [scope rule](../.agents/skills/tcs-writing/references/STUDENT.md#choose-the-scope-of-the-reading). Give the fresh student only the reading instructions, stage, audience, prerequisites and identified manuscript. Withhold this brief, earlier drafts and private explanations. Use focused checks for minor edits and a fresh reading after substantive changes. Verify the final rendering and references. Use the [typesetting workflow](../.agents/skills/mathematical-typesetting/SKILL.md) for a requested layout review.

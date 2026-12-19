# Staged expansion of Paperman V

**Status.** Structured note. The [preceding source](versions/v4/structured.tex) and [PDF](versions/v4/structured.pdf) are preserved. The author requested a revision of [structured.tex](structured.tex) within this stage. Stop before the complete-proof stage.

## Authorial conventions

In the authorial revision requested on 17 December 2026, the author chose the terminology and arrow for relational morphisms in lines 385–391 of the old draft. Use \(\tau\colon M\relto N\) with nonempty values and \(\tau(m)\tau(m')\subseteq\tau(mm')\), requiring \(1_N\in\tau(1_M)\) for monoids. Write \(\operatorname{Im}\tau=\bigcup_{m\in M}\tau(m)\).

Present \(D_T\) as a relational morphism with closed graph. The computational objective is its finite image \(\operatorname{Im}D_T\). Keep values at a prescribed profinite root distinct from this image. Retain \(edf=d\) in the exact test for the proposed output entry. Follow [CHARLES.md](../CHARLES.md) in judging simplifications by the mathematical work they remove.

## Mathematical objective

Develop *Separation in concatenation hierarchies over bases of finite idempotent index* into a full paper. Preserve the transfer theorem, the algorithm and its proof, the uniformity statement and the applications in Paperman V.

For a fixed finite alphabet and a quotienting Boolean algebra of regular languages whose profinite quotient has finitely many idempotents, the theorem transfers decidability of separation from the base to all positive half-levels, uniformly in the level. Decidable separation at the first positive half-level also suffices. Preserve the distinction between this result and uniformity when the alphabet and base vary. Section 5 specifies the additional effective data. Keep the scope of each application explicit.

## Sources and boundaries

- The accepted mathematical baseline is [the source](../clean-13/paperman-uniformity.tex) and [its eight-page PDF](../clean-13/paperman-uniformity.pdf) at [commit eeb8153](https://github.com/michaelcadilhac/dotdepth/commit/eeb8153fa80a6f4132cde05e31952d4311da4b3a). Use the source for statements and notation and the PDF for the reading order. Acceptance fixes the starting point. Each expanded argument still requires verification.
- Follow the [architect brief](../.agents/skills/mathematical-structure/references/ARCHITECT.md) to expose the proof structure and the [simplifier brief](../.agents/skills/mathematical-structure/references/SIMPLIFICATION.md) to assess mathematical economy.
- Use [the old draft](../src/main.tex) for the authors' voice and compatible notation only. Its proof is flawed. Do not consult its arXiv version.
- Protect the baseline, earlier drafts and PDFs, annotations, bibliography sources and [research records](../proof-search/). Earlier approaches may help recover a justification. Check it against Paperman V before use. Keep the history of the search outside the manuscript.
- Put future authorized sources, rendered versions, build products and review records under this directory. Give each stage a distinct source and PDF. Build the new source explicitly with LaTeX and latexmk. Leave all earlier versions untouched. No submission format or page limit has been selected.

## Stages and stopping points

Use the installed [writing workflow](../.agents/skills/tcs-writing/SKILL.md) and [stage criteria](../.agents/skills/tcs-writing/references/STAGES.md). The collection and [research profiles](../.codex/agents/) come from [tcs-writer revision 4f7cd58](https://github.com/michaelcadilhac/tcs-writer/commit/4f7cd5865f47b5ad78ac53250e7cacfc260905c7).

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

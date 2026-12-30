# Paperman XII · Linear multiplicities and growth under insertion

[Source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Frozen source](baseline.tex) · [Frozen PDF](baseline.pdf) · [Scientific record](science.md) · [Inventory](inventory.md) · [Review](README.md)

## Scope

The author approved the grouped linear argument and requested a separate lemma on growth under insertion. Revise the per-shape bound in §2 and the corresponding part of §3 only. Use the expert-note guidance of TCS-writer at `32a693f`. Preserve the layout, density, six sections, theorem scope and algorithmic interfaces. The source at SHA-256 `48c7b757c80c625042303792d8fc011a38ac4b350c9dc44081c90867ebd2c936` is the previous manuscript. Keep prior notes and records intact. Use the [project conventions](../../../AGENTS.md) and the [voice guide](../../../clean-14/PROJECT-BRIEF.md#voice-of-the-paper), with [the author sample](../../../src/main-flawed.tex) for style only.

The intended reader is a specialist in algebraic language theory familiar with finite monoids, polynomial closure, separation, classical Simon and profinite arguments by sequences of finite observations, encountering this proof for the first time. Reuse the [notation](../modular/notation.md), [definitions](../modular/definitions.md) and [updated conventions](../failure/inventory.md) except as superseded here. The [prior scientific record](../failure/science.md) supplies unchanged arguments.

## Decisions

Retain the profinite forest theorem, Equal ends, Repeated ends and the graph generator lemma. Give the repeated end a prescribed number of pieces by grouping long products. Introduce setwise factors before their first use in Growth under insertion, and apply this result in Failure of attachment. Keep the distinction between setwise products and Cartesian list powers. Use the direct expression for labellings generated above a profinite word throughout the application. Keep one finite projection, one late term for all columns, and one merge for each column. The two failure cases each add one child. The condition on a setwise factor is additive. Recompute all generation caps using twice the number of labellings of the shape. The original upper bound on the number of reduced copies is unchanged.

## Checks

Use the previous independent proof search for the grouped proof and obtain an independent mathematical attempt before sharing the supplementary argument. Verify the written lemmas, scope of the new bound and the downstream uses. Give a fresh student the entire rendered note first. Request independent comparisons of the revised proof with [variant C](comparison-c.tex), [the prior manuscript](baseline.tex) and [variant B](comparison-b.tex). Keep verdicts separate until the first reports arrive. Record checks and resolutions here. Return the compiled manuscript and a unified diff against the frozen baseline.

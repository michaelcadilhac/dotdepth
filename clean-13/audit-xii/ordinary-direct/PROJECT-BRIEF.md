# Paperman XII · Direct recursion for ordinary trees

Expert-note revision of [the frozen TeX](baseline/paperman-xii.tex) (337d3082) and [PDF](baseline/paperman-xii.pdf) (8e7e47bc). Integrate the [verified direct argument](../ordinary-recursion/ordinary.md) with the [agreed priorities](../ordinary-recursion/README.md). Leave the optional corollary separate. Revise only §§6–8 in [the live note](../../paperman-xii.tex) through the proof of Theorem 3.2. Remove the running header suffix “Tree maps” so that this term first appears in §8. Preserve the text of §§1–5, the applications in §7 and at the end of §8, both oracles, uniformity, bounds and typography.

The specialist knows algebraic automata theory, logic, separation, finite monoids, polynomial closure and classical Simon but is new to the proof. Use elementary profinite preliminaries as in the note. Follow [author conventions](../../../AGENTS.md), [voice](../../../clean-14/PROJECT-BRIEF.md#voice-of-the-paper) and src/main.tex samples for style only. Preserve expert density with clarity taking priority.

## Order

* §6 gives reduction and augmentation. Explain the possible roots using §4. Introduce the ordinary language theorem with both guarantees, its consequence and where its proof is given. Motivate reset and join by lifting. Give the complete recursive computation including the automaton before descent. State the rank decrease. Prove both directions and isolate the calculation for one ordinary branch without multiplicity assumptions. Retain the two different premise witnesses. Give the join and its generation argument the scope needed for reuse.
* §7 tests each reduced lift by nonemptiness and returns restrictions. Keep the half-level application.
* §8 introduces tree maps through traversals. Reduce the traversal under the already augmented morphism. Keep pairs, the rules for the least languages, replacements for higher comparisons and input, and direct compression. Motivate and define the additional copy where needed. State the procedure before proving it works. Verify descent using paths on the source with costs on the target even when no child is affected. Recover a whole duplicated premise per affected child and combine using the §6 calculation. Identify the generation result for the comparisons used in the existence proof. Keep the compression bound out of the computation.

Use informative headings. Separate definitions, consequences, algorithmic instructions, mathematical assertions and proofs. Keep standalone prose to motivated setup, transitions, immediate consequences and clearly identified procedures. No unresolved proof deferrals. The [earlier structural review](../section-6-review/README.md) diagnoses the baseline. Its placement of maps has been superseded.

## Records

Update [the inventory](inventory.md) from [§§1–7](../root-languages/inventory.md), the [previous §8](../premise-middle/inventory.md) and [author decisions](../projections/review/author-decisions.md). Track definitions and their uses, distinctions of notation and terminology, computed objects and proof witnesses. The [scientific record](science.md) continues [the earlier one](../premise-middle/science.md). See the [report](README.md) for readings, versions and [patch](paperman-xii.diff).

## Focused repairs after the independent readings

[The readings](round-1/reading.md) identified the need for short reminders at returns of notation and for exact scope at several statements. The earlier sections keep their mathematical arguments and order. The local exceptions to the initial text boundary are to put the available separation procedure explicitly in the hypotheses of Theorem 1.1, disambiguate set equality in cut lifting, and supply the reader's reminders for the components of the root block, the finite factorization coordinate and the set of lower-depth elements in §§4–5. At the end, give the applications a heading and spell out the number of edges of the star. These are clarifications of the existing assertions. No new dependency, prerequisite or proof strategy is authorized. Leave broader suggestions for the earlier sections in the review record.

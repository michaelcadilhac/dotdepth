# Guidelines for proof search

The aim is to discover a mathematical description that explains why the
result holds, and to keep that description visible as the proof develops.
These guidelines distill our discussion of Charles's suggestions. They are
working principles for researchers, auditors and writers.

## Begin with the object

1. **State the question before choosing a representation.** What would
   constitute a witness? Which data must be shared by several conclusions?
   Write the quantifiers. For example, given a set of images, we want one
   first word and an upper word for each image. Moving the first existential
   quantifier inside the universal one changes the problem.
2. **Look for an intrinsic characterization.** Try least or greatest
   objects, closure properties, universal properties and exact
   correspondences. Identify the ambient order, the generators and the
   closure operations. Ask whether the semantic object itself satisfies
   these laws and whether every object satisfying them contains it.
3. **Give that characterization its own statement.** A theorem identifying
   the least stable relation deserves to be visible even when a bound on
   the number of iterations proves something stronger. A reader should
   be able to explain the theorem without knowing the algorithm.

## Keep the distinctions that do mathematical work

4. **Compare the exact object with its finite approximations.** Write
   down the maps, the direction of each inclusion and the effect of
   refinement. Specify where equality holds. Equality after projection,
   equality at every word and equality on one finite quotient are three
   different claims. Check whether a finite stage exists, whether one can
   recognize it and whether one can construct it.
5. **Test every loss of information.** When replacing a family by its
   union, a word by its finite image, or a joint witness by separate
   witnesses, try to prove the reverse implication. If it fails, find
   the smallest example that isolates the failure. Keep the example next
   to the distinction it explains. State exactly which shortcut it rules
   out.
6. **Separate existence, structure, bounds and computation.** Try proving
   each statement under its own hypotheses. Mark where compactness gives
   existence, where finiteness gives a uniform bound and where an effective
   input is used. In particular, a proof that refinements eventually give
   the right answer still needs a stopping criterion.

## Earn each generalization

7. **First solve the natural instance.** Write the result for a morphism
   before replacing it by a relation. Identify the first inference or
   recursive call that leaves this setting. Introduce precisely the extra
   information needed there. If the general proof handles both cases,
   retain the ordinary statement and explain its specialization explicitly.
8. **Give each new object a job.** Exhibit two cases that it must
   distinguish, or an operation for which it is essential. Prefer the
   mathematical name of the object to a generic name for how it is stored.
   Use the same notation for the same object throughout. Distinguish
   semantic objects from instructions for constructing them.
9. **Measure simplification by what the reader must understand.** Count
   independent ideas, dependencies and changes of viewpoint. A shorter
   lemma with many unrelated parameters may be harder to use. A longer
   proof may be simpler if one invariant explains several steps. Record
   losses in scope, effectivity, bounds or construction quality explicitly.

## Before handing off a proof

Include a short account of the central objects, the exact theorem linking
them, the proof dependencies and the one place where each nonstandard
hypothesis is used. State what remains open. Keep failed attempts and the
history of the search in research notes.

Ask an independent auditor to challenge the crucial implications and
quantifiers. Ask a fresh reader to describe the objects, why they differ
and what the main theorem says **before** explaining the intended reading.
If the reader can reproduce the algorithm but cannot explain what it
constructs, revisit the structure.

## Reviewing revisions

Use a fresh student for the first reading and for substantive changes
to the mathematics or the way the proof unfolds. For minor edits, keep
the student and check the affected passages in context, including any
changed page breaks. A complete reading plus these checks can establish
acceptance. Carry the [student review rule](archive/clean-7/harness/STUDENT.md#choose-the-scope-of-the-reading)
into later drafts. It overrides the upstream writing harness on when
to restart a student review.

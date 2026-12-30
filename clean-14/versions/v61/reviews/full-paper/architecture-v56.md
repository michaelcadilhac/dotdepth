# Reading the argument across section boundaries in v56

[Review copy](../../versions/v56/paper.pdf) · [Source](../../versions/v56/paper.tex) · [Statement index](references-v56.md) · [Project rule](../../PROJECT-BRIEF.md#statements-proofs-and-section-openings)

## Independent reconstruction

The architect first received the headings, definitions, statements, main ideas and proof locations with dependencies. This reading excluded the proofs, previous assessments and the proposed changes. The architect reconstructed the route from Theorem 3.1 to comparisons on one edge, to shared witnesses for a tree, to generation at one root, and then to the computation of the union over roots. The identification for input trees and the higher recursive comparison both use Theorem 4.12. Its deferred inclusion follows from the case of a single equation in Proposition 6.3. The proof uses no result about the terminating computation.

On reading the source and PDF, the architect found that the text supplied the needed hypotheses. The changes of goal caused the difficulty. After Theorem 3.5 the first proof under §3.3 is of Theorem 3.1. The first proof under a heading about a single edge deals with an arbitrary input tree. At the end of §6 three consecutive proof endings separate the limiting argument, the transfer back to the fixed root and the application to a single equation.

## Decisions for the structural pass

- **Section 3.** Explain the reduction after Theorem 3.1. Return to Example 3.3 just before Theorem 3.5 and identify the missing triple. Locate the proof of Theorem 3.5 and mark the use of the deferred inclusion. Ask the one-edge and several-edge questions before the respective deductions. Give Place’s comparison of witnesses a separate subsection because it is independent of the covering problem.
- **Section 4.** Both the architect and the simplifier identified the direct dependence of Appending on the two flanks. Put the lemma there, keeping the two results on cuts together. Moving the cut lemmas to §6 would interrupt the explanation of the idempotent premise. Identify the direction proved at Theorem 4.12 and the direction needed for the input-tree corollary.
- **Section 5.** Announce why the bound extends the task beyond input trees and why the induction must supply two conclusions. As the simplifier suggested, present the final finite generation and substitution steps in a single proof. Keep the example with substitution. For Theorem 3.5 use the architect’s proposal to return to the original morphism at the start of §5.5, under a heading covering both the general theorem and the one-edge algorithm. Moving that proof beside Proposition 5.1 would require another switch from a new statement to the proof of an earlier theorem.
- **Section 6.** Give the question at the fixed root before the generality of the lattices. Present the need for simultaneous solutions before Proposition 6.3. The simplifier proposed deriving the reverse inclusion immediately there. The architect preferred to explain the specialization at that point and make it exactly once in the closing proof. We chose the latter so the new proposition remains the reader’s immediate goal. Put the zero-sum check at the start of the induction. At the end identify why the root still has to be recovered.

The architect recommended leaving ordinary adjacent statements and proofs alone when the purpose is already evident. All changes concern exposition and local order. The independent scientist’s [dependency check](../../science/notation-v56.md) covers the underlying argument.

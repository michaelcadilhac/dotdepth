# Review of the introduction and separation algorithms in v66

[Paper](../../versions/v66/paper.pdf) · [Source](../../versions/v66/paper.tex) · [Architecture](architecture-v66.md) · [Scientific check](../../science/algorithms-v66.md) · [Reference map and lengths](references-v66.md#length)

## Scope

The [v65 archive](../../versions/v65/) contains the baseline manuscript, project brief, science and reviews. All 229 files were checked by hash before and after the edit. The architect reconstructed the argument from a statement outline before comparing it with the proposal and proofs. The scientist verified the pseudocode against v65 before implementation. One writer integrated the changes.

Theorem 1.1 gives the transfer for fixed alphabet and base using the criterion on words. Section 4.1 gives the equivalent statement with the idempotents of the base quotient. The proof still uses one edge and the computation of common witnesses. All 41 formal statements remain. Algorithm 1 in §6.2 implements both parts of the joint induction. Algorithm 2 in §6.5 replaces the four-step list used to decide separation from automata.

## Assessments

The scientist checked the frozen version and its affected dependencies. The proposed procedures have the right effective inputs and give the required answers. No additional hypothesis is needed. The scientist recommended naming separation by the trivial base explicitly on p. 3, and defining the tree with the new edge when it first appears on p. 18.

The developmental student compared the revised §§1–2, 4.1 and 6.1–6.5 with v65 and inspected both algorithms on pp. 19 and 24. Both merit the space. The paired loop makes the common comparison for every position legible. Inputs, returns, the reversed pair and both projections are clear. The induction on both results is easier to see. The explanation accounts for the need to retain different premises without repeating the instructions. The student also asked that the introduction explain what the finite choice of languages is for, avoid introducing trees before their motivation, and specify that identical labelled child subtrees at the same vertex count only once. This matters for the finiteness of the set of trees.

The adversarial reviewer read the whole source and 37 rendered pages. The reviewer found no gap in either algorithm. Two issues in the overview required revision. The argument for a long product needed a reason why the factors were already covered by induction, and the use of a finite quotient needed to specify which trees it concerned. The choice of the same idempotent for the whole class must be justified even when that idempotent lies outside the class. In the introduction, [Place’s §IV](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=5) explains why separate comparisons can fail. [Figure 6](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6) illustrates a shared witness. We checked these locations directly.

The language editor read the changed sections against the authors’ samples. The opening question and account of convergence fit the paper. The editor requested that the overview show how to recover the root and middle and how to concatenate the contributions of all the premises. A reminder of Simon’s theorem would motivate the long products. The editor agreed on introducing the new tree at its first mention. The suggestion to use the substitution symbol in the proof was set aside to keep that variable local to the algorithm as the authors requested.

The first independent student reading was interrupted after the opening pages. The student suggested identifying the first-order alternation hierarchy explicitly in the abstract. This partial reading supplies no whole-paper verdict. A fresh independent reading was requested for the revised text.

## Layout and next revision

The algorithms fit separately on pages 19 and 24 without smaller type or narrower margins. The first precedes the termination lemma. The main build and the two builds with introductory material removed succeeded. The [reference map](references-v66.md) lists the uses of each formal statement. A page break in the statement of Lemma 6.5, the last paragraph of the conclusion and the start of Appendix A were marked for adjustment. The next revision retains the algorithms and addresses the points above.

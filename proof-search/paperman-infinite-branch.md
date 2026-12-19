# Paperman III · Termination by choosing an infinite branch

The second ending below is implemented in [Section 3.1](../clean-13/paperman-ideals.tex),
source `3ea468ad`, PDF `4ce28be9`, following source `39dfa379`.
This shortens the [earlier erasure argument](termination-by-erasure.md).
The key is to choose a putative infinite branch that never moves
directly to a child. Then each new edge or a copy of it must eventually
be traversed. This forces a move one level lower.

An independent auditor verified both endings. The student preferred
the second to the current safety proof and to tracking a marked edge
through copies. Both remove the safety predicate and lexicographic
induction. They work on a larger collection of possible calls.

The implementation was independently audited against both algorithms.
The original student approved the proof. A fresh student read all seven
pages, reconstructed the induction, then checked the final wording on
page 3. TeXcount gives 162 prose words in the termination argument
against 177 in the safety proof.

## Original trial with the other ending

For termination replace each multiplicity by the count $|K_S|-n$ of
remaining increases. Allow arbitrary nonnegative counts, including
on fresh edges. On a positive root edge allow moves to $S$, to
$T^+$ (decrement, retaining exhausted edges), or, for $k>1$, to $S'$.

Call a tree bad if it admits an infinite run. Start with a bad tree
with fewest vertices and keep all proper subtrees good. Choose an edge
allowing a bad successor. Take $T^+$ if bad, otherwise a bad $S'$,
whose children are then all good. Thus we never move directly to $S$.

Decrements alone cannot continue forever. Among moves to $S'$ choose
one on an edge of least level $k$. Its new level-$(k-1)$ edge is never
traversed, even in copies. Delete that edge and its copies with their
subtrees, skipping decrements on them. Deletion commutes with every
remaining attachment since we can keep its fresh count. Infinitely
many attachments survive, giving an infinite run from $S$, a contradiction.

## Alternative ending by induction on the maximum level

Start the preceding argument by induction on the maximum level, with
level zero immediate. Replace the last paragraph by the following.

Erase level-one edges with their subtrees and lower all surviving
levels by one, retaining their counts. An attachment on a level-two
edge becomes a move to a child. Higher attachments keep the same
fresh count. All decrements survive except those at level one, which
alone cannot continue forever. This gives an infinite run one level lower.

Finish either version with “The actual recursion is finitely branching,
so it terminates.”

## Checks

* “Smallest” means fewest vertices among trees admitting an infinite
  run at the given level ceiling. The child $S$ of a selected edge is
  a proper subtree. The children after an attachment are the children
  of $S$, together with $T^+$. The latter is terminating in exactly
  the branch in which the attachment is taken. The decrement alone
  changes no proper subtree.
* For the direct proof, mark the new edge on the selected move. Every
  later attachment on another edge copies the marked occurrences in
  the retained tree and may copy some of them into the child as well.
  Deleting all marked edges with their descendants commutes with this
  operation because fresh counts may be chosen freely. A decrement on
  a marked edge has no effect after deletion. All other decrements
  survive. The first projected tree is $S$, which is good.
* For the alternative ending leave a zero label on an exhausted edge.
  It can never be selected.
  If $k>1$, erasing commutes with decrement. At $k=2$ the added edge
  disappears, leaving precisely the projected child. At $k>2$ the
  attachment is still an attachment at the lowered level. If $k=1$
  the only possible move on this branch is a decrement, invisible
  after erasure. A tail of such moves would decrease a fixed finite
  sum at the root forever.
* Erasure changes the sizes of tuple monoids. In the auxiliary system
  we retain the integers on surviving edges. Allowing arbitrary fresh
  integers ensures that attachment projects to a legal move. This
  enlarges the call relation only for the termination proof. No uniform
  bound on the lengths in this infinitely branching system is used.
* The algorithm still makes only finitely many calls at each node.
  The proof works for the group extension too. It uses no hypothesis
  about how the finite comparisons are computed.

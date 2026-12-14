# Induction on the comparisons that remain after erasing level one

The selection lemma in [Section 4 of the Paperman note](../clean-13/paperman.tex)
can be replaced by direct induction on the dependencies of the proof.
The same induction proves termination of the
[tuple computation](tuple-attainment.md#6-consequences-for-the-finite-algorithm),
including its [group version](one-extra-reading.md#3-computing-the-hierarchy-over-a-group-base).

The reason is that **a level-two comparison becomes a call to its
child when level one is forgotten**. Comparisons at higher levels
remain comparisons. At level one itself the only work at the old root
is to decrease a finite budget.

## The proof for tuples

For termination alone forget arities everywhere. Keep one edge per
branch of positive budget, even when several become identical. A branch
of budget zero still contributes to the actual tuple, but no recursive
call can select it.

For a root edge of level $k$ to $S$, let $T^-$ be $T$ with that budget
decreased by one, removing the edge if exhausted. Allow moves to $S$
and $T^-$ and, if $k>1$, to $S$ with a fresh level-$(k-1)$ edge to
$T^-$. Allow any positive finite budget on that edge. A fresh budget
of zero is already covered by the move to $S$.

**Every finite tree terminates under these moves.** Induct on the
maximum permitted level, starting with zero. Erase level-one edges
with the subtrees below them, recursively on the surviving tree, and
lower each remaining level by one. Write $\pi T$ for the result.

We show that **if the children of $T$ terminate, then $T$ terminates**.
Induct first on $\pi T$ under the moves just proved well founded one
level lower, then on the sum of level-one budgets at the root.

* Every child left in $T^-$ already terminates. For $k=1$ the projection
  stays fixed and the sum decreases. For $k>1$ the projection makes
  a decrement. Hence $T^-$ terminates.
* The extended $S$ has as children $T^-$ and the children of $S$.
  The latter terminate because $S$ terminates and may move to any
  child. At $k=2$ the projection moves from $\pi T$ to $\pi S$.
  At $k>2$ it makes the same extension one level lower, since
  $\pi(T^-)=(\pi T)^-$ on the chosen edge. Hence the extended $S$
  terminates as well.

This proves the implication, since direct moves to children were
covered by its hypothesis. Ordinary induction from the leaves now
proves termination for every tree.

The enlarged system can branch infinitely. Well-founded induction
here requires no finite maximum run length. The actual algorithm
branches finitely and each local table calculation is finite, with
the assumed base decision procedure in the group case. The ordinary
content shortcut stops one level earlier and uses a subset of these
moves.

## Direct application to the families in the note

Read a family recursively by its chosen rules. Draw one edge of
level $i$ to $S$ for each coordinate using $S$ with at least one
chosen rule. Its budget is the number of chosen rules there.

Thus the three dependencies of a rule are strictly smaller.

* Its source $S$ is a child.
* Deleting the rule gives the decrement $P^-$.
* Extending $S$ using $P^-$ adds a single edge to $P^-$ at level
  $i-1$, with budget the number of new rules. All intervening
  coordinates have zero chosen rules.

Consequently prove $P(u)\subseteq\bigcup_{N\ge n} O_n^{(N)}$ for
all $u$ by induction on these dependencies. The argument for a
strict insertion in Section 4 then uses the induction hypothesis
directly. If the selection statement is wanted, choose any family
whose tree is minimal among those of the proposed nonempty set.
No uniqueness of a family with that tree is required. This argument
projects **dependencies only**. The rules themselves, the tuples
and their full depths remain available in the completeness proof.

## Assessment

In the tuple formulation the trees and budgets are already present.
The argument eliminates admissibility, the minimal bad family, and
the special treatment of arities at successive roots. The allowance
of arbitrary fresh budgets matters because erasure can change the
monoid determining that budget. It gives no reason to decrease the
budget $q(q-1)$ needed for attainment and gives no running-time bound.

For the existing note the cost is one extra description of how rules
depend on families. The gain is a positive induction in place of a
selection argument, with little reason to expect a shorter standalone
proof. Compared with the [earlier marking proof](clean7-products.md#termination),
the projection is fixed once per level and no copied edge has to be
traced through a run.

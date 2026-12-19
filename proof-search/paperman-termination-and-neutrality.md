# Paperman III · Shorter termination and neutral-root proofs

Search on [the six-page note](../clean-13/paperman-ideals.tex), source
`1e81787e`. Sections 1 and 2 are implemented in source `442cab8f`.
Sections 3 and 4 remain separate. A fresh student read the six-page PDF,
checked the reminder of the edge defining $S'$ on page 6, then compared
the two proofs with their predecessors. The student preferred both,
especially the induction on actual calls. An independent auditor checked
the implemented arguments.

## 1. Termination on the actual trees

This specializes the [earlier termination argument](clean6-intrinsic-search.md#occurrence-and-termination).
Keep the calls of Section 3.1. No auxiliary transition system is needed.

Fix a ceiling on the levels. Define **safe** edges in increasing order of
level. A level-$k$ edge to $S$ is safe if the algorithm terminates on $S$
with any finite family of extra safe root edges of levels $<k$, including
none. All edges respect $(*)$. Safety depends only on level and target.
For level one it just asks for termination on $S$.

**Every tree with safe root edges terminates.** Induct over all such trees
on the vector of sums of remaining root increases $|K_S|-n$ at each level,
ordered lexicographically from the highest level down.

Choose a level-$k$ root edge to $S$ with an increase left. Safety gives
termination on $S$. The root edges of $T^+$ remain safe. Even adjoining
arbitrary safe root edges of levels below $k$ to $T^+$ leaves a strictly
smaller vector than that of $T$, since the level-$k$ sum dropped. Induction
therefore gives termination on every such extension, including $T^+$ itself.
For $k>1$ this proves that the new level-$(k-1)$ edge to $T^+$ is safe.
Safety of the chosen edge now gives termination on $S'$.

Finally every edge is safe by structural induction. If all root edges of
$S$ are safe, the claim gives termination on $S$ with any additional safe
root edges, in particular the required lower-level ones.

The vector is used to prove the claim. It need not decrease from $T$ to
$S'$. The price of this proof is one predicate defined by level.

## 2. The group oracle through a finite automaton

Keep the comparison and the level-one powering argument of Section 5.
On $K_T$ read $a$ by right multiplication by $\operatorname{diag}_T(a)$.
Allow $\varepsilon$-steps multiplying on the right by **each merge output**,
including outputs also obtainable by reading letters. Write $L_t$ for the
language of paths from the unit to $t$.

For $H\in\mathcal G$ containing $\varepsilon$, choose a morphism $\gamma$
to a finite group recognizing $H$. By the generator characterization
at the start of Section 3,

$$
 \{(\gamma(u),t):t\in D_T(u)\}
     = \{(\gamma(w),t):w\in L_t\}.
$$

Indeed both finite monoids have the same generators, since the idempotent
root of every actual merge maps to the group identity. Thus $L_t$ meets
$H$ iff some root of $t$ belongs to $\overline H$. The roots of $t$ form
a compact set. Since $\mathcal G$ is Boolean and closed under finite
intersections, a neutral root exists iff $\{\varepsilon\}$ is **not**
$\mathcal G$-separable from $L_t$.

Each call returns the merge outputs and the generated monoid. For $k=1$
use the automaton on $K_S$ to select $d$ at neutral roots, and take all
$p\in U(T^+)$. For $k>1$ use $U(S')$. Keep both finite comparisons.
The morphism $\gamma$ is needed only in the proof. This avoids constructing
a quotient space of profinite roots. The stronger statement for every
$\mathcal G$-class also follows by taking all $H$ containing a chosen
profinite root in their closure.

## 3. A small further reduction in Section 4.3

Minimize the **number of merges on the distinguished edge** in a finite
derivation tree of a singleton conclusion. Start the bar argument at
any node wider than $|K_S|$. Project its whole subderivation and the
siblings as in the note. Projection never adds a merge, by the same
deletion induction. Every erased interior bar would have been replaced
by a middle before reaching the singleton. Replay therefore skips at
least one merge on this edge. This gives the contradiction directly,
without passing to a leaf. It saves little compared to the two main proposals.

## 4. Separate structural result · An explicit decreasing rank

If a measure on every recursive step is desired, the following also
handles arbitrary fresh counts and child steps as in Section 3.1.
It takes more background than the first proof.

Fix the maximum level $H$ and let $b_i(T)$ be the sum of remaining counts
on level-$i$ root edges. Put $R_{H+1}(T)=\varnothing$. For $i=H,\ldots,1$,
working from the leaves upwards at each threshold, put

$$
 A_i(T)=(R_{i+1}(T),b_i(T)),\qquad
 R_i(T)=\left(\max_{T\xrightarrow{k} S,\ k\ge i}R_i(S)\right)
                 \uplus\{A_i(T)\}.
$$

The empty maximum is the empty multiset. Order pairs lexicographically
and finite multisets by the multiset extension, in which replacing one
element by any finite collection of smaller elements decreases the
multiset. Equivalently sort in decreasing order and compare
lexicographically, a proper prefix being smaller. This preserves
well-ordering. In an infinite descent the largest label and then its
multiplicity would eventually stabilize, giving a descent with strictly
smaller largest label after removing the common prefix. Apply induction
on the largest label.

By descending induction on $i$, every step on an edge of level $k\ge i$
decreases $R_i$. Descent to that child is immediate. At $k=i$, spending
reduces $b_i$ without changing the higher rank or children, and the
attachment, if any, is invisible at threshold $i$, giving $R_i(S')=R_i(S)$.
At $k>i$, both $A_i(T^+)$ and $A_i(S')$ decrease by induction at $i+1$.
The largest eligible child of $S'$ is $T^+$, since its eligible children
include $S$, which dominates its own eligible children. Thus $R_i(T^+)$
replaces one label of $R_i(T)$ by one smaller label, and $R_i(S')$
replaces it by two smaller labels. In particular $R_1$ decreases on all
calls. The nesting depth of the multiset depends on the level ceiling.

## Length check

Trial substitutions gave 224 to 139 prose words for termination and
171 to 125 for the final neutral-root passage, measured by TeXcount
without headings or mathematics. The separate rank and the optional
stronger statement about all classes were not included in the trial.

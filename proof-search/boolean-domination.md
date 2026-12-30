# Preserving the unfinished comparisons

This is the finiteness argument for [the third Boolean level](boolean-preservation.md).
It supplies existence for the certificate search. None of the representative
classes or thresholds in this proof have to be computed.

Keep the notation of [the two-level argument](boolean-levels.md), now with
$k=3$. Let $Q$ be the set of $\equiv_1$ classes ordered by $\le_1$.
We work with finite lists of languages of $\mathcal V_1$ and agreement on them.
Every sequence in $Q$ has a convergent subsequence by choosing representatives
and extracting. The order passes to limits. A neighborhood here just means
agreement with the given class on a specified finite list.

## One class, all remaining allowances

Write $U=\bigsqcup_{1\le n\le N}U_n$ for the finite alphabet of upper labels.
A position prescribes a finite tree of $\equiv_2$ classes ordered by $\le_2$,
with nonempty lists of labels from $U$ at the vertices. As in the
two-level argument, the **shape and labels** are prescribed, the classes
and their representatives are existential. For $q\in Q$ let
$$
 F_s(q)=\{(a,P):\text{some }u\in q\text{ supports }a
      \text{ jointly with the positions of the forest }P
      \text{ at remaining allowance }s\}.
$$
Here $a\in U$, and the allowance $s$ for level two is independent of
the forest. Use the simultaneous merges justified in the companion note.
Let $F_\infty(q)$ require only $a\in D_n(u)$ and separate realizations
of the positions above the **same** $u$ at level two.
The latter means that the root of each tree is above $u$, with each
label $a'$ witnessed by a word $w$ satisfying $a'\in D_{n'}(w)$.

By projection these sets increase with $s$ and lie in $F_\infty(q)$.
For fixed $s$, including infinity, membership of a fixed $(a,P)$
passes to limits of $q$ by simultaneous extraction. The sets are
downward closed for the following comparison. Keep $a$ identical.
Map each tree of the source forest to a tree of the target, preserving
labels and sending each child to a weak descendant of its parent.
Roots can go anywhere and maps can reuse trees and vertices. For finite
$s$ this is exactly the reindexing property of the simultaneous rule.

These forests are well-quasi-ordered. Apply the labelled tree theorem as
in the two-level note, then the finite-set argument. From a bad sequence
of forests choose a tree of the first forest missed by infinitely many
later forests, restrict to those forests, and repeat. This would give a
bad sequence of trees. Therefore for fixed $s$ the complement of $F_s(q)$
has a finite forbidden basis. Each forbidden predicate remains false near
$q$, by preservation under limits. Thus $F_s(q')\subseteq F_s(q)$ nearby.

For each fixed $q$ there is $b(q)$ with $F_{b(q)}(q)=F_\infty(q)$.
Apply the finite-list proof of §4 of the two-level note to level-two
templates **inside** $q$. The extra restriction passes to limits, and
every level-two comparison stays in one class of $Q$. Give a forest
from $F_\infty(q)$ a root carrying $a$ with its common witness. Map the
result into a member of this finite list. At the occurrence of $a$ in
the image, attach the entire subtree there as one position by attainment.
Project this position onto every tree of the original forest. The finite
maximum of the required allowances suffices. Consequently the neighborhood
inclusions for infinity and the finitely many $s<b(q)$ give
$$
  F_s(q')\subseteq F_s(q)\quad\text{for every }s
  \quad\text{throughout one neighborhood of }q.
$$

## Ordered trees of classes

The following argument needs only this last local inclusion for an
arbitrary set of predicates. More generally, each class $q$ may have a
finite list of actual labels there dominating, in a fixed reflexive and
transitive relation, all labels available throughout its neighborhood.

Call $q$ good if a finite tree of actual classes rooted at $q$, ordered
by $\le_1$ along edges, receives every finite ordered tree rooted
sufficiently near $q$. Maps take children to weak descendants, and each
source label must be dominated at its image. Arbitrary reuse is allowed.
The source root can map anywhere in the target.

If any class is bad, take a maximal bad one. Indeed, starting at a bad
class, run through the languages of $\mathcal V_1$. At each step move to
a bad class above the current one accepting that language if possible.
The increasing sequence converges, by monotonicity and subsequence
extraction. Its limit is bad. If it were good, its tree would work near
every late term after adjoining that term as a new root. Maximality
follows since a strictly greater bad class would have supplied a missing
language when it was considered.

At this maximal bad $q$ take a neighborhood $U$ of local domination.
All $x\ge_1 q$ outside $U$ are good. Finitely many of their good
neighborhoods suffice to cover them. Otherwise enumerate the distinct
finite-test neighborhoods and take a limit of points escaping successive
finite lists. Further, for all $q'$ sufficiently near $q$, every
$x'\ge_1 q'$ is in $U$ or one of those finitely many neighborhoods.
Otherwise take simultaneous limits and use preservation of the order.

Attach the corresponding finitely many good trees below $q$. Send the
initial part of a source tree staying in $U$ to $q$. At each first exit
map the entire subtree into the corresponding good tree. This proves
goodness of $q$, a contradiction. The same finite-test extraction now
gives finitely many trees for all roots.

The argument also works above a fixed coarser class, using the finer
order. Take bad points only in that class but neighborhoods in the full
finer space. All successors of a point in the class remain there, and
the coarser class contains limits. Hence finitely many trees **inside**
the class receive all trees rooted sufficiently near the class, even
when the source root need not itself belong to the class.

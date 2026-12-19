# Paperman III · A shortcut as a possible conclusion

Research following the seven-page [third note](../clean-13/paperman-ideals.tex)
(source `e54b5910`, PDF `4ea380d7`). The student’s two preferred changes are implemented in source
`7468b166` (PDF `2ff794ec`). The other variants and examples remain here.
The returning student and scientific auditor accepted the proof. The
auditor suggested spelling out the right request on a marked product
as $z_i d\to y_i$. A fresh student checked all seven pages including
that clarification. TeXcount reports 3,271 prose words against 3,218
previously. The new wording explains how each of the two possible
shortcuts extends at a product.

## The student's preferred version

**Keep the existing quotient of roots in Section 4.4.** Fix the target
$u$ and choose $\alpha$ as in the manuscript. At $(v,t)$ require for
each feasible list of length $n$ that, somewhere in the $\alpha$-class
of $v$, either

* a reading takes $x_i$ to $y_j$ for some $i<j$, or
* a tuple with the prescribed $t$ realizes the whole list.

A shortcut at a different root need not preserve the other steps.
At $u$, all readings and tuples from its class are already available
at $u$, so this gives the exact disjunction. The first alternative
is exactly $\exists i<j,\ y_j\in x_iJ_{\alpha(v)}$, expanded by the
definition of the union. This removes the notation for the union
in attainment, not the need for a uniform class. At a product, append
the original right half of step $j$ to a left shortcut, or prepend the
original left half of step $i$ to a right shortcut. At $aba$, take any
shortcut at $h$ immediately. Otherwise split as before. With no split,
the conclusion at $a$ suffices since $a$ and $aba$ share a class.

**Keep the existing compact cover in Section 4.5.** Once the sets
$F_i$ have been chosen with $F_iBF_i\subseteq G$, use the following
in place of the repeated collapse.

> Assign each child one covering index. Cut after the last occurrence
> of the first index and repeat on the suffix. Each block exhausts an
> index and lies in the compact subset $\bigcup_i(F_i\cup F_iBF_i)$
> of $G$, since $1\in B$ allows adjacent ends. Thus bounded products
> of this compact set contain all node products and their limits.

These two preferences concern the mathematical explanation. The first
is an exact reformulation with $t$ fixed. The second avoids proving a
closure law for the enlarged sets a second time, though it gives up the
explicit appeal to the same law as in Section 4.3. The following
alternatives also work.

## Why a list needs no negative hypothesis in the induction

Use $X$, the graph of $D_T$. For $x=(v,t)$ write $R(v)$ for the possible
readings on the new edge. Fix a nonempty list of $n$ pairs $(x_i,y_i)$
in $K^2$ with $n\le |K|$. It is feasible at $v$ if $y_i\in x_iR(v)$ for
all $i$. The strengthened claim is that whenever the list is feasible,
at least one of the following holds at $(v,t)$.

* $y_j\in x_iR(v)$ for some $i<j$.
* $(t,p_1,\ldots,p_n)\in D_n(v)$ with $x_i p_i=y_i$ throughout.

The disjunction defines a closed subset of $X$ for each list by compactness
of the graphs. The first alternative makes sense even for a list which is
not feasible. This detail matters when moving one factor of a product.
The second alternative at $1\to m$ gives attainment.

## Trial proof replacing the quotient argument of Sections 4.4–4.5

Keep induction on the remaining increases, including $|K|-n$.
Fix any finite continuous quotient $\alpha$ of $X$. Let $G$ consist
of the points where each feasible list of length $n$ satisfies one of
the two conclusions somewhere in the same $\alpha$-class. If $G=X$
for every $\alpha$, closedness gives the exact claim, since the classes
form a neighborhood basis. And $G$ is open. Within a class, nearby roots
can only lose readings, hence only lose feasible lists.

At a product with an optional marked letter $b$ split each step as in
Section 4.4. At the two factors use $G$. If the left conclusion is a
shortcut from $x_i$ to the intermediate point $z_j$, multiply its witness
by the diagonal of $b$ and the **original** right factor, using the original
suffix of step $j$. Likewise a right shortcut uses the original prefix of
step $i$. Either yields the required shortcut in the product class.
Otherwise multiply the two witnessing tuples around the diagonal of $b$.
The generators use the exact argument unchanged, taking the shortcut
whenever present, then applying the old proof to lists without one.

Near an idempotent $(h,t)$ keep $t,\alpha$ fixed and require
$R(v)\subseteq R(h)$ and $D_r(v)\subseteq D_r(h)$ for $n<r\le |K|$.
Take $a=(v,t)\in G$, $b=(w,t)$ nearby. For a feasible list at $aba$,
any shortcut in $B=R(h)$ already gives the first conclusion at $(h,t)$.
Otherwise $R(vwv)\subseteq FBF$ with $F=R(v)\subseteq B$.
Apply Section 4.3 with $F\cup FBF\subseteq B$.

If nothing splits the list is feasible at $a$, in the required class.
If it splits the longer list has no $F$-shortcut. Distinct targets
bound its length by $|K|$. Exact induction at $v$ gives the second
conclusion there. Transfer that tuple to $h$ and merge around the
chosen middles in $B$ by Section 4.1. Thus $aba\in G$, as required.

This dispenses with $J_c$ in attainment. The independent finite
derivability statement in Section 4.6 still uses $J_{\rho,c}$.

## What the arbitrary-premise lemma protects

In Section 4.1 the idempotent in the middle of a factorization of the
premise cannot in general be replaced by the power of that premise.
Consider the six-element monoid of matrix units
$\{1,0,e_{12},e_{22},e_{23},e_{13}\}$, and map $a,b,c$ respectively to
$e_{22},e_{12},e_{23}$. At $h=a^\omega$ use a level-one edge of width
two and another of width one, both to leaves. The tuple
$$
                     (e_{22}; e_{22},e_{22}; e_{13})
$$
is obtained by multiplying the diagonal at $h$ on the left and right
by tuples at $\varepsilon$ inserting $b,c$ on the last edge. The
required widths fit the cap. The old pair can be merged around
$\mu(hb)=0$. The new request $1\to e_{13}$ forces the last coordinate.

Every reading at $h$ has a witness containing $a$, hence is different
from the identity. Every nonidentity element annihilates $e_{13}$ on
both sides. Thus no available idempotent fixes the displayed tuple even
on one side. Powering loses the required entry and no subsequent
multiplication can restore it. This excludes those replacements of the
supplied premise, without excluding a different derivation of the output.

## A greedy cut in the local criterion

At higher arity let $L\subseteq G\cap C$ be the compact lower-height
products and limits in the idempotent class $C$. Put $B=C\cup\{1\}$.
In the compact set of triples
$$
      \{(x,b,y)\in L\times B\times L:xby\notin G\}
$$
we have $x\ne y$ by the local hypothesis and $x^2\in G$.
One finite quotient separates all these pairs simultaneously, by
compactness and common refinement. In a product of elements of $L$,
cut after the last factor with the image of the first. Repeat on the
suffix. Each block exhausts an image, and belongs to the compact subset
$$
 L\ \cup\ \{xby:x,y\in L,\ b\in B,\ \bar x=\bar y\}
$$
of $G$. Bounded products of this subset contain the limits as well.

This replaces the repeated-index calculation by a single scan.
It forgoes the shared enlargement from Section 4.3. One can also
retain the manuscript's compact cover and apply the greedy cut
directly to the indices of its members.

## Checks and tradeoffs

An independent audit verified the argument, the example and the greedy
cut. Taking a quotient of the graph keeps the tuple and the root together
when comparing products. The shortcut conclusion quantifies over points
of the class, just as the joint solution does. The point may depend on
the list. Only the disjunction for a **fixed** list needs to be closed.

A clopen set $U$ around a proposed counterexample can replace the finite
quotient. One then has to test replacements in every pair of contexts
$l,r$ such that $lar\in U$. In a product the two factors must move
successively, as the context for the second contains the replacement for
the first. This recovers the effect of a syntactic congruence at the cost
of more quantifiers. The finite quotient allows independent replacements.

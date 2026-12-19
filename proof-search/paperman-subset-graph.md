# Paperman IV · A subset graph for level two

Take two finite automata over $A$ as in
[Paperman IV](../clean-13/paperman-transitions.tex), with state sets $P,X$
and transition morphisms $\lambda,\mu$, respectively. Use the trivial base.
Write $N=|X|$ and
$$
             R(u)=\bigcup_{u\le_2 z}\mu(z).
$$
We want a parent transition and one child transition above the same
profinite root. The graph below has $|P|(2^N-1)$ vertices.

## The graph

Use vertices $(p,S)$ with $p\in P$ and $\varnothing\ne S\subseteq X$.
Edges preserve cardinality.

* Put an $a$-edge from $(p,S)$ to $(q,T)$ if $p\xrightarrow{a}q$
  in the parent and the child $a$-transitions admit a perfect matching
  from $S$ to $T$.
* For $x,y$ distinct and outside $C\subseteq X$, let $D$ be the set of
  letters on edges internal to the strongly connected component of
  $(p,C\cup\{x,y\})$. If the child has an $x$-to-$y$ path over $D$,
  add a silent edge
  $$
         (p,C\cup\{x\})\longrightarrow(p,C\cup\{y\}).
  $$
  Its matching fixes $C$ and takes $x$ to $y$.

Take the least graph closed under the rule. Equivalently, finish the
larger cardinalities first. Silent edges count for connectivity.
Only letter edges contribute to $D$. There is no comparison call.

**Theorem.** Reachability, including the empty path, satisfies
$$
 (p,\{x\})\leadsto(q,\{y\})
 \quad\Longleftrightarrow\quad
 \exists u\quad (p,q)\in\lambda(u),\quad (x,y)\in R(u).
$$
Thus the initial and final singleton vertices decide separation.
We use two facts. The level-two merge test reads the alphabet of a
component, and IV's attainment proof still works when occupied child
states must be distinct.

## The component test on ordered positions

First keep the ordered positions of IV. Write $P_n(u)$ for the rooted
family with $n$ child positions, $U_n=\bigcup_u P_n(u)$, and $G_n$ for
the graph of simultaneous letters and actual merge outputs, marking
merges silent. As in IV §3, its reachability is $U_n$. Products give
paths, and limits add no new endpoint pairs. Conversely each path lifts
to a product of rooted arrows.

For the expanded vertex $t=(c,x,y)$ in $G_{n+1}$ let $D$ be the
alphabet of the internal letter edges of its component. Then
$$
 \exists h=h^2\quad (t,t)\in P_{n+1}(h),\quad (x,y)\in R(h)
 \quad\Longleftrightarrow\quad
 (x,y)\in\bigcup_{z\in D^*}\mu(z).
$$
This computes the original $U_n$ downwards from $G_N$ using precisely
the merge outputs of IV.

Indeed every rooted loop at $t$ has content contained in $D$.
For each letter $a$ in its root $v$, compactness gives $v=r a s$
by taking the closure of $A^*aA^*$. Splitting the loop at this cut
exhibits an internal $a$-edge, even when the loop was obtained by a
limit or a merge. If $h\le_2 z$ then $z\le_1 h$, so $z$ belongs to
$\overline{D^*}$. Its transition is realized by a finite word over
$D$ since transition fibers are clopen. This proves necessity.

Conversely, for each $a\in D$ take a closed walk from $t$ through an
internal $a$-edge and back. Lift and concatenate these walks, obtaining
a rooted loop at $v$ with content $D$. Use the identity if $D$ is empty.
The loop persists at $h=v^\omega$ by products and limits. Every finite
word over $D$ occurs as a scattered subword of $h$, by taking one
letter per copy of $v$. Thus $z\le_1 h$ for every $z\in\overline{D^*}$.
Replacing an unmarked interior copy of $h$ by $z$ in a marked product
over $\operatorname{co}\mathcal W_1$ gives $h\le_2 hzh$ as in IV §3.
If $x\xrightarrow{z}y$ in the child, the loops at $x,y$ supplied by
soundness give
$$
 (x,y)\in R(h)\mu(z)R(h)\subseteq R(hzh)\subseteq R(h).
$$
This is an actual merge at $h$.

## Keeping the positions distinct

Define $P'_n$ by the same least-family rules on states
$(p,x_1,\ldots,x_n)$ with the $x_i$ pairwise distinct. Use only letters
between such states and impose this condition throughout the derivation,
including the expanded premise of every merge. The middle still uses
$R$. Soundness follows by inclusion in $P_n$. We check the changes to
IV §§2 and 4 that give
$$
                     P'_1(u)=\lambda(u)\times R(u).
$$

**Deletion and splitting.** Projecting to any subsequence preserves
distinctness. The simultaneous proof in §2 goes through with the
restricted letter relations. Products cut through allowed states,
and the intermediate states in the limit argument range over finite
sets of allowed states. For a projected merge keep both positions if
the output position survives, dropping both otherwise. Keeping only
the left or only the right gives loops at the two allowed endpoints of
the projected merge. Split the appropriate loop at the cut in $h=hh$
and compose with the projected merge. All new junctions are endpoints
of these projections. In particular $E=P'_n(h)=E^2$ for $h^2=h$.

**Merging any path.** Factor an arrow of $E$ through a repeated interior
state as $L\,i\,V$, with $L,i,V\in E$ and $i$ a loop. The repeated
state itself has distinct child coordinates. To join positions $j,j+1$
around $m\in R(h)$ use $V_j\,m\,L_{j+1}\in R(h)$ as the middle of
the loop merge. Prepend $L$ dropping $j+1$ and append $V$ dropping
$j$. Both junctions, and both exterior endpoints, are projections of
allowed states. This works regardless of shortcuts in $R(h)$.

**Attainment.** Use the claim of §4 with $P'_n$ in place of $P_n$.
For $(p,q)\in\lambda(u)$ and $(x_i,y_i)\in R(u)$, require the combined
arrow in $P'_n(u)$ whenever $(x_i,y_j)\notin R(u)$ for $i<j$.
Both sources and targets are pairwise distinct since a repetition
gives a forward shortcut.
In the marked product argument take any available shortcut first.
Otherwise both intermediate lists of states are injective. A collision
would splice the earlier prefix to the later suffix at that cut.
Hence the chosen letter is allowed, and when both flank solutions
succeed their endpoints match it. At $\varepsilon$ use
$R(\varepsilon)=I$ since $\varepsilon\le_2 z$ forces $z=\varepsilon$.
The old tree here is the parent alone.

At the local criterion choose the neighborhoods using the closed
graphs of every $P'_r$. A split produces a longer list without a
shortcut in $F=R(v)$. Induction gives one restricted arrow at $v$,
and $P'_r(v)\subseteq P'_r(h)$ transfers that very arrow, with its
two injective tuples, to $h$. There can now be shortcuts in $R(h)$.
The preceding path argument merges the split pairs successively at
$h$ without testing the list again. These are all the changes to the
induction. Taking one position proves the displayed equality.

## Forgetting the order

The component test applies unchanged to $P'_n$ by restricted splitting.
The ordered graphs are invariant under permutations of the positions.
For letters this is immediate. For a merge, permute the expanded
positions in blocks, keeping the chosen pair consecutive in its original
order. This proves invariance downwards from $N$.

Quotient each ordered graph by forgetting the order. A letter edge
projects to a perfect matching and every such matching lifts from
any ordering of its source. A silent edge lifts in the same way,
fixing the untouched positions. A closed walk downstairs can permute
its starting set. Choose matchings along it and repeat them by the
order of their composite permutation. The resulting walk lifts to a
closed walk from any ordering of the starting set and still contains
all the original letters. Conversely every ordered closed walk projects.
Thus the component alphabet at each vertex is exactly the one at any
of its lifts. Induction from the largest sets now gives precisely the
graph stated above. At singleton endpoints there is only one ordering,
so reachability there is exact by restricted attainment.

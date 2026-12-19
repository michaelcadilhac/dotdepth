# Paperman III · Two shortest products in the proof of attainment

Follow-up to [Section 4.3](../clean-13/paperman-ideals.tex), source
`442cab8f`. The two local arguments below are implemented in `ae9e0517`.
The stronger simultaneous description and the last two identities remain
separate. The student read all six pages, then checked the clarification
of the common cover size on page 5 in the final PDF `09dccc7f`. The
student preferred both changes, especially the walk proof. See also the
[subsequent proof with bounded lists throughout](paperman-forward-shortcuts.md).

## A shortest walk bounds the number of positions

Fix a finite derivation with one position at the conclusion on the new
edge to $S$. Put $K=K_S$. Represent this derivation by a directed graph
with entrance and exit.

* Each leaf is one arc labelled by its diagonal reading, with distinct
  endpoints even for the unit.
* Products join disjoint graphs by a unit arc from the first exit to
  the second entrance.
* A merge on the new edge adds a fresh return arc from exit to entrance
  labelled by its middle. Other merges leave the graph unchanged.

Each reading on this edge is the product along an entrance-to-exit walk,
by induction. Conversely, replay any nonempty list of such walks to
derive their products as readings with the old data unchanged. At a
product split each walk at its unique crossing of the joining arc. At a
new merge cut at every traversal of its arc, derive all pieces jointly
in order, then merge within each group. Old merges lift unchanged.
Each leaf repeats its reading once per traversal.

A shortest walk giving the required reading visits each vertex at most
$|K|$ times. Equal prefix products at two visits would allow deletion
of the intervening walk. This bounds all leaf multiplicities and hence
all multiplicities on the new edge.

**Why replay works.** Arcs are occurrences, even when labels and endpoints
agree. At a return used $r$ times, one walk splits into $r+1$ premise
walks. Zero uses simply skip that merge. Each piece runs from entrance to
exit, so every group is nonempty. The same middle can be used repeatedly
since only $c^2=c$ and membership in $J_c$ are required. Once outer
returns are cut, the product connector can only be crossed once, forward.
Identifying the two terminals instead could allow excursions between the
two graphs. Every other edge keeps its old multiplicities. This also proves
the finite-quotient corollary by imposing one bound at a time.

The two independent mathematical checks agreed. The student preferred
the local replacement to the simultaneous version below. It removes the
minimality argument over derivation trees and the different projections
of left and right siblings. The extra object is one graph built by the
operations of the derivation. A trial passage counted 177 prose words
against 196 for the bars, excluding headings and mathematics. The main
gain is that the bound is ordinary cycle deletion in a finite graph.

## A shortest product at an idempotent Simon node

At higher arity the children have the same idempotent image $s=(c,t)$.
Put $C=\gamma^{-1}(c)$. For each child piece $P$ both $P$ and $PCP$
work for $s$, since $R(PCP)=R(P)J_cR(P)$. Choose a shortest nonempty
product of sets of these two forms containing the root. One exists by
using the children's pieces. Two nonadjacent factors indexed by the same
$P$ would collapse, together with everything between them, to a single
$PCP$ since $C$ is closed under products. Thus at most twice the number
of child pieces suffice. The finitely many products of bounded length
are compact.

This replaces the first-to-last grouping and its separate length-two case.
Adjacent factors $P,P$ can stay, since $\varepsilon$ need not belong to
$C$. The argument uses only the existing list condition. No union of
unrelated sets of readings is involved.

## Stronger simultaneous description

Fix $\gamma$ and take a finite binary product tree of letters and units.
Label its nodes by their $\gamma$-images under multiplication. The root
must have image $c$ and its $\mu$-image must be the root entry of $t$.
For each root edge $\rho$ of $T$ use a separate copy of the graph on
this **same** product tree. Label the leaves diagonally in the monoid
of the child. At every node of idempotent image $b$, including leaves,
add return arcs for every $m\in J_{\rho,b}$.

Then $(c,t)$ is finitely derivable iff there is such a tree and, for
each position, a walk giving its entry, subject to one condition.
For each root edge and each leaf, the **total** traversals of that leaf
arc over the walks on this edge respect the edge's multiplicity bound.

In one direction erase the merges. A merged reading follows the two
flank walks separated by the appropriate return arc. Merging preserves
the sum of leaf traversals. Conversely cut all the current node's returns
first, then split at the connector. Recurse in both children, multiply,
and restore the merges within each original group. The number of pieces
at each stage is at most the load on each leaf below it, since every
passage traverses every leaf at least once. Each restoration is legal at
the node's idempotent image. This also explains why independently taking
shortest walks suffices on singleton edges only.

One may carry such a tree through Simon's proof, with one tree per
piece $P$ admitting all of $R(P)$ as individual walk values on the
new edge. Use the product $\varepsilon\cdot a\cdot\varepsilon$ at a
letter, so both flanks have access to returns at the unit. The same
tree works for $PCP$ by a return at its root. In the end take one
shortest walk. This avoids introducing unbounded multiplicities but
adds a common derivation to every cover condition. The local proof
keeps the covering argument independent of the graph.

## Two identities that also survived the audit

For $b\in A\cup\{\varepsilon\}$ the one formula

$$
R(xby)=R(x)\operatorname{diag}_S(b)R(y)
$$

gives both multiplication of covers and the case of a letter. If
$xby\le_k w$, use $XbY$ for finite intersections $X,Y$ of languages
of $\mathcal W_k$ whose closures contain $x,y$ respectively. Compactness
gives $w=x'by'$ with $x\le_k x', y\le_k y'$. Apply the cut formula
for $D_S$. Products give the converse. Proving only unmarked splitting
in Section 2 would require a separate argument at letters.

For $\mathcal W_k=\operatorname{Pol}(\mathcal V)$, fix the idempotent
premise tuple $p$ and its flanks $e,f$. The possible output entries
are exactly $edf$ with witnesses $p\in D_{T^+}(v)$ and $d\in D_S(z)$
such that

$$
v^\omega\le_{\mathcal V}v^{\omega-1}zv^\omega.
$$

Sufficiency is Section 2. Necessity takes $v=h$ at the actual merge and
uses $h=h^3\le_{\mathcal V}hzh$. Thus one can also impose
$z\le_{k-1}v$ in Sections 3 and 5, since the actual merge already
supplies it. This preserves the set of **output entries**, even if
the witnesses change. Section 5 still needs its finite comparison.

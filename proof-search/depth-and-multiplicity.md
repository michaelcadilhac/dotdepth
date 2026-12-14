# Counting positions instead of assigning budgets

Research note for [Paperman III](../clean-13/paperman-ideals.tex).
The section numbers refer to that note. The [derivation argument](tuple-derivations.md)
and the [bound by right multiplication](tuple-right-ideals.md) are retained.

## The rule

Start with an ordinary finite rooted tree of comparisons, one level per
edge and one profinite word per vertex. A single edge of level $j$ asks
for the pairs needed for separation. Several independent comparisons
from a common root are separate edges. If given a tree with multiplicities,
unfold them **once**, recursively, into parallel edges with disjoint
copies of their subtrees. This preserves the realizations and the product
monoid up to regrouping coordinates.

Only the recursion needs multiplicities. An edge to $S$ with multiplicity
$n$ asks for $n$ positions in $K_S$. In every call require
$$
             n\le 1+\binom{|K_S|}{2}.                         \tag{*}
$$
Use the algorithm of §1 unchanged except for these instructions.

* To merge two entries into one, the first premise needs one more position
  on the chosen root edge. Form $T^-$ by increasing just $n$ to $n+1$.
  Use this insertion only if $T^-$ satisfies (*).
* For $k>1$ add the edge of level $k-1$ from $S$ to the copy of $T^-$
  with multiplicity one. Preserve every existing multiplicity.
* Never unfold an intermediate edge.

The finite derivations of §2 obey exactly the same constraint (*) on
every tree appearing in them. Their second premise uses $S$, exactly as
in the current note. There is no independent integer on the edges to
represent allowable insertion depth.

## Why this is exact

Fix an occurrence of an edge to $S$ of concluding multiplicity $n$. In
an inference tree follow that occurrence backwards. Products copy it.
An insertion on it increases its multiplicity by one in the first premise.
The second premise has no copy of this edge. For an insertion elsewhere
the occurrence, wherever inherited, keeps its multiplicity. All inherited
copies keep their endpoint subtree. Thus
$$
 \max\{\text{multiplicity of this occurrence in the derivation}\}
       = n+\text{maximum nesting of insertions on it}.
$$
The maximum includes the conclusion. Edges with identical labels at
different locations are distinct occurrences.

Equivalently, to translate a current call back into the old algorithm,
assign to each edge the nonnegative integer
$$
                  1+\binom{|K_S|}{2}-n.
$$
Increasing a root multiplicity decreases exactly this integer by one.
There is no ancestor of the root whose monoid would change. A fresh
edge to $T^-$ is created with the exact full allowance for the actual
$K_{T^-}$. The two recursions therefore coincide call for call on
single-edge separation inputs. This also proves termination.
For a direct version of [erasure](termination-by-erasure.md), first
replace each multiplicity by its distance to (*) and then erase levels.
Do not recompute the distance from the smaller projected tree.

At any tree satisfying (*), write $D_T(u)$ for the tuples derivable at
$\gamma(u)$ in every finite quotient refining $\mu$, requiring (*) throughout.
As before the algorithm computes $\bigcup_u D_T(u)$.
The attachment statement now has a particularly short form. If $T'$ is $T$
with **one** new level-$k$ edge of multiplicity one to $S$, then
$$
 D_{T'}(u)=D_T(u)\times\bigcup_{u\le_k v}D_S(v).
$$
All old edges of $T,S$ can have any permitted multiplicity.
The equality is exactly what the call on $S^+$ needs.
By induction from leaves, on every input tree with all multiplicities
one, $D_T(u)$ gives all realizations at $u$.
For a general intermediate edge one retains the inclusion into the
product with the corresponding power of the union.

## Direct proof without a second family of parameters

1. **Generators.** The compact generator proof in §2 is unchanged.
   All derivations use the same constraint at every quotient.
   Permuting and deleting positions on a root edge preserve derivability.
   When a merge is discarded, project its input. Duplicating positions
   may exceed (*), so do not claim unrestricted duplication here.

2. **Splitting.** Induct on the total remaining room on the root edges.
   At an insertion over $h=uv$, suppose $h=ux$ and $v=xh$.
   Split the **entire** input $p$ at $u,x$ in $T^-$ by induction.
   Now project both factors keeping the left position. Their product
   is $p_L$ and $p_Lr=r$ for the output $r$. Appending $r$ gives the
   desired split. Use the right position symmetrically. Projecting
   before induction would lose the strict decrease by returning to
   the original multiplicity.

3. **Attachment.** Temporarily omit (*) only on the new root edge.
   Ask for every finite vector of readings on it, as in §3. During
   an old insertion attach the triple of vectors to the entire input
   in $T^-$ before projecting. The limits and two cuts use arbitrary
   multiplicity on the distinguished edge only. The second premise
   never contains this edge. All inherited constraints stay fixed.

4. **Depth.** In §4 depth on this edge is just the maximum number of
   extra positions beyond its concluding multiplicity. Keep the proof
   with $B_p(b)$. Here $b$ bounds that excess, not the total number
   of positions. For an input having $n$ positions, the derivation
   testing one additional entry at depth $b$ may use up to $n+1+b$
   positions. The extra entry is auxiliary. This explains why the proof
   must temporarily omit (*) on this one edge. The right-action argument
   reduces the excess to $\binom{|K_S|}{2}$. For the desired conclusion
   of multiplicity one this is precisely (*).

5. **Group extension.** Join $\delta$ before forming the monoids, compute
   all bounds with those monoids, then project the final realizations.
   The proof with neutral roots is unchanged on the joined morphism.
   For the same partial multiplicity the enlarged monoid may allow
   more derivations. Do not claim exact projection at every intermediate
   multiplicity under a change of morphism. To preserve the stronger
   statement about arbitrary prescribed depths, keep the original
   numerical limits on inherited edges as in §5.

One can avoid even the phrase “remaining room” as a recursion parameter.
For the splitting and generator arguments, use reverse induction on the
sum of root multiplicities with the subtrees fixed. This finite induction
ends because of (*).

## What this gains and costs

* At level $j$ the starting query is a single edge. A higher-level
  comparison always introduces one more such edge. The only evolving
  numerical data on an edge are its multiplicity. In §4 the depth is a
  property of a derivation.
* The bound, the two cuts and the well-foundedness argument are still
  needed. For pair inputs no running-time improvement follows, since
  the actual calls are the same.
* The original theorem for arbitrary prescribed bounds is more direct as
  an interface. The position-only version covers all calls reached from
  unit multiplicity and full bounds. Unfolding a
  compressed input can duplicate subtrees. The old representation is
  preferable for studying arbitrary partial depth queries.
* A conservative alternative is to keep arbitrary integer upper bounds
  on the depths of derivations. This loses no generality, but only
  replaces “budget” by “depth bound”. Rule (*) removes an independent
  field from the algorithm.

## Can even the local depth calculation use multiplicity alone?

Yes, although the arithmetic is easier when one counts the **extra**
positions. Exempt just the new root edge. For a derivation take the maximum
multiplicity of that edge anywhere in it. Minimize this maximum, say $W$,
for a conclusion with $n$ positions. Follow a branch preserving the same
least maximum at products and following the first premise at insertions.
The first premise still has the same least maximum, since its multiplicity
is at least the output multiplicity. The branch ends at multiplicity $W$
and has exactly $W-n$ new insertions.

Deleting one new position from a derivation lowers its maximum by at least
one, provided a position remains. At a deleted merge omit the insertion
and discard both input positions. Duplicating a position raises the maximum
by at most one, by the separate-insertions proof in §2. Neither operation
changes an old restriction.

At an insertion input $p$ let $B$ consist of entries we can append with
maximum at most $W+1$. At an old insertion set $B'=B$. At a new one use
$W+2$ for $B'$. For $d=emf$, membership in $B$ would give the output at
$W-1$ by dropping the original $e,f$. Duplicating $e,f$ before insertion
gives $d\in B'$. The incomparable-pair argument is unchanged.
Between insertions, the next input $Q=LtR$ needs an extra entry at
$W+1$. In $L p_L p_L t R$ projecting from $p$ with an extra entry to $p_L$
with that entry saves one new position precisely at a new insertion.
Thus the $W+2$ term is back within $W+1$. This proves
$W-n\le\binom{|K_S|}{2}$. Using the word “depth” locally for $W-n$ avoids
these shifts without making it part of the algorithm.

## Why an intermediate edge cannot be unfolded

Here is an example in the ordinary hierarchy. Put
$h=((ab)^\omega c)^\omega$ and take a morphism $\mu$ recognizing
$$
 H=((ab)^+c)^*,\quad X=A^*ccA^*,\quad
 Y=A^*\setminus A^*c(ab)^*cA^*
$$
over $\{a,b,c\}$, also recording the number of $c$'s capped at two.
Compare two level-two positions, each to a leaf. The two images wanted
are those of
$$
 hch,\qquad \big((ab)^\omega a(ab)^\omega c\big)^\omega.
$$
The first has $X$, the second has $Y$. On two separate edges both
are possible at depth one on each. Insert $a$ at $(ab)^\omega$ on
the second edge, retain the diagonal on the first, multiply by $c$
and take the idempotent power. At $h$ insert $c$ on the first edge,
retaining the idempotent second entry. These are legitimate level-two
insertions since $a\le_1(ab)^\omega$ and $c\le_1 h$.

A shared edge of multiplicity two at depth one cannot give this pair,
even at $\gamma=\mu$. Flatten products. At each insertion the first
premise has depth zero and is diagonal. Represent its root by a word
$q$ and the middle by $z$. The changed position is represented by
$qzq$, the other by $q$. We may take the content of $z$ contained in
that of $q$ by the comparison, choosing representatives of the two
witnesses with their contents preserved. The concatenated root belongs
to $H$. If $q$ contains $c$, it has at least two by idempotence and the
capped count. It thus contains a factor $c(ab)^*c$. An insertion changing
the first position on such a $q$ would leave this forbidden factor in
the second position. Therefore first-position changes occur only on
$c$-free factors, using $c$-free middles. Such replacements cannot create
$cc$ in the root word, which contradicts $X$.

To obtain a case of (*) itself, take $n=\binom{|M|}{2}$ on that edge
and fill the remaining $n-2$ positions with $\mu(h)$. This leaves room
for one insertion. Projecting out the fillers while keeping the actual
depth at most one gives the preceding impossibility. Unfolding at this
stage incorrectly permits the two independent constructions. The situation
is reachable from a single level-two edge. At each step the new level-one
edge leads to a call on its child $T^-$, increasing the original multiplicity
by one.

## Scope beyond single-position inputs

For a separate mathematical result on the independence of disjoint
root edges see [synchronizing two factorizations](independent-root-edges.md).
Independence across a chain of edges fails even at a fixed profinite root.
The [two-edge example](depth-tradeoff.md) has incomparable minimal depth
vectors $(1,2)$ and $(2,1)$, with $(1,1)$ impossible. A single total
depth or the list of individual minima would discard information.

If one needs the exact interface for arbitrary prescribed multiplicities
and bounds, even after changing labels, padding is possible but expensive.
For a nonempty alphabet refine the morphism by length capped at a finite
$N$ with $1+\binom{N+1}{2}\ge\max_e(n_e+b_e)$. Also join $\delta$ if needed.
For an empty alphabet all images are units. From the leaves up, after
replacing the child $S$ by its enlarged version $S'$, pad the incoming
edge to multiplicity
$$
 1+\binom{|K_{S'}|}{2}-b_e\ \ge\ n_e .
$$
This preserves every edge's allowed depth. At any fixed quotient refining
the enlarged morphism, extra positions can be deleted or obtained by
duplication in the original depth formulation, which preserves all bounds.
Apply at each node starting from the child subtrees, lifting the finer
labels by powering idempotent inputs as in §5. Projection thus recovers
exactly the original table. This reduction is unnecessary for separation
and could cause an enormous increase in the size of the tuples.

# How long can a chain of recursive calls be?

The algorithm in [Paperman III, Section 1](../clean-13/paperman-ideals.tex#L89)
terminates by [erasing level one](termination-by-erasure.md). Yet the
maximum number of consecutive recursive calls has **no primitive recursive
upper bound** in either of the following families.

* Fix a two-element monoid and take a single edge of variable level.
* Fix maximum level four and a two-element monoid, and vary the input tree.
  Alternatively, take a single level-four edge and vary the monoid size.

All input multiplicities are one. We count edges in a path through the
recursive dependencies of the algorithm as written. This gives no lower
bound for separation by other algorithms, or for implementations that
avoid some of these dependencies.

## The calls and their sizes

Put $m=|M|\ge 2$ and $q(T)=|K_T|=m\prod_i q(S_i)^{n_i}$ for root edges
$(k_i,n_i)$ to $S_i$. An edge $(k,n)$ to $S$ has
$1+\binom{q(S)}2-n$ increases left. Choose one with at least one increase
left. Write $X=T^-$ for $T$ with that multiplicity increased by one.

* At level one we may call $X$ or $S$.
* At level $k>1$ we call $S$ with a new root edge $(k-1,1)$ to $X$.
  This edge has $\binom{q(X)}2$ increases left.

We retain exhausted edges in the size calculation. The numbers on new
edges are exactly those prescribed by the algorithm. Writing $x=q(T)$,
we have $q(X)=x\,q(S)\ge 2x$. A call at level $k>1$ thus has size
$x\,q(S)^2\le x^3$.

Define $f_2(x)=2x$ and $f_{k+1}(x)=f_k^{\,x}(x)$, with the superscript
denoting iteration. The point of returning to $X$ with extra root edges
is that we can use the chosen edge again while keeping the increase in
size. All inherited edges retain their targets.

## A single edge of variable level

**Lemma.** A usable level-$k$ root edge, $k\ge 2$, admits a path ending
at $X$ with possibly extra root edges, of size at least $f_k(x)$.
For $k\ge 3$ one extra edge has a target of size at least $f_k(x)$.

**Proof.** At level two, take the call and then follow the new level-one
edge to its child $X$. Its size is at least $2x$.

At level $k+1$, the first call creates a level-$k$ edge to $X$ with
$\binom{q(X)}2>x$ increases left. Apply the lemma for $k$ to that edge
$x$ times. Each application uses one increase and leaves the target $X$
unchanged. The resulting tree $U$ has size at least $f_k^{\,x}(x)$.
Use the same edge once more. This calls $X$ with a new level-$(k-1)$
edge to $U^-$, of target size at least $q(U)$. $\square$

An edge newly added with target size $z\ge 3$ yields at least $z$ more
calls. As long as its level exceeds one, use it and continue on the
new edge. The target size never decreases. At level one, make at least
$\binom z2\ge z$ successive calls increasing the multiplicity.

For $m=2$ a single level-$k$ edge to a leaf starts at size four with
one increase left. Thus for $k\ge 3$ some path has length at least
$f_k(4)$.

## Why level four already suffices

**Lemma.** If a level-four root edge has at least $b\ge 1$ increases
left, a path reaches $X$ with extra root edges, including a new
level-two edge whose target has size at least $f_{b+1}(x)$.

**Proof.** Use the level-four edge. The resulting tree has a new
level-three edge to $X$ with more than $x$ increases left. For $b=1$,
use that edge immediately. Its call returns to $X$ with a level-two
edge to a tree of size at least $2x$.

Suppose the claim holds for $b$ and start with at least $b+1$ increases.
The following three steps consume one increase on the new level-three
edge to $X$. Write $U$ for the tree at the start of each repetition.

1. Use that level-three edge. This calls $X$ with a level-two edge to
   $U^-$. The inherited level-four edge in $X$ has at least $b$
   increases left.
2. Apply the induction hypothesis to that level-four edge. The resulting
   tree $W$ still contains the level-two edge to $U^-$, unchanged.
   Since the input to this step contains $U^-$, we have
   $q(W)\ge f_{b+1}(q(U))$.
3. Use the preserved level-two edge. This calls $U^-$ with a new
   level-one edge to $W^-$. We have recovered the level-three edge to
   the **same** $X$, with one fewer increase, and kept the size gain.

Repeat $x$ times to obtain a tree of size at least $f_{b+2}(x)$.
Use the level-three edge once more to return to $X$ with the required
level-two edge. $\square$

For $m=2$, take one level-four edge to a star of $t\ge1$ level-one
leaves. The star has size $2^{t+1}$, so the level-four edge has at
least $t$ increases left. For a single level-four edge to a leaf,
taking $m=t+2$ also suffices. In both cases some path has length at
least $f_{t+1}(4)$ by the preceding argument.

## Consequence for numerical proofs of termination

The diagonal $f_k(4)$ eventually exceeds every primitive recursive
function of $k$. Indeed every primitive recursive function is bounded
by $f_i(y)$ for some fixed $i$, where $y$ is the maximum of four and
its inputs. The initial functions satisfy this bound. After taking a
common $i$, composition needs at most two iterations of $f_i$, and
primitive recursion needs at most $y+1$ iterations, bounded by
$f_{i+2}(y)$. Finally $f_{k-1}(4)\ge k$ for $k\ge3$, so
$f_k(4)\ge f_{k-1}(k)$.

**Corollary.** No fixed-length lexicographically decreasing tuple of
primitive recursive natural-valued functions of the input monoid and
current tree works on all calls in either family above.

**Proof.** Let $s$ be the maximum of $q(T)$ and the largest edge level
(zero for a leaf). A call increases $s$ to at most $s^3$. The numbers
of vertices and the multiplicities are bounded by $\log_2 q(T)$, by
the product formula. Thus in an ordinary explicit encoding, any proposed
fixed tuple has a nondecreasing primitive recursive bound $B(s)$ on all
its entries, by bounded enumeration.

Put $g(s)=\max(s+1,s^3,B(s))$. Start a counter at $s$ and replace it
by $g$ of its value after each call. For paths with $d$ decreasing
coordinates the final counter is bounded by $H_d(s)$, where

$$
H_0(s)=s,\qquad H_{d+1}(s)=(g\circ H_d)^{B(s)+1}(s).
$$

Indeed the first coordinate allows at most $B(s)+1$ consecutive blocks
on which it is constant. The remaining coordinates decrease within
each block, and one more call suffices to enter the next block.
For fixed $d$ this gives a primitive recursive bound on path length.
The initial $s$ in each family is primitive recursive in its parameter,
contradicting the lower bounds. $\square$

The qualification on the functions matters. Once termination is known,
finite branching makes the maximum remaining path length itself a
computable natural-valued decreasing measure.

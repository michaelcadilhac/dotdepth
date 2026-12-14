# Disjoint root edges are independent at a fixed profinite word

This is a side result of the [search on depth](depth-and-multiplicity.md).
Use [Paperman III](../clean-13/paperman-ideals.tex), §2, up to the compact
generator characterization. Allow arbitrary, individually prescribed
upper bounds on the insertion depths of the edges. This proof uses
neither the attachment theorem nor the numerical depth bound.

## Statement

Take two trees $A,B$ of comparisons, with disjoint edge occurrences,
and identify just their roots. Write the resulting tree as $A\cup B$.
At every profinite word $u$,
$$
 D_{A\cup B}(u)=D_A(u)\times_M D_B(u).
$$
The right side pairs tuples with the same root image, keeping that image
once. All depth bounds on both sides remain unchanged. The levels can
use arbitrary quotienting lattices of regular languages as in §2.
The ambient alphabet below is $\Sigma$.

Projection gives the forward inclusion. Distinguish two separate edges
from two positions of the **same** edge. The latter share a bound and
the analogous assertion fails at depth one, as shown in the linked report.

## Synchronizing the generators

Induct on the sum of the bounds of the edges incident to the common root.
Fix a finite quotient $\gamma$ refining the root morphism. Call a pair
$(u,a)$ in the graph of $D_A$ good if for every $b\in D_B(u)$ the joint
tuple with entries $a,b$ is derivable at $\gamma(u)$ with the given bounds.
Use the symmetric definition for $B$.

Good pairs multiply by the splitting property of §3. This property uses
only the generator characterization. Diagonal pairs are good. Indeed in
any finite derivation for $B$ add the diagonal for $A$ determined by the
root image at every first premise and every product, without changing
the middle derivations. An idempotent root image supplies an idempotent
diagonal.

Every exact insertion generator $(h,r)$ on $A$ is good. Let $p$ be its
input on $A^-$, and take any $b\in D_B(h)$. Split $b$ along many copies of
$h=h^2$. Two equal interior prefix products give
$$
 b=\ell x y,\quad \ell x=\ell,\quad
 \ell,x,y\in D_B(h).
$$
So $x^\omega\in D_B(h)$. By induction combine $p$ separately with
$\ell,x^\omega,y$ at $h$. Use the middle combination for the insertion,
retaining $x^\omega$ on $B$. On the two outer combinations project $p$
to $p_L,p_R$ keeping respectively the left and right position of the
merge. Their product with the insertion in between gives
$(p_Lr p_R,\ell x^\omega y)=(r,b)$ with the common root identified.
In particular these are three separate applications of induction, all
before projection.

There is a compact set $H_A$ of good pairs containing all generators
such that **every single cut** of any generator splits it into two
members of $H_A$. Include the compact generating set, the projections
of the graphs with one root edge decreased and one extra position, and
the products of these projections with a generator on either side.
The projections are good by the same induction. For a cut $h=uv=hh$
of an insertion, if $h=uw,\ v=wh$, split $p$ at $u,w$ and project
both factors to the left position. Append $r$ to the second. The
opposite case uses $p_R$. Letter and unit cuts are immediate.
This gives the asserted compact set by finite union. Use $H_B$
symmetrically.

## Synchronizing limits via finite words

Choose one finite quotient $\eta$ refining $\gamma$ with this property.
If $(u,a)\in H_A$ and $b\in D_B(v)$ have $\eta(u)=\eta(v)$, the joint tuple
is derivable at $\gamma(u)$. Require the symmetric implication too.
For each fixed $\gamma$-image and incompatible pair of tuples, the two
compact sets of possible roots are disjoint by goodness. Separate them
by a finite quotient and take a common refinement over the finite data.

For a tuple $a$ consider all words $w$ satisfying the following conditions.

* $(\eta(w),a)$ belongs to the image of $H_A$.
* At every cut $w=xy$ one can write $a=a_1a_2$ with
  $(\eta(x),a_1),(\eta(y),a_2)$ in that image.

This is a regular language. A bad cut is witnessed by one of finitely
many pairs of images, so the forbidden words form a finite union of
concatenations of regular languages. The same conditions on profinite
words define its clopen closure, since products of clopens are clopen
and ordinary words are dense in each factor. The closure contains every
generator with tuple $a$ by the one-cut property.

Take $a\in D_A(u)$ and $b\in D_B(u)$. The language of finite products
of the preceding languages with tuple product $a$ is regular. An
automaton accumulates the tuple, with regular languages on transitions.
Its closure contains $u$ by closed generation and finiteness of the
tuple monoid. The corresponding language for $B,b$ has the same property.
Intersect both languages with the preimage of $\gamma(u)$. Their three
clopen closures contain $u$, so some common finite word $w$ belongs to
all three. Fix both factorizations of $w$.

Starting at the same point in both factorizations, cut at the **later**
of the endpoints of the two current factors. Each step consumes both
current factors, possibly also cutting one later factor internally.
The residual part of that factor must be consumed on the next step.
Thus each factor suffers at most one internal cut. At the current start,
consume any empty factor separately against the unit on the other side,
leaving the other factorization in place. Interior empty factors stay
with the product covering them. Empty factors at the new endpoint can
wait for the next step.

Choose the two tuple factors simultaneously for every internal cut,
using the second condition above. Each interval now has one side
consisting of a single factor or fragment, hence in the image of $H_A$
or $H_B$ at $\eta$. Its opposite side is a product of such fragments,
hence in the image of the opposite closed submonoid. Both have the
same $\eta$-image of the interval. The choice of $\eta$ gives the joint
derivation at $\gamma$ there. Multiply over the intervals. The result
has root image $\gamma(u)$ and exactly the prescribed tuples $a,b$.

This works for every $\gamma$, proving the statement.

## Use and cost

This isolates the task of attaching a single edge to a bare root from
the task of combining it with pre-existing root edges. It also explains
why two separate partial edge requests can be independent even though
two positions on the same partial edge interact. The proof needs compact
sets on both sides generated by products of the specified generators.
It does not by itself generate a first edge from arbitrary upper witnesses.
It would add a second limit argument to the current paper. Keep it as
a separate lemma unless another application justifies that cost.

# Exact projections for one round and for closed generation

This gives a replacement for §2 of the [direct proof](direct-proof.md).
Use one relation at each step. Even the new generators, after weakening
and before taking products, have an exact projection function. The key
is to ask for **all** available middle entries at a fixed idempotent
record, finite image and tuple of lower demands. They can be used
together. The proof adapts the same-word argument of
[the working manuscript](../src/main-fix.tex), lemma `lem:sameword`.

## Projections

Use $K=\widehat{A^*}$ and the pure order comparisons $\le_i$ for
$\Sigma_i[<]$. For $j\ge2$ use $\Sigma_j=\mathrm{Pol}(\Pi_{j-1})$.
In particular $u\le_j v$ implies $v\le_{j-1}u$, and polynomial
insertion gives $x\le_j xzx$ if $x^2=x$ and $z\le_{j-1}x$.
These are the only comparison facts needed for the same-word argument.

Let $B\subseteq K\times L$ be closed and downward closed in its finite
ordered monoid coordinate, contain the unit and admit cuts. Thus
$(xy,l)\in B$ implies $(x,l_1),(y,l_2)\in B$ with $l\le l_1l_2$.
Write $[B]$ for its closed product hull with weakening. It admits cuts.
Indeed, one can refine a proposed cut against the factors of a product
and cut the intersected factor. For two profinite factorizations of one
word take finite words satisfying both lists of clopen factor
neighbourhoods, fix the boundary order on a subsequence and pass to
limits. This works since the product of clopens is clopen by regular
concatenation and compactness. For a limit of products use the same
fact to choose approximating products with cuts tending to the given
cut, then pass to constant labels on a subsequence.

For a product-closed such relation $R$ on $M$ put
$$
 D_i^R(x)=\{r:\exists (y,r)\in R,\ x\le_i y\},\qquad
 \gamma^R(U)=\{r:\exists(y,r)\in R,\ y\in\overline U\}.
$$
Here $U$ is regular. Values are downsets, multiplied by taking the
downward closure of setwise product. For $i\ge2$ both functions
preserve binary products. Use multiplication in $R$ in one direction
and its cut property in the other, transferring a cut of $x$ to an
upper word by compactness and closure of $\Sigma_i$ under concatenation.
At the empty word $D_i^R$ contains the downset of the unit and may be
larger. Each entry condition in $D_i^R$ is closed by compact projection.

An **order-$j$ projection function** for $B$ takes an arbitrary finite
morphism $\beta$ and a finite list of requests $(i,R)$ with
$2\le i\le j$. Each target $R$ is product closed and comes with an
order-$(i-1)$ projection function. Return exactly
$$
  \{(\beta x,l,I):(x,l)\in B,\ I\subseteq D(x)\},                 \tag{P}
$$
where $D$ is the tuple for the list and $I$ runs through tuples of
downsets. In particular all demands refer to the same $x$.
An order-one call has an empty request list.

A function restricts to any smaller positive order. It also presents
the relation obtained by adjoining a fixed finite image (ordered by
equality) and any fixed tuple of requests through its order to the
record. Join the two finite morphisms and append the fixed requests
to the variable ones in (P), then rearrange coordinates. This
decoration preserves cuts by taking full $D$-values at both factors,
and preserves product closure when present. For unions and products,
the corresponding operations on tables followed by weakening give
exact tables by multiplicativity. These table operations also work
for individual sets of generators without a unit or cuts.

The relation on $\varepsilon$ and the letters with records $\mu w$
has such a function at every order. For each literal $w$ query each
target with no requests and a finite morphism isolating $w$. The labels
there give exactly $D_i^R(w)$ since $\{w\}\in\Sigma_i$ for $i\ge2$.
The same construction works for weakened diagonal records
$(\mu w,\{\mu w\})$.

## Exact projection of all new generators

Fix $j\ge2$ and top targets $R_a$ with order-$(j-1)$ functions.
Let $Q$ be product closed with cuts and an order-$(j-1)$ function,
with records $t=(l,F)$, where $F$ is a tuple of downsets in the
target monoids. Assume soundness $F_a\subseteq D_j^{R_a}(h)$ for
every $(h,t)\in Q$. Define, componentwise,
$$
 G_a(x)=\{r:\exists (z,r)\in R_a,\ z\le_{j-1}x\},\qquad
 t[J]=(l,F\cup FJF).
$$
For every $(x,t)\in Q$ with $x^2=x$, $t^2=t$, take the generator
$(x,t[G(x)])$ if $t[G(x)]>t$. Let $C$ be the weakening of all these
generators. Equivalently take every strict $t[J]$ with $J\subseteq G(x)$
and weaken. This description proves compactness by finite union and
closed projection. Insertion at $x$ and multiplication of actual upper
witnesses in $R_a$ show soundness of every generator.

**Rule.** For an additional finite morphism $\xi$ and any list of
requests through $j-1$ with tuple $D$, enumerate all
$$
 t^2=t,\qquad c^2=c,\qquad I^2=I
$$
in the record, image and request monoids. Form the tuple
$$
 J_a^*=\{r:\exists(h,t)\in Q,\ \xi h=c,\ I\subseteq D(h),
            \exists(z,r)\in R_a,\ z\le_{j-1}h\}.                 \tag{S}
$$
If $g=t[J^*]>t$, return $(c,g,I)$ and all weakenings in the last
two coordinates. Take the union over the enumeration.

For $j\ge3$, decorate $Q$ by $\xi$ and **the entire list** for $D$,
then restrict the resulting function to order $j-2$. Call this
product-closed target $V$. Query $R_a$ at order $j-1$ with trivial
finite image and the single request $(j-1,V)$. A row with label $r$
whose request contains $(t,c,I)$ is precisely (S). No splitting of the
list by level is needed.

For $j=2$ the list is empty. Compute (S) by requiring only
$\mathrm{alph}(z)\subseteq\mathrm{alph}(h)$ in the two independent
order-one tables with content and with $\xi$ on the first.
This gives the very same set. Necessity follows by the letter tests.
Conversely $(h^\omega,t)\in Q$ and $\xi(h^\omega)=c$. Every scattered
subword of $z$ occurs in $h^\omega$ by taking successive letters in
successive copies, so $z\le_1 h^\omega$. Here $h$ is existential and
both recorded values are idempotent.

**Proof of exactness.** An actual generator at $x$ is covered by taking
$c=\xi x$ and $I=D(x)$. Both are idempotent. Taking $h=x$ in (S)
gives $G(x)\subseteq J^*$, as required even for every weakening.

Conversely choose witnesses $h_k,z_k$ independently in (S) for each
$k=(a,r)$ with $r\in J_a^*$. There is at least one by strictness.
In any fixed order put
$$
 w=\prod_k h_k,\qquad x=w^\omega .
$$
Then $(x,t)\in Q$, $\xi x=c$, $I\subseteq D(x)$ by closedness and
idempotence of the three records. For the occurrence $w=u h_k v$,
$$
 x=(w^{\omega-1}u)\, h_k\,(v w^\omega).
$$
Here $w^{\omega-1}=\lim_m w^{m!-1}$. Both flanks carry $t$, including
at the first and last occurrence, as each contains a positive limiting
power. For $f,f'\in F_a$ take actual level-$j$ uppers of the flanks
with these labels in $R_a$. They are below their flanks at level
$j-1$. Multiplying them around $z_k$ gives a word below $x$ at level
$j-1$ with label $frf'$ in $R_a$. Consequently
$$
 FJ^*F\subseteq G(x),\qquad
 t[J^*]=t[FJ^*F]\le t[G(x)],
$$
using $F^2=F$. Thus the very same $x$ witnesses every coordinate of
the emitted row in $C$. In fact $G(x)\subseteq J^*$ by (S) at $x$,
so the two extreme output records are equal. The middles themselves
need not survive unchanged.

There is also an exact test **before weakening at a fixed output**
$g>t$, when any tuple $J\subseteq G(x)$ with $t[J]=g$ is allowed.
For the specified $c$ and requested lower tuple, try each idempotent
$I$ dominating that tuple and check whether $t[J]=g$ for some
$J\subseteq J^*$. Necessity again takes $I=D(x)$. For sufficiency
the same construction gives $FJF\subseteq G(x)$ and $t[FJF]=g$.
This explains why the rule can forget the identity of the chosen
middles. The weakened table requires only the largest $J^*$.

## One round and closed generation

Put $A=\downarrow(Q\cup QCQ)$. This relation has an exact order-$(j-1)$
function by the preceding rule and table products. It admits cuts.
For a cut in a generator at $x$, refine it against $x=xx$. Keep the
new record $g=t[G(x)]$ on the intact copy and cut the other at its
old record $t$. This suffices since $tg=gt=g$. Old surrounding factors
combine by product closure of $Q$, and cuts in them use its cut law.
The unit allows either surrounding factor to be absent.

The hull $[A]$ equals the round formed with separate one-middle
insertions at idempotent sources. Each strict one-middle insertion
is a weakening of the simultaneous one. Conversely at a single $x$
multiply the separate strict updates. Their product dominates each
factor since all dominate $t$ and absorb it on both sides. The source
is still $x$, so weakening gives the simultaneous record. The next
round therefore has an exact function as soon as closed generation
is available at order $j-1$.

**Generation lemma.** An order-$j$ projection function for $B$ yields
one of the same order for $[B]$.

At order one take the weakened finite monoid generated by the table.
Closed limits do not change a finite image. At higher order use the
previous order if the top list is empty. Otherwise include $\beta$
in the base record and decorate $B$ by all level-$j$ requests. Use
generation at order $j-1$ to obtain the function for the hull $Q_0$
of this decorated relation. Iterate the preceding round with
$Q_{n+1}=[A]$, always using generation at order $j-1$. Soundness and
membership of the underlying base pair in $[B]$ hold throughout by
closedness, multiplication and the insertion just proved.

On the finite monoid $T$ of records including $\beta$ and the top
requests take $d(t)$ to be the maximum length in strict steps of a
descending chain of principal two-sided ideals ending at $TtT$,
and $b=\max_t d(t)$. Return $Q_b$ queried with the remaining requests
and trivial observer, moving $\beta$ back out. Soundness gives one
inclusion in (P). Here is the finite cover argument for the other,
using the bounded block calculation of [§1](direct-proof.md).

Start with any finite observation $\eta_0$ by Boolean combinations
of $\Sigma_{j-1}$ tests. Form $b$ successive refinements by such tests
and their quotients. At step $k$ consider each idempotent $t$ of
depth $d=b-k-1$, idempotent $\eta_k$-value $p$, and $a,r$ giving
a strict one-middle update. Take the compact set of idempotents $H$
carrying $t$ in $Q_d$ with $\eta_k H=p$. If no $z$ in the $r$-row of
$R_a$ is below any such $H$ at level $j-1$, include a $\Sigma_{j-1}$
test containing the row and missing this set. It exists by compactness,
finite intersections and finite unions. Only existence is needed here.

Cover finite products of atoms of $B$ by finitely many $\Sigma_j$
languages per product image (base record and $\eta_b$). For each
covered product $y$ retain a language $U$ containing it and an
$(H,t)\in Q_{d(t)}$ with the specified base record,
$\eta_{b-d(t)}H=\eta_{b-d(t)}y$, and top record containing the tuple
$\gamma^{R_a}(U)$. At a leaf $y$ take a $\Sigma_j$ neighbourhood
whose ratings equal the full top tuple at $y$. Exclude each missing
target row by finitely many positive tests true at $y$, using
compactness. A finite subcover suffices at each fixed image by
compactness of the atoms. Include the unit atom for the empty product.
Concatenation preserves the assertion by the product laws and
$d(tt')\ge\max(d(t),d(t'))$.

Use finite factorization forests on the sequence of product images.
At a node of repeated idempotent image let $q$ be its $\eta_b$-value.
Between two blocks having the same idempotent witness record $t$,
replace a nonempty gap by the entire $q$-cell, a $\Sigma_j$ language.
For a strict update from a rating $r$ of this cell, put $k=b-d(t)-1$.
The index exists since a strict enlargement absorbing $t$ on both
sides increases depth by the finite ideal argument of §1. Power the first
block witness to an idempotent, retaining $t$ and the projected $q$
at $k+1$. A negative test at step $k$ would distinguish this witness
from the word of rating $r$ in the cell. Thus the update is available
in $Q_{d(t)+1}$ at the projected $q$ at $k$. Multiply all strict
updates so obtained. The product dominates each, absorbs $t$, and
has greater depth, so meets the precision requirement and covers the
two flank ratings with the intervening cell. If all updates are trivial,
the old $t$ suffices. Empty gaps use concatenation.

For clarity, the number of retained pieces per node is bounded.
In the first $m=2^{3|T|}+1$ remaining child records some interval has
idempotent product by the finite forest height bound. Retain the prefix
and this block, and if possible retain the last disjoint matching block
of length at most $m$, treating the gap as above. Continue on the
suffix. That idempotent cannot recur as a short block there, so at most
$|T|$ steps and a suffix shorter than $m$ suffice. Bounded forest height
for the product images now gives only finitely many language expressions.

For a pair in $[B]$ take approximating finite products with fixed base
record dominating the desired one and fixed $\eta_b$-image on a
subsequence. Some one language and witness suffice on a further
subsequence by finiteness of the language and record choices, taking
one witness for each such choice and image. The language contains the
limit since it is clopen, so its ratings contain all top demands there.
Weaken the base record in $Q_b$. This proves existence of a witness
matching $\eta_0$. The same compact $Q_b$ works for all initial
observations, so joint refinement gives a witness agreeing on every
$\Sigma_{j-1}$ test. It retains every remaining demand by nesting of
levels. This proves (P). Calls descend in order, with finitely many
rounds at each order and only previously constructed targets in (S).

## Strict lower queries

For the step to $\Sigma_j$ generate the graph of $\mu$ and the
weakened diagonal $P_0$ from their literals at order $j-1$. With that
graph as top target, the one-round result computes exact functions
for each required $P_n$ at order $j-1$. For $j\ge3$ use (S) with the
given finite observation, empty extra list and $Q=P_{d(t)}$. This
is precisely query (1) of the direct proof, since the comparison for
$\Pi_{j-1}$ reverses the $\Sigma_{j-1}$ comparison.

For $j=2$ the content calculation in (S) already works for (1):
the queried image and old record are idempotent, the row is closed
under products, and the queried source is existential. Thus powering
the old source preserves all constraints. This shortcut would fail
for a prescribed nonidempotent image. No terminal order-$j$ table
is used in computing these lower queries.

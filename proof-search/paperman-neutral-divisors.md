# Level two over a group base by one product of finite monoids

This is a specialization of [Paperman III](../clean-13/paperman-ideals.tex),
§§3.1 and 5, and [its level-two corollary](../clean-13/paperman-extra.tex), §1. Take the pure group case $\mathcal C=\mathcal G$.
The hypothesis is decidability of $\mathcal G$-separation of the empty
word from a regular language. Keep the same surjection $\mu:A^*\to M$.
The calculation below uses just the generators of the comparison tree.
It does not require the [coset construction](paperman-coset-comparison.md).

## All middles in one calculation

For a single level-two edge with $n<|M|$ positions let $Q$ be the tree
with one more position. Write $U=U(Q)$ and
$$
 B=\{t\in U : t\in D_Q(v)\text{ for some } v\equiv_{\mathcal G}\varepsilon\}.
$$
This is a submonoid. Compute it by the erasing morphism of §5 with at most
$|U|$ calls to the oracle. It contains all idempotents of $U$ by powering
a witnessing root.

Form the submonoid
$$
 V=\langle (1,b),\ (m,\Delta(m)) : b\in B,\ m\in M\rangle
     \ \le\ M\times U .
$$
For each idempotent $p\in U$ use the whole set $D_p=\{d:(d,p)\in V\}$
of middles. This set is a submonoid because $(1,p)\in V$ and $p^2=p$.

Indeed the comparison tree is obtained from the single vertex $S$
by attaching $Q$ below it at level one with multiplicity one.
Its generators are the diagonal letters, which
generate all $(m,\Delta(m))$, and the insertions of neutral tuples at
the empty word, which give exactly $(1,b)$ for $b\in B$. Thus $V$ is
precisely the monoid of this tree. The comparison in §5 gives the claim.
When $\mathcal G$ is trivial, $B=U$ and the two inclusions of §1 of the supplement
recover the diagonal-divisor formula.

Starting with the diagonal monoid at the largest multiplicity, repeat
downwards as in §1 of the supplement. At each step one closure in a monoid of size at
most $|M||U|$ supplies all the sets $D_p$. The algorithm also retains
the list of merge generators for the next neutrality calculation.
The size bound excludes the work done by the separation oracle.

## Why checking one diagonal at a time can lose a middle

In general
$$
 \langle m:p\in B\Delta(m)B\rangle\subseteq D_p
$$
by the defining generators, but equality can fail. Take the monoid of
three-by-three matrix units with zero and identity adjoined, using
$e_{ij}e_{jk}=e_{ik}$ and zero for incompatible indices. Use
$$
 \mu(a)=e_{12},\qquad \mu(b)=e_{23},\qquad \mu(c)=e_{31}.
$$
This morphism is onto. Take the group base recognized by the parity
of the number of $a$'s and $c$'s.

At the largest multiplicity, identify $U$ with its diagonal copy of $M$.
Color the indices $0,1,1$ respectively. Every word of image $e_{ij}$
has parity the color change from $i$ to $j$, also true at profinite
limits. Both $1$ and $0$ occur at even words. Thus
$$
 B=\{1,0,e_{11},e_{22},e_{23},e_{32},e_{33}\}.
$$
For $p=e_{11}$ only $1,e_{11}$ satisfy the individual divisor test.
Nevertheless
$$
 (e_{12},e_{12})(1,e_{23})(e_{31},e_{31})=(0,e_{11})\in V.
$$
Here the neutral factor $e_{23}$ occurs *between* the two diagonal
factors. It makes the second product nonzero while the first vanishes.
This refutes equality at the specified premise, even after multiplying
the middle by the two flanks $e_{11}$.

## Why the final pairs still agree in this example

At every multiplicity below the cap, both calculations give the same
tuples. Besides the constant tuples of $1$ and $0$, they are precisely
the tuples with root $e_{ij}$ and every other entry either $e_{ij}$ or
$0$. These forms are closed under products. In an idempotent premise
with root $e_{ii}$, a merged entry belongs to $e_{ii}Me_{ii}=\{e_{ii},0\}$.
For the constant tuple of $1$, a product giving that tuple in the second
component of $V$ uses only units there, hence the middle is $1$.

Conversely, at each step even the individual test accepts $e_{23}$ at
$\Delta(e_{22})$, since $e_{23}e_{32}=e_{22}$ and the diagonal of
$e_{32}$ has a neutral root. Thus it also supplies $e_{23}^2=0$.
Merge to put a zero in any one position. Multiply such tuples for any
desired set of zero positions and sandwich by the diagonals of $e_{i2}$
and $e_{2j}$. This recovers every stated tuple.

## A binary example where the individual test loses a final pair

Use the Boolean algebra of languages recognized by length modulo two.
On $\{a,b\}$ let $\mu$ record

* length modulo two,
* the prefix and suffix of length $\min(2,|w|)$,
* whether $aa$ occurs and whether $aaa$ occurs.

These data define a finite congruence since the two ends determine all
new occurrences across a cut. Take $M$ to be its image (85 elements).
Write
$$
 x=a(bb)a(bb),\qquad e=\mu(x),\qquad m=\mu(aa).
$$
Then $e^2=e$. At the step producing multiplicity one, $p=\Delta(e)$
is available at multiplicity two. We have $(m,p)\in V$ since
$$
  \big((\mu(a),\Delta(\mu(a))) (1,\Delta(\mu(bb)))\big)^2=(m,p).
$$
Indeed $bb$ is neutral. The resulting level-two pair is $(e,eme)$.
Equivalently, $aa\le_1 x$ by the two insertions of $bb$, and (2) of
III gives the merge. The word $x$ avoids $aa$, whereas $x\,aa\,x$
contains $aaa$.

Replace the exact set $D_p$ at **every** multiplicity by
$\langle s:p\in B\Delta(s)B\rangle$. In every resulting tuple
whose root avoids $aa$, each entry has the same prefix and suffix of
length at most two as the root and avoids $aaa$.

* Diagonals satisfy this. In a product with root avoiding $aa$, both
  root factors avoid $aa$ and the join creates no $aa$. The same
  holds at the join in each entry, so no $aaa$ can cross it.
* In a merge the empty root forces empty flanks and empty individual
  factors. Otherwise the idempotent root has even length at least two.
  Its flanks have length at least two and neither begins nor ends with
  $aa$. Every individual $s$ has even length and avoids $aa$ by the
  root coordinate of $p\in B\Delta(s)B$. Indeed the two outside roots
  are even. This remains true if $B$ is recomputed by erasure using
  the restricted generators, since every erased generator has an
  idempotent root image. Discard empty factors. Each remaining block
  has length at least two, so a new $aaa$ would cross just one join,
  requiring $aa$ at an end of a block. The outer two letters on each
  side are preserved by the flanks.

Thus $(e,eme)$ is missing even at multiplicity one. Taking the two
preimages of these singletons gives a wrong separation decision for
the individual test. This concerns only the attempted simplification
over a group base. The product $V$ above and III's original comparison
both give the pair.

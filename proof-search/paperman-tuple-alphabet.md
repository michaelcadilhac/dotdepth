# Using the premise tuples as letters loses final pairs

This concerns the ordinary hierarchy of [Paperman III](../clean-13/paperman-ideals.tex).
The simple matrix-unit example in [the divisor calculation](paperman-local-divisibility.md)
shows how an unrestricted divisor can give a false pair. Here is a
stronger test that goes wrong in the other direction, at every $k\ge3$.

## The proposed replacement

Compute a single level-$k$ edge to a leaf by descending multiplicity as
in III. At each step use the preceding monoid $U$ itself as the alphabet,
with evaluation $\nu:U^*\to U$ and root projection $\pi:U\to M$.
For $p^2=p\in U$, allow $d$ as middle if
$$
  x\le_{k-1} y\text{ over the alphabet }U,\qquad
  \nu(y)=p,\qquad \pi\nu(x)=d .
$$
Keep products, diagonals and consecutive merges. At level two this gives
the divisor test of III. Indeed every letter of $x$ occurs in $y$.
To obtain diagonal factors spell each tuple by its witnessing root and use III's
splitting at letters, as in the [level-two proof](paperman-diagonal-divisors.md).
Conversely, for each diagonal divisor choose a spelling of $p$ containing
it. Concatenate these spellings in the desired order, using $p^2=p$.

The test is sound at all levels. Choose one rooted witness for each
letter of $U$ and substitute its profinite root. Hierarchy comparisons
survive substitution by inverse morphism closure and approximation by
finite words. Products and limits give the premise at the substituted
$y$, so III (2) applies. Inductively each resulting tuple has simultaneous
witnesses, even if a multiplicity exceeds one.

## A distinguishing family

Start with $A_2=\{a,b\}$ and add a new letter $\#_i$ at each step
$A_i=A_{i-1}\cup\{\#_i\}$. Define
$$
 K_2=A_2^*aaA_2^*,\qquad
 K_i=A_i^*\#_i(A_{i-1}^*\setminus K_{i-1})\#_i A_i^*.
$$
Over a larger alphabet, occurrence of $K_i$ means containing a factor
in $K_i$. This is in $\mathcal W_i$. The interior must avoid both
extraneous letters and occurrences of $K_{i-1}$, and the two markers
are a marked product. The assertion at level two uses $\{\varepsilon\}$
between the two $a$'s. As usual, language membership at a profinite
word means membership in its closure.

Add one final letter, the dollar sign, to $A_k$. In a word consider an interval
between two consecutive occurrences of this letter. Call it **clean**
if its interior avoids $K_{k-1}$, and **good** if its interior avoids
$K_k$. Let $\mu$ be the joint syntactic morphism for the three languages
testing occurrence of $K_k$, existence of a clean interval and existence
of a good interval. Thus the properties below are well defined on images.

Write $\eta_i$ for the syntactic morphism of $K_i$ on $A_i$. If
$u\le_k v$ over $A_k$ and either avoids $K_{k-1}$, both avoid it and
$$
                          \eta_k(u)=\eta_k(v).
                          \tag{*}
$$
Indeed the comparison gives agreement at level $k-1$. The numbers of
$\#_k$ agree up to two. With at least two, both already contain $K_k$,
so every context accepts. With zero or one, the initial and final
pieces have matching $\eta_{k-1}$ images by splitting at the marker
and quotient closure. These data determine the effect in every context.
The same reasoning applies after an aligned cut at the first or last
dollar, since a piece free of dollars stays free of them.

## An invariant of the calculation

**If the root avoids $K_k$ and a child has no good interval, that
child has no clean interval.** This holds for each child separately.

It holds on diagonals. In a product, an interval already inside a factor
is handled by induction. A clean interval crossing the join has a
corresponding interval at the root, by splitting the two comparisons
at the last and first dollars. Its interior and the child's interior
are related by $\le_k$, so (*) makes the child interval good.

For a merge write $r=\pi(p)$, $e,f$ for the flanks and $t=edf$.
Suppose $r$ avoids $K_k$ and $t$ has no good interval. By induction
neither flank contains a clean interval. For each tuple letter choose
simultaneous root and flank witnesses $R(c)\le_k E(c),F(c)$.
Extend by substitution. The images of $R(y),E(y),F(y)$ are $r,e,f$
and the image of $R(x)$ is $d$.

* Suppose a clean interval in $R(x)$ lies inside one letter image.
  It contains $K_k$ since it is not good. The same letter occurs in $y$,
  contradicting the assumption on $r$.
* Otherwise an interval internal to $R(x)$ uses distinct boundary
  occurrences in $x=x_1 c x_0 c' x_2$. Transfer the marked split to
  $y=y_1 c y_0 c' y_2$ with $x_0\le_{k-1}y_0$. The two interior
  alphabets agree since $k-1\ge2$. For each letter of $y_0$, its
  $R$-image is therefore dollar-free and avoids $K_{k-1}$. By (*)
  its $E$-image has the same $\eta_k$ value. This also holds on the
  suffix of $R(c)$ after its last dollar and the prefix of $R(c')$
  before its first, cut correspondingly in the $E$-images.
  Thus the corresponding intervals in $R(y),E(y)$ have equal
  $\eta_k$ values. The latter is good, a contradiction.
* For a clean interval crossing $e|d$, the last-dollar suffixes of
  $R(y),E(y)$ have equal $\eta_k$ values by (*) applied from the
  clean $E$ side. Cut $x$ at the first letter whose $R$-image contains
  a dollar and transfer that mark to $y$. The preceding letterwise
  argument now gives equal $\eta_k$ values for the first-dollar
  prefixes of $R(y),E(y)$. Hence the interval crossing the join in
  $E(y)^2$ is good since $r^2=r$ avoids $K_k$. This contradicts
  $e^2=e$. The join $d|f$ uses $F$ symmetrically. If $R(x)$ contains
  no dollar, neither do the flanks by alphabet equality.

Here a marked cut through a profinite substitution can be located inside
one or two letter images as for finite words. Approximate the outer word
by finite words. Openness of marked concatenation lets the prescribed
cuts be approximated too. Pass to a subsequence fixing the boundary
letters and whether the two marks lie in one image. Compactness gives
the corresponding cuts of the outer word and the letter images.

## A true pair violating the invariant

Put $u_2=(ab)^\omega$, $v_2=u_2 a u_2$ and, for $i\ge3$,
$$
 u_i=(\#_i v_{i-1})^\omega,\qquad
 c_i=(\#_i u_{i-1})^\omega,\qquad v_i=u_i c_i u_i .
$$
Then $u_i\le_i v_i$ by insertion, starting with $a\le_1 u_2$
and using $c_i\le_{i-1}u_i$. Also $u_i$ avoids $K_i$ whereas
$v_i$ contains it. Indeed the successive markers of $u_i$ enclose
$v_{i-1}$, and those of $c_i$ enclose $u_{i-1}$. In addition $c_i$
avoids $K_{i-1}$ because its fresh markers interrupt any such factor.

Using $\delta$ to denote the dollar letter, take
$$
 v=(\delta u_k)^\omega,\qquad z=(\delta c_k)^\omega,\qquad
 w=(\delta v_k)^\omega.
$$
We have $z\le_{k-1}v$ and $v\le_k w$. Insertion and compatibility
give $v\le_k vzv\le_k wzw$. Yet $v$ avoids $K_k$, while $wzw$
has a clean interval and no good one. The final pair is missed.

This disproves the specified substitution even with exact lower-level
comparisons on the entire tuple alphabet. It does not prove that every
possible use of the multiplication table of $U$ must fail.

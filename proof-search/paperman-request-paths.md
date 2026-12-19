# Paperman III · Requests, paths and limits

Search following the simultaneous finite induction in
[Paperman III](../clean-13/paperman-ideals.tex), source `39dfa379`.
The following alternatives are separate from the manuscript.

## What a path explains

An $F$-step asks for right multiplication between two endpoints.
When choosing a path with fixed endpoints, an earlier source reaching
a later target by one $F$-step permits a shortcut. Once we specify a
list, all its steps must be realized in a common tuple.

Here is an exact converse for the motivation in Section 4.2. Given
a list without forward shortcuts, allow as intervening transitions
precisely the relation
$$
 C=\{(y_i,x_{i+1}):1\le i<n\}.
$$
An alternating path from $x_1$ to $y_n$ beginning and ending with an
$F$-step needs at least $n$ such steps. From $x_i$ an $F$-step to
a listed target $y_j$ forces $j\le i$, so the next source index can
increase by at most one. The given list achieves the minimum. This
uses arbitrary pairs as connecting transitions. They need not be
realizable by right multiplication in $K$.

## A restriction to shortest products loses information

Consider a proposed shortcut in the [mixed flank argument](paperman-one-quotient-induction.md).
Use a single product with fixed intervening multipliers and only
require expansions minimal under deletion of intervening segments.
Here is a local obstruction even if the full product is to be preserved.

Take identity, zero and eight matrix units $e_{ij},t_{ij}$ for
$i,j\in\{1,2\}$. Use ordinary matrix-unit multiplication on indices.
Add degrees zero for $e$ and one for $t$, sending degree two to zero.
This is associative, as is clear from multiplying any sequence of
composable units and counting its positive degrees. Put
$$
 B=\{0,e_{11},e_{12},e_{21},e_{22}\},\quad
 F=\{0,e_{11}\},\qquad G=\{0,e_{22}\}.
$$
Then $e_{12}\in FBG$. The target
$$
                    e_{12} t_{21} e_{12}=t_{12}
$$
requires two $B$-steps with this intervening multiplier if the endpoints
are $1,t_{12}$. No one $B$-step works. No shortest product of the form
$b_1 d_1 b_2\cdots d_{r-1} b_r$ with $b_i\in B$, $d_i\in K$ needs
three $B$-steps. A gap of degree zero (or zero itself) allows the
two surrounding steps and the gap to collapse into $B$. Two gaps of
degree one force zero, available as a single $B$-step.

Grant every singleton from $B$, and only $F^r\cup G^r$ for $r\ge2$.
Products, deletion and merges around $B$ preserve these grants, since
$FG=GF=\{0\}$, $FBF=F$ and $GBG=G$. Yet
$t_{12}\notin FKF\cup GKG$. Longer shortest products give no induction
hypothesis that could fill the gap. This refutes a local inference
from the stated grants. It does not give a counterexample to attainment.

## First and last visits instead of the bound on products

Within the idempotent class $C$ of Section 4.5, suppose the claim
modulo $\alpha$ fails in the closure of products of lower-height limits.
Choose a compact set $L$ of such limits with a failure in
$\overline{L^+}$, minimizing the number of distinct $R(v)$ for
$(v,t)\in L$. Take a maximal such $F=R(v)$ under inclusion. The two
subsets of $L$ given by
$$
 F\subseteq R(w)\qquad\text{and}\qquad R(w)\nsubseteq F
$$
are compact by the closed graph of $R$, and disjoint by maximality.
Separate them by a relatively clopen $U$ containing the first.
The two-step argument at $v$ handles $U\cup UCU$. The product argument
handles $U^2$, needed for two adjacent occurrences. With
$P=\overline{(L\setminus U)^+}$, minimality handles $P$. Cutting from
the first to the last occurrence of a factor in $U$ gives
$$
 \overline{L^+}\subseteq P\cup P^1(U\cup U^2\cup UCU)P^1
$$
where the superscript permits an absent prefix or suffix. The right
side is compact, so the product argument gives the desired contradiction.
This replaces the $2\ell$ bound with a further minimality argument and
a separation of compact sets.

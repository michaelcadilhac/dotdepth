# Why a request needs a block after an old round

In the notation of [the round identities](round-identities.md), the
inclusion
$$
 \Phi_i(Q\uparrow_k T,S)\subseteq \Phi_i(Q,S)\uparrow_k T
$$
can be strict over the trivial base, for **every** $i\ge 1$ and
$k\ge 2$. In particular this happens for a request strictly below the
old round. All inputs below are literal outputs. A second example uses
aperiodic graph monoids. At $k=1$ over the same trivial base the
inclusion is always an equality.

## Why level one commutes

In pure order, [the level-one regular tests](trace-boundary.md#level-one-gives-regular-tests)
show that each membership fibre of $D(x)=D_{P_1}^T(x)$ is clopen.
The label monoid is finite, so $D$ is continuous into a finite
discrete space. Also $D(xy)=D(x)D(y)$ by support multiplicativity.

Every generator of the old round at $y$ can carry $D(y)$ in the
inner round on the left. This holds by definition for $Q$, and at
an addition source $H$ we can attach the idempotent $D(H)$ to the
trigger without changing strictness. Thus every nonempty finite
product can carry the full demand at its source, even after weakening
the old record. The unit is already among the old generators, so it
too can carry $D(\varepsilon)$. Along any convergent sequence of
such products the demands are eventually equal to the full demand
at the limit. Closedness followed by weakening proves the reverse
inclusion. This argument works whenever the requested support map
is continuous and multiplicative.

## Two independent counts

Use $A=\{a,b\}$. Let $\mu$ be the transition morphism of the automaton
checking that every gap between consecutive $b$'s contains an odd
number of $a$'s. It starts in state $N$ (no $b$ yet), then tracks
$E,O$ (parity since the last $b$), with a rejecting sink $X$.
Only $X$ rejects.

| State | $a$ | $b$ |
| --- | --- | --- |
| $N$ | $N$ | $E$ |
| $E$ | $O$ | $X$ |
| $O$ | $E$ | $E$ |
| $X$ | $X$ | $X$ |

Take $S$ to be the graph of $\mu$ and $Q$ to consist of all subsets
of $\{\mu x\}$ at $x$, with no other nontrivial coordinate. Let
$T$ be the graph of $\nu$ counting $b$ modulo two. Both graph monoids
have equality order. These tables come from the corresponding literal
values by continuity and density. The old demand is sound by reflexivity.

For any $v\in K$, the powers $v^\omega$ and $v^{\omega+1}$ agree on
every level here. Indeed every language at each level has an aperiodic
recognizer. To see this directly, Boolean operations use direct products.
For a marked product $L c R$ track the two morphism values and the set
of pairs of left and right values at all cuts around $c$. In a power
$w^n$ these pairs are the union over $p+q=n-1$ of the pairs from $w$
multiplied on the left and right by the corresponding powers of the
two values. Once both powers stabilize at exponent $m$, the union is
constant for $n\ge 2m+1$ by truncating $p,q$ at $m$. This proves the
claim inductively from the trivial base, including the $V_i$ tests.

Put $h=a^\omega$, $v=hb$, $x=v^\omega$. At $h$ the old singleton is
idempotent. The middle $a^{\omega+1}$ is allowed at every $i$, and
sandwiching it by $h$ gives the value $\mu a$, distinct from
$\mu h=1$. Thus the strict addition supplies $\{\mu a\}$ at $h$.
Multiplication by the old record at $b$, powers and closedness give
$$
 \{(\mu(ab))^\omega\}\in\Phi_i(Q,S)(x).
$$
This value accepts. Meanwhile $v^{\omega+1}$ is a $P_k$-upper witness
at $x$ with odd $b$ count. So the pair of this singleton and $\{1\}$
(in additive parity notation) belongs to the right side.

## A finite exclusion test

Restrict sources to the clopen language $U$ where all gaps have even
length and the total $b$ count is even. It contains $x$. In a finite
product of generators of the left side with source in $U$ and some
accepting old value, **each generator source has at most one $b$**.
Indeed every factor inherits the even-gap condition. A factor with
at least two $b$'s therefore takes every state to the sink. An old
generator uses precisely that transformation when nonempty, and an
addition can only use it or a sandwich beginning with it. Neither
can occur in an accepting product. These regular factor statements
extend to profinite factors by density and continuity.

For $k\ge2$, $P_k$ contains the Boolean combinations of the tests
for at least one and at least two $b$'s. Thus each generator's new
witness has exactly its source's $b$ count, since the old update
leaves the new demand unchanged or weakens it. The product's new
demand lies in $\{0\}$. This exclusion survives weakening and closure
because the forbidden rectangle is clopen.

Concretely, screen with the joint observer for the even-gap automaton
(swap the $b$ transitions from $E,O$ above) and $\nu$. In cells
accepting even gaps with parity zero the inner round has **zero** rows
containing both an accepting old value and new value $1$. The outer
decoration has such a row in the cell of $(a^\omega b)^\omega$.
Likewise a product realizing an accepting old value there on a word
with $n$ occurrences of $b$ needs at least $n$ generators. The gap
comes from taking limits of products of unbounded length.

## Aperiodic variant at $i=k=2$

On $\{a,d,b\}$ let the old automaton require a contiguous $aa$ in
each gap between consecutive $b$'s. Take $S,Q$ as before for its
syntactic morphism and let $T$ recognize the presence of contiguous
$bb$ by its syntactic morphism. Both languages are Boolean combinations
of marked products built from alphabet stars and $\{\varepsilon\}$.
In particular the bad gap language is
$A^* b (\{a,d\}^*\setminus A^*aaA^*) b A^*$.
The preceding power argument gives aperiodicity of the graph monoids.


Put $h=(ad)^\omega$, $x=(hb)^\omega$. At $h$ the middle $a$ is
allowed by $V_2$ since $a\le_{P_1}h$ (subsequence tests). The sandwich
$hah$ contains $aa$ while $h$ does not, so left and right contexts
$b$ distinguish their old values. The update is strict and supplies
the value of $hah$. Thus the old hull again has an accepting value at
$x$. Also $b\le_{P_1}x$, so polynomial insertion at the idempotent
$x$ gives $x\le_{P_2}xbx$. The latter contains $bb$.

Restrict sources to the clopen language avoiding both $aa$ and $bb$.
As before a generator with two $b$'s would force rejection already in
its unmodified source prefix. For each remaining generator every
$P_2$-upper witness has the same count of $b$'s, at most one, and
preserves emptiness and the first and last letters. Indeed the empty
word test belongs to $\mathrm{Bool}(P_1)$ and can be used at either end
of a marked product. Consequently no witness product contains $bb$,
even across empty factors. The same clopen exclusion proves strictness.

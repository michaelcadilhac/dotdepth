# Paperman III · Bounding all root edges in one induction

Implemented in §4.6 (now [§2 of the supplement](../clean-13/paperman-extra.tex)), source `39dfa379`,
following the [one-quotient induction](paperman-one-quotient-induction.md)
in source `7be45314`.
This concerns only its finite corollary. The proof of attainment at a
prescribed profinite root, the algorithm and the group extension do
not use that corollary.

The independent auditor recovered the simultaneous induction. The
student preferred it to restoring bounds successively, and preferred
the existing neighborhood argument at higher arity. The simultaneous
proof removes one induction at the cost of a stronger invariant.

The original student approved the implemented induction. A fresh student
read the expanded seven-page note and checked the final pages 4–6
in PDF `961e48cc`. The proof distinguishes the feasibility of a request
in $R(v)$ from its realization in $R(w)$ and keeps the same $\alpha$
for the shortcut test and the output.

## Original proposal

Keep the statement through “Imposing $(*)$ preserves derivability with
one position per root edge.” Replace the rest of the finite corollary by

> Keep the subtrees and $J$ fixed. At each node of an unrestricted
> derivation choose on every root edge $\rho$ a set $F_\rho\subseteq J_{\rho,c}$
> containing its entries. Choose on each edge any nonempty list of
> $F_\rho$-steps without forward $F_\rho$-shortcuts. Require one
> bounded derivation with the same $c$ and root entry realizing all
> these lists **together**, whatever their respective lengths.
> Start with diagonal singletons. At products multiply sets edgewise
> and split the lists as above. A merge on $\rho$ replaces only
> $F_\rho$ by $F_\rho\cup F_\rho J_{\rho,c}F_\rho$. Expand its list by the
> two-step argument, apply induction once, then merge the split pairs.
> Request $1\to m_\rho$ on every edge.

## Why this works

The choices are made from the leaves upwards, before any lists are
given. On each edge a list consists of steps in its chosen set, with
no forward shortcut in that set. Its length can differ from the number
of entries at the original node. Each list determines the multiplicity
on its edge in the bounded derivation. Only the quotient image and
root entry must remain unchanged.

* A diagonal leaf can be used at every required vector of multiplicities.
* At a product with images $a,b$, use
  $J_{\rho,a}J_{\rho,b}\subseteq J_{\rho,ab}$. For each edge, split all
  steps through the two sets at the children. A shortcut in either
  factor, completed with the other half of a step, would give one
  at the parent. Both child derivations have the same multiplicities.
* At a merge $c^2=c$, so $J_{\rho,c}$ is a semigroup.
  The enlargement includes every untouched entry and the new one.
  The two-step argument on this edge produces a list without forward
  shortcuts in its former set. Thus even the expanded list respects
  the bound. All other lists are unchanged. The premise derivation
  supplies all lists at once. The split pairs are consecutive, and
  merging each around its prescribed middle keeps $c$ unchanged.
  This uses the finite rule allowing arbitrary premise tuples.
* The final requests force the exact singleton entries on all edges.
  Throughout, the middles come from the original $J$ sets. There is no
  assertion that a finite derivation lifts to one profinite root.

## Why the same shortcut does not immediately settle attainment

The theorem at an exact root also has to preserve a prescribed old
tuple, including positions on edges of multiplicity greater than one.
The requests $1\to m_i$ for two entries of the same set already have
a forward shortcut. The finite proof gets to use one such request
per edge only because its conclusion has that shape.

Nor can separate solutions over one quotient class simply be combined.
On $\{a,b\}$ take the Rees quotient retaining alternating words of length
at most three, with all other words zero. Use this as both the input
morphism and the quotient, and a level-one edge to a leaf. The zero
class supports $1\to aba$ at $aa$ and $1\to bab$ at $bb$. A common
root would be a scattered subword of both $aba$ and $bab$. The only
possibilities are $\varepsilon,a,b,ab,ba$, all nonzero. Indeed any
root below a finite word of length three for $\mathcal W_1$ has
length at most three, as witnessed by the language of words of
length at least four. This example rules out a common representative
for all separate readings. It does not contradict attainment.

## Other approaches

* One can replace $\alpha$ by a clopen neighborhood $L$ and solve each
  factor $v$ in an exterior context $a,b$ with $avb\in L$. Exclude
  shortcuts at every $w$ with $awb\in L$. Solve the left factor first,
  then use the attained left readings to exclude shortcuts on the
  right. An idempotent neighborhood must still respect membership in
  $L$ in every context, which its syntactic congruence ensures. This
  trades the quotient for two context parameters and an order of
  solution.
* At an idempotent $h$ the diagonal $d$ alone cannot always supply the
  two flanks. With a level-one edge to a leaf and the first-letter
  monoid on $a,b$, take $h=a^\omega$. Then $R(h)=\{a,b\}$ but
  $dR(h)d=\{a\}$. The reading $b$ comes from $ba^\omega$.
  Products and merges confined to $h$ starting with diagonal entries
  miss it.

## A different proof at higher arity

Fix $\alpha$. Call a pair in the graph of $D_T$ good if it satisfies
the assertion modulo $\alpha$ for every eligible list of the given
length. This is an open condition. Within a fixed class and old tuple,
the absence of an output and the shortcut exclusions are fixed.
Each remaining failure is witnessed by a list of required readings
at the root, a closed condition. There are finitely many such lists.
The product argument gives multiplicativity.

In the Simon class $C$ of the note, let $a=(v,t)$ be good. All of
$aCa$ is good. Indeed put $F=R(v)$ and $B=R(h)$ for the idempotent
center $h$. Readings lie in $FBF$. Use the two-step argument with
$F\cup FBF$. If no step splits, use goodness at $a$. Otherwise use
exact induction at $v$, move the longer tuple to $h$ and merge there.

For the compact set $L$ of lower-height limits in $C$, the relation
$$
 \{(a,b)\in L^2 : aCb\text{ contains a bad pair}\}
$$
is compact and misses the diagonal. Separate its endpoints by a
finite quotient, using compactness. Within each resulting class $L_i$
the set $L_i\cup L_iCL_i$ is compact and good. Shorten products exactly
as in the note. This explains the role of the two matching ends.
It replaces the second neighborhood cover with a different finite
partition and still needs the shortening argument.

The audit gives a direct variant. Once $aCa$ is good, openness and
compactness of $C$ give a relatively clopen neighborhood $U$ of $a$
in $L$ with $UCU$ good. Take a finite cover. The manuscript gets such
sets directly by controlling $R$, so changing the proof saves little.

## Would chaining the requests let us use different flanks?

The final request is a singleton, and one can maintain
$x_{i+1}\in y_i K$ through products and two-step expansion. In a product,
each half of one request connects to the next through the omitted
half and the original connecting multiplier. A split inserts a
connecting middle. Nevertheless this restriction does not remove
the [local obstruction for different flanks](paperman-one-quotient-induction.md).

Act on the right on $\{0\}\cup\{1,2\}^2$. Take the identity, the five
constants $c_s$ and four transformations $e_{ab}$ sending $(i,a)$ to
$(i,b)$ and all other states to $0$. These form a ten-element monoid
$K$. Write $0=c_0$ and $c_{ij}=c_{(i,j)}$. Take
$B=\{0,e_{11},e_{12},e_{21},e_{22}\}$,
$F=\{0,e_{11}\}$ and $G=\{0,e_{22}\}$. Here $c_0$ is the zero of
$B$ only, since $c_0c_s=c_s$. The list
$$
  e_{11}\to e_{12},\qquad c_{11}\to c_{12},\qquad c_{21}\to c_{22}
$$
is chained via constants. All three steps use $e_{12}\in FBG$ and
there is no forward $B$-shortcut.

No such chained $B$-list has length four. Zero can only be the first
target, since every source reaches it. A constant target forces all
later sources to be constants. At most one nonzero constant target in
each row is possible, since reaching one reaches the entire row.
Before the constant tail, a nonzero matrix unit target forces every
subsequent matrix unit target into its row, again giving a shortcut.
So there are at most three targets, including when zero comes first.

Grant all tuples in $B^r$ for $r\le 2$ and only those in
$F^r\cup G^r$ at larger widths. This is closed under products,
deletion and merges around $B$, since $FG=GF=\{0\}$, $FBF=F$ and
$GBG=G$. Among $B$-readings every step forces $e_{12}$, so no
granted triple solves the list. This rules out deducing
the mixed-flank conclusion from these local grants and longer chained
lists alone. It concerns an abstract local argument, not the full
profinite construction.

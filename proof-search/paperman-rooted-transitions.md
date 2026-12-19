# Paperman III · Rooted transitions and a single loop test

Developed into [Paperman IV](../clean-13/paperman-transitions.pdf)
([source](../clean-13/paperman-transitions.tex)), including the group
extension and the additional finite comparison. The independent auditor
and student accepted the proof. See the
[comparison with III](../clean-13/paperman-iii-iv.md).

Alternative to [Sections 2–4](../clean-13/paperman-ideals.tex) for
automata. The [transition bound](paperman-transition-caps.md) holds
with comparison cap $|X_Q|$ on every premise tree $Q$.
The proof uses rooted transitions directly. No tuple of monoid elements
or powered action enters the construction.

The independent audit accepted the proof for the ordinary hierarchy.
The student preferred this version for separation from automata, and
the [single-product proof](paperman-interleaved-products.md) for a note
about monoid pairs. The [proof using projections](paperman-loop-merges.md)
also covers the group extension and gives the same ordinary recursion.

## The object and the rule

Through the attachment proof take $\mathcal W_k=\operatorname{Pol}(\mathcal V_k)$
for arbitrary quotienting lattices of regular languages, as in Section 4.
Give each vertex a finite nonempty state set and a transition morphism
from words to binary relations, extended continuously to profinite words.
Relations compose in reading order. Write $X_T$ for the product of the
state sets of the unfolded tree. All copies on one edge inherit the same
actions. Write $I_T$ for the identity relation and $A_T(b)$ for the
coordinatewise action of a letter or $b=\varepsilon$ on $X_T$.
A realization carries an arrow on $X_T$ when each vertex word carries
the corresponding component. We seek all such arrows on input trees.

Give each edge to $S$ a fixed cap, by default $|X_S|$, and allow any
positive multiplicity up to that cap. Existing caps persist under
copying and deletion. In particular deleting positions never spends
an increase on any other edge.

For separation of two languages given by NFAs without $\varepsilon$-edges,
take one level-$j$ edge of multiplicity one. Use the first automaton at
the root, the second at the leaf. The cap is the state count of the
**second** automaton. Nonseparation is equivalent to an arrow from a
pair of initial states to a pair of final states, by compactness as
in Section 1. This is a bound on positions, not a running-time bound.
The state spaces of subsequent calls are products.

Let $P_T(u)$ be the least simultaneous family of relations with closed
graphs in $(u,\text{arrow})$ containing $I_T$ at $\varepsilon$ and
$A_T(b)$ at each letter $b$, closed under
$P_T(v)P_T(w)\subseteq P_T(vw)$ and the following rule. On a root edge
$\rho$ of level $k$ to $S$ put
$$
 R_\rho(u)=\bigcup_{u\le_k z}P_S(z).
$$
Expand one position into two consecutive positions on that edge, within
the cap, giving $Q$. At $h^2=h$ take a **loop** in $P_Q(h)$ with states
$s,t\in X_S$ on these positions. If $s\to t$ belongs to $R_\rho(h)$,
replace the two loops by this arrow, keeping all other loops. The
result belongs to $P_T(h)$. Here and below a loop on a product requires
all coordinates simultaneously.

Each $R_\rho$ has closed graph by compactness and
$R_\rho(v)R_\rho(w)\subseteq R_\rho(vw)$ by compatibility. Every arrow
of $P_T(u)$ has root component carried by $u$ and each root position
belongs to its $R_\rho(u)$. Indeed these conditions are preserved by
all rules. In particular each arrow has a realization, by induction on
height.

## Projection, cuts and arbitrary merges

Retain a subsequence on each root edge, dropping empty edges. Each
projection belongs to the family of the reduced tree $C$, and at every
cut $u=xby$ belongs to
$$
                  P_C(x)A_C(b)P_C(y).
$$
Include the identity projection. As in Section 2, retain the rooted
arrows satisfying these assertions with respect to the original family.
For letters and the unit use identity arrows at either end as needed.
Products follow by equidivisibility, cutting in one of the factors.
At a marked cut the middle arrow uses that letter's action at **each**
retained vertex, with its own intermediate states. For limits use
openness of $(x,y)\mapsto xby$ and compactness, as in Section 2.

For a merge, a projection dropping the output position drops both
flanks. Otherwise project the premise keeping both flanks and merge
again, obtaining $q$. The two projections keeping just the left or
just the right flank instead give loops $L,R$ at the source and target
of $q$. If the cut of $h=hh$ lies in the first copy, split $L$ there
and use $Lq=q$. In the second copy split $R$ and use $qR=q$. Leastness
proves the assertion. In particular $P_C(xy)=P_C(x)P_C(y)$.

Thus at $h^2=h$, **any** arrow $p\in P_Q(h)$ allows the two flank
components $p_j,p_{j+1}$ to be replaced by the composable path
$p_j\,m\,p_{j+1}$ for $m\in R_\rho(h)$, keeping the other components.
Indeed $E=P_Q(h)=E^2$. Factor $p$ into enough $E$-steps to repeat an
interior state. Compressing the three nonempty pieces gives $L,i,V$
in $E$ with $i$ a loop. Merge $i$ around $V_j\,m\,L_{j+1}$, which
belongs to $R_\rho(h)$ by projection to the positions and $h^3=h$.
Precompose with $L$ dropping $j+1$ and postcompose with $V$ dropping
$j$. The desired endpoints agree in every coordinate.

## Attaching one edge

Add a new level-$k$ edge to $S$ at the root of $T$ with multiplicity
$n$ and cap $N=|X_S|$. Write $P_n$ for the enlarged family and $R$
for this edge. For all roots $u$,
$$
                         P_1(u)=P_T(u)\times R(u).
$$
The product on the right is coordinatewise. Projection proves inclusion
from left to right. More generally, fix an **arrow** $a\in P_T(u)$.
If $x_i\to y_i$ belong to $R(u)$ for $1\le i\le n$ and no
$x_i\to y_j$ with $i<j$ belongs to $R(u)$, then the combined arrow
$(a,(x_i\to y_i)_i)$ belongs to $P_n(u)$. Absence of these forward
shortcuts forces distinct targets, so $n\le N$.

We need just one observation about expansions. Let $F\subseteq B$ be
relations with $B^2\subseteq B$. Suppose every requested arrow is in
$F\cup FBF$ and there is no forward shortcut in **$B$**. Keep the
$F$-arrows and split each remaining arrow into two $F$-steps around
a $B$-step. The ordered $F$-steps have no forward shortcut in $F$.
Within a pair this follows by the choice to split. Between expansions,
the earlier prefix, shortcut and later suffix would give a $B$-shortcut.
No least closure formula for $F\cup FBF$ is needed.

Induct on the sum of the remaining increases on all root edges,
including $N-n$. The induction hypothesis is exact at **all** roots.
Fix a target $u$. Closed graphs and finitely many arrows give a clopen
neighborhood of $u$ on which $R$ and every $P_r$ for $1\le r\le N$
are contained in their respective values at $u$. Choose a finite
quotient $\alpha$ recognizing this neighborhood.

For $(v,a)$ with $a\in P_T(v)$ require that for **every** list of
$n$ arrows in $R(v)$ there be some $w$ with $\alpha(w)=\alpha(v)$
giving either a forward shortcut in $R(w)$ or the combined arrow with
the **same** $a$ in $P_n(w)$. A shortcut alone suffices. At $v=u$
this implies the exact claim by the choice of $\alpha$.

### The path monoid

Form $X$ from the closed graph of $P_T$ by composing matching arrows
and multiplying roots. Give mismatched products an absorbing zero and
adjoin a global identity, both isolated. The arrows at $\varepsilon$
include the identity at each individual state. They are separate from
the global identity. This is a profinite monoid. Indeed it is compact
and the finite morphisms recording a finite quotient of the root and
the two endpoints, with zero and identity kept separate, distinguish
its elements.

The letters, local identities, merge outputs and two isolated elements
form a compact generating set in the topological sense. Compactness
uses the closed loop and middle conditions and finitely many expansion
choices. For generation, restricting the family at $T$ to the arrows
in this closed generated monoid preserves every rule, so use leastness.

Let $G$ contain the two isolated elements and the pairs satisfying the
requirement modulo $\alpha$. It is open since near each pair the arrow
and quotient image stay fixed and $R$ can only lose arrows.

For $b$ a letter or $\varepsilon$,
$$
                     R(vbw)=R(v)A_S(b)R(w).
$$
For the forward inclusion split each upper word at $b$ with flanks
above $v,w$ by compactness and closure of $\mathcal W_k$ under marked
and unmarked products, as in Section 4. Then use the cut property of
$P_S$. The converse uses compatibility, products and the generators.

Take two pairs in $G$ with roots $v,w$ joined by an $A_T(b)$-arrow.
Split each request along $x_i\to z_i\to z'_i\to y_i$ in the displayed
product. A shortcut on either side extends across the original letter
and opposite flank, moving just the shortcut side's root. Otherwise
compose the joint arrows, using all the chosen letter transitions in
the middle. This proves product closure for $b=\varepsilon$.

At $\varepsilon$ solve the requirement for each local identity. If
there is no shortcut use the expansion observation with $F=I_S$,
$B=R(\varepsilon)$. Start with the local identity at the expanded
multiplicity and merge the split pairs, using arbitrary merges after
the first. The marked product argument now gives the letters. For
an old merge at $h$ with no shortcut in $R(h)$, apply exact induction
to the old expanded premise, which spends one old increase, keeping
the $n$ new arrows. The arbitrary merge property restores the old
output while preserving every new arrow.

### The local check

Apply the open submonoid criterion of Section 4. The two isolated
idempotents are immediate. Every other idempotent is $(h,a)$ with
$h^2=h$ and $a$ a loop. Near it fix $a$ and $\alpha(h)$, requiring
$R$ and every $P_r$ to stay within their values at $h$. Take
$(v,a)\in G$ and $(w,a)$ in this neighborhood. For a list at
$(vwv,a)$ put $F=R(v)$ and $B=R(h)$. A $B$-shortcut works at $h$
since $\alpha(vwv)=\alpha(h)=\alpha(v)$. Otherwise
$$
                         R(vwv)\subseteq FBF,\qquad B^2\subseteq B .
$$
Expand as above. With no split, use $(v,a)\in G$. With a split, the
longer list fits the cap and spends at least one increase. Exact
induction at $v$ gives the combined arrow, hence also at $h$ by the
neighborhood choice. Merge the split pairs there using their chosen
$B$-steps. This proves the local condition, so $G=X$ and attachment
follows. At a leaf the family is the given transition morphism by
density and continuity. Successive attachments therefore give exactly
the realization arrows on input trees with their default caps. This
last conclusion requires adequate caps on the original edges. The
attachment proof itself permits arbitrary inherited caps.

## The recursive test

For the ordinary hierarchy with trivial base compute
$U_T=\bigcup_u P_T(u)$ by reflexive transitive closure of the letters
and the following arrows. This suffices by topological generation and
finiteness of the arrow set. For each expansion $Q$ above, ask for a
loop on $X_Q$ with flank states $s,t$, together with the middle arrow
$s\to t$ on $X_S$. At level one query only $U_S$. Every choice of
premise states gives a loop at $\varepsilon$ by the identity rule,
and $\varepsilon\le_1 z$ for every $z$.
At level $k>1$ query the joint arrow in the tree formed by attaching
$Q$ to $S$ by one level-$(k-1)$ edge of multiplicity one and cap
$|X_Q|$, calculated **after** expanding $Q$. Only the fresh edge
receives this cap. Keep all inherited actions and caps unchanged.
Return the loop with its two flank coordinates replaced by
$s\to t$. Termination is Section 3's argument with the fresh cap on
the comparison edge.

For $k>1$ attachment gives the loop at $v$ and the middle at $z$
with $z\le_{k-1}v$. Every actual merge passes by complementation.
Conversely put $h=v^\omega$, $r=v^{\omega-1}$ and $q=rzh$. Then
$q\le_{k-1}rvh=h$ and $q=hqh$, so the unmarked-copy argument of
Section 2 gives $h\le_k q$. The entire loop persists at $r$ and $h$
by powers and closedness. Its left and right flank loops there compose
with the middle to give
$$
                s\to t\ \in R_\rho(r)R_\rho(z)R_\rho(h)
                \subseteq R_\rho(q)\subseteq R_\rho(h).
$$
Thus the rule at $h$ gives exactly the tested arrow.

The loop test eliminates simultaneous copies of a **premise action**.
It leaves simultaneous **positions** in the attachment proof. Even
for the two-state automaton with $a$ interchanging $0,1$, take
a single level-one edge to that leaf at root $\varepsilon$. The
requests $0\to1$ and $1\to0$ are separately feasible, with distinct
sources and targets. With two positions the cap
is exhausted and only diagonal word actions are generated, so these
requests cannot hold together at $\varepsilon$. The example excludes
unrestricted combination of single-position witnesses. The proof above
only combines lists without forward shortcuts.

## How the two proofs are related

At a fixed root the [interleaved product](paperman-interleaved-products.md)
has a concrete interpretation. Regard a relation $F$ on $X$ as a set of
matrix units, with incompatible products zero. For a feasible list of
arrows $(x_i,y_i)$ take
$$
                  d_i=(y_i,x_{i+1}),\qquad m=(x_1,y_n).
$$
In a product $p_1 d_1 p_2\cdots d_{n-1}p_n=m$ with $p_i\in F$,
composability forces $p_i=(x_i,y_i)$. Removing a maximal consecutive
run of separators $d_i,\ldots,d_{j-1}$ forces the arrow $(x_i,y_j)$.
Conversely a forward shortcut permits precisely this deletion, since
the other requests are feasible. Thus minimality under deletion is
equivalent to absence of forward shortcuts here. The prefix products
ending at the $p_i$ are $(x_1,y_i)$, giving the bound $|X|$.

Feasibility at this same root is essential to the converse. In the
proof modulo $\alpha$, a shortcut may occur at another root where
some other request fails. It need not supply a shorter product there.

## Agreement at each root

For a fixed tree with the same caps on both sides, even at auxiliary
multiplicities, the families in the [tuple proof](paperman-loop-merges.md)
and in the direct proof satisfy
$$
                   P_T(u)=\bigcup_{p\in D_T(u)} A_T(p),
$$
where $M$ is the joint transition image and $A_T(p)$ is the product
action of the tuple. The right side has closed graph and respects the
unit, letters and products. For a loop merge at $h$, power a witnessing
tuple to $\omega$. All specified loops persist and $h^\omega=h$.
Apply the tuple rule, using the selected middle arrow. Leastness gives
the inclusion from left to right.

Conversely retain just the tuples whose every arrow belongs to the
left side, simultaneously on the trees involved. Unit, letters,
products and limits preserve this condition. A transition through a
merged entry splits at two intermediate states into a left flank,
a middle and a right flank. These specify a premise arrow and a
middle arrow. The arbitrary merge property at $h$ gives the desired
output in $P_T(h)$. Leastness gives the other inclusion.
This identity concerns generated tuples. It does not assert that
arbitrary repeated-position realizations are generated.

# Paperman III · One loop per premise coordinate

This sharpens the algorithm in [Separation by transitions of finite
automata](paperman-transition-caps.md) for [Paperman III](../clean-13/paperman-ideals.tex).
An individual transition of an idempotent relation may use an entrance,
a loop and an exit. **Only the loop needs to enter the lower comparison.**
The entrance and exit come from deleting one flank each in the original
premise. To keep the middle transition between the two loop states, use
the entire merged entry as the new middle witness.

The independent audit verified the ordinary algorithm and the group
extension below. See the [direct transition proof](paperman-rooted-transitions.md)
for a route to the ordinary algorithm that avoids tuple monoids even
in the proof.

## The ordinary hierarchy

Use $\mathcal W_0=\{\varnothing,A^*\}$ and
$\mathcal W_k=\operatorname{Pol}(\operatorname{co}\mathcal W_{k-1})$.
Give each edge a fixed positive cap on its multiplicity. Keep the
rooted family $D_T(u)$ of Section 2 with these caps. Root projections
retain subsequences of positions, deleting an edge when none remain.
They preserve the levels, caps and whole subtrees on retained edges.
We allow the identity projection. The deletion and splitting arguments
of Section 2 apply with these conventions.

As in the [transition note](paperman-transition-caps.md), give each
vertex of the unfolded tree a relational action of $M$ on a finite
nonempty state set, with the unit acting by the identity.
Write $A_T$ for the product action of $K_T$ on the product state set
$X_T$. The desired relation is
$$
 P_T=\bigcup_u\ \bigcup_{t\in D_T(u)} A_T(t).
$$
One tuple witnesses the whole transition. We use the attachment lemma
from that note. For a new edge of multiplicity one to $Q$, with cap
$\min(|K_Q|,|X_Q|)$, it preserves the old tuple exactly and realizes
one specified transition of $Q$ at a comparable root. The cap $|X_Q|$
alone also works. Inherited caps remain fixed, even on copies.

### Algorithm and theorem

Start a graph on $X_T$ with the diagonal letter transitions. Apply the
following rule at every position of every root edge $\rho$ of level $k$
to $S$ whose multiplicity is **strictly below its cap**.
Write states of $T$ as $(c,x)$ with $x\in X_S$
at this position and $c$ on all remaining coordinates, including the
root. Put $Q=T^+$, replacing the position by two consecutive positions
with the same actions. On $S$ use the actions of the chosen position.

Add the edge
$$
                   (c,x)\longrightarrow(c,y)
$$
under the following conditions.

* For $k=1$ ask only for $x\to y$ in $P_S$.
* For $k>1$ attach $Q$ to the root of $S$ by a fresh edge of level
  $k-1$ and multiplicity one, with the cap above. Call the result $S'$.
  Ask for the single transition
  $$
             \bigl(x,(c,x,y)\bigr)\longrightarrow
             \bigl(y,(c,x,y)\bigr)
             \qquad\text{in }P_{S'} .
  $$

**Theorem.** Reachability, including paths of length zero, is exactly
$P_T$ for every capped tree and choice of actions. The only recursive
calls are to $S$ at level one and to $S'$ at higher levels. These are
among the moves of the termination proof in Section 3. The latter
allows arbitrary finite counts on fresh edges. Thus induction over
calls is legitimate. Assume the called relations are exact.

### Every added edge comes from an actual merge

At level one take the unit premise at $\varepsilon$. Every middle
root $z$ satisfies $\varepsilon\le_1 z$. At higher levels the attachment
lemma and taking tuples apart identify the test exactly with
$$
 d\in D_S(z),\quad p\in D_Q(v),\quad z\le_{k-1}v,\quad
 x\xrightarrow{A_S(d)}y,\quad
 (c,x,y)\xrightarrow{A_Q(p)}(c,x,y).
$$
The comparison points from the middle to the premise. The tuple $p$
need not be idempotent. Put $h=v^\omega$, $r=v^{\omega-1}$, $w=rzh$.
Then $w\le_{k-1}rvh=h$, so $h\le_{\operatorname{co}\mathcal W_{k-1}}w$.
Since $w=hwh$, the unmarked-copy argument of Section 2 gives $h\le_k w$.

Write $e,f$ for the flanks of $p$ and
$R(u)=\bigcup_{u\le_k s}D_S(s)$. Products and limits give
$p^{\omega-1}\in D_Q(r)$ and $p^\omega\in D_Q(h)$. Taking tuples
apart and multiplying yields
$$
 e^{\omega-1} d f^\omega\in R(r)R(z)R(h)
                 \subseteq R(w)\subseteq R(h).
$$
Merge $p^\omega$ around this element at $h$. The loop on $(c,x,y)$
survives every positive power, including both limiting powers. Thus
the merge realizes $(c,x)\to(c,y)$. Every graph edge therefore has a
witness, and products and the unit give reachability $H\subseteq P_T$.

### Why the entrance and exit cost no calls

For an idempotent relation $E$ on a finite set, any $a\xrightarrow E b$
factors as
$$
 a\xrightarrow E c\xrightarrow E c\xrightarrow E b .
$$
Take a sufficiently long path using $E^n=E$, repeat an interior state,
and compress the three nonempty pieces.

Fix the target $T$, its actions and the graph above. Restrict the
simultaneous rooted family on **all** capped trees $B$ to pairs
$(u,t)$ with $t\in D_B(u)$ such that for every root projection $\pi:B\to T$,
$$
                        A_T(\pi t)\subseteq H .
$$
If no such projection exists there is no condition. Unit and letters
qualify. Projections respect products, $H$ is transitive, and limits
preserve the condition because tuple monoids are finite.

Consider a rooted merge with premise in the restricted family, and
project its output to $T$. If the merged position disappears, drop
both flanks in the premise. Otherwise keep both, obtaining a projected
idempotent premise $p\in D_Q(h)$ with $h^2=h$. Indeed the retained
flanks stay adjacent, and $Q$ is legal since its multiplicity on
$\rho$ is at most that of the original premise with the **same cap**.
In particular the projected output is strictly below that cap.
Deletion in the original family gives membership in $D_Q(h)$.

Write $p=(t,e,f)$ and let the original middle be $d$. The projected
output is $(t,edf)$. Both $(t,e)$ and $(t,f)$ are projections of the
original premise to $T$. Hence their transitions already belong to $H$.
For any transition of $(t,edf)$, factor its unchanged part through a
loop $c$ of the action of $t$. Split its chosen position as
$$
       a\xrightarrow e s\xrightarrow d s'\xrightarrow f b ,
$$
where labels denote their actions. Factor the first and last steps
through loops $x$ of $e$ and $y$ of $f$, respectively. Thus $p$ loops
at $(c,x,y)$ and $x\xrightarrow{edf}y$.

Crucially, $e,d,f\in R(h)$, so $d'=edf\in R(h)$ by $h^3=h$.
Choose $z'$ with $d'\in D_S(z')$ and $h\le_k z'$. Since
$\operatorname{co}\mathcal W_{k-1}\subseteq\mathcal W_k$, this gives
$z'\le_{k-1}h$. At $k>1$ the **same** $p$ and this $d'$ witness the
lower query by attachment. At $k=1$ the transition of $d'$ suffices.
Consequently the original transition factors as
$$
 (a_0,a)\xrightarrow{(t,e)}(c,x)
       \longrightarrow(c,y)\xrightarrow{(t,f)}(b_0,b)
$$
with a graph edge in the middle and both exterior transitions in $H$.
The restriction is closed under merges. Leastness and the identity
projection give $P_T\subseteq H$, as required.

This equality concerns reachability. For example let a letter act by
resetting $0,1$ to $1$, and use a single level-one edge of cap two.
The diagonal premise and middle at $a^\omega$ give an actual merge
moving the root from $0$ to $1$. Every added merge edge fixes the root
state. The procedure therefore need not list all individual merge
transitions. At the input it decides separation with the state bound
of the transition note. At each higher comparison the new cap can use
$|X_Q|$ in place of the previous $|X_Q|^3$ (or $|X_Q|^2$ for functions).

## Separate extension to group bases

For $\mathcal W_0=\mathcal G$ and $\mathcal C=\mathcal G$ in Section 5,
label each diagonal letter edge by its letter and each added merge
edge by $\varepsilon$. At level one require a transition of $S$ at a
neutral root. The unit premise still works by the unmarked-copy
argument. At higher levels keep the joint test above.

Here is the extra invariant needed to implement the neutral test.
For states $a,b$ let $L_{a,b}$ be the regular language of path labels
from $a$ to $b$. The group classes of roots witnessing $a\to b$ are
exactly those met by $\overline{L_{a,b}}$. Indeed each path lifts to a
product at a group-equivalent root since the added edges have
idempotent roots. Compactness gives this direction for limits. In the
leastness proof require every projected transition $a\to b$ at $u$ to
have a label in $\overline{L_{a,b}}$ agreeing with $u$ on $\mathcal G$.
Products concatenate labels, and compactness and closed agreement give
the limit step. In the merge factorization the exterior labels both
agree with $h$, and the middle edge is silent. Their product agrees
with $h^2=h$. The middle root $z'$ is neutral since $h\le_k z'$ and
$\mathcal G$ is Boolean and contained in $\mathcal W_k$. This proves
the invariant. The Section 5 oracle for separation of $\{\varepsilon\}$
from $L_{a,b}$ now decides neutrality.

For the additional lattice $\mathcal C$ of Section 5, join its finite
observer $\delta$ to $\mu$. In each query add to the roots of $Q$ and
$S$ a right regular action of the observer, asking for $1\to s$ and
$1\to t$, respectively, alongside their usual transitions. Require
$s^2=s$ and $s\preceq sts$. Use the enlarged action when setting the
fresh comparison cap. At level one this requires **both** an independent
call to $Q$ for the loop and $s$, and the neutral call to $S$ for the
middle and $t$. The move to $Q$ spends the same available increase.

Indeed at higher levels $w\le_{k-1}h$ gives neutrality of $w$, and
$\delta(h)=s,\ \delta(w)=sts$ give $h\le_{\mathcal C}w$. At level one
first power the premise to $(h,p^\omega)$ and use $w=hzh$, neutral
with the same observer value $sts$. In either case $h\le_k w$ follows
as in Section 5, and the original loops survive powering. Conversely
the actual $h,z'$ used above satisfy $h\le_{\mathcal C}hz'h$ and
$hz'h$ is neutral, so their observer values pass the test. The path
invariant is unchanged. These extra observer actions record exact
finite values only for the additional comparison.

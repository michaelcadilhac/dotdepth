# A single binary operation suffices

Work in the setting of [the group construction](direct-groups.md).
Write $K=\widehat{A^*}$, $P_i=\mathrm{Pol}(V_i)$, $V_1=C$ and
$V_{i+1}=\mathrm{Lat}(C\cup\mathrm{co}P_i)$. We use its group projection
$\pi$, regular identity test and finite observer $\delta$ deciding the
$C$ comparison on the identity fibre by (I). The trivial group and
trivial base include pure order. We use polynomial insertion, cut transfer
and the finite forest bound as in [Section 1](direct-proof.md).

A relation $R$ assigns downsets of a finite ordered monoid to points
of $K$, with closed graph. A target contains the unit at $\varepsilon$,
admits products and admits cuts (a label on a product is dominated by
a product of labels on the prescribed factors). Sources for closed
generation need only the unit and cuts. Intermediate relations can be
arbitrary. Write $[R]$ for the closed product hull with weakening.
For a target $S$ put
$$
 D_i^S(x)=\bigcup_{x\le_{P_i}y} S(y),\qquad
 (R\uparrow_i S)(x)=\{(r,F):r\in R(x),\ F\subseteq D_i^S(x)\}.
$$
Here $F$ ranges over downsets with downward setwise product. Closedness
follows by compact projection. We have $D_i^S(xy)=D_i^S(x)D_i^S(y)$
by transferring cuts of the lower word and cutting in $S$, with the
reverse inclusion by multiplication. Thus the operation preserves the
unit, cuts and products whenever present in $R$. For cuts use the full
downsets at the factors.

## Interface and two lemmas

* At depth zero, for any finite morphism $\beta$ give regular traces
  $B_{c,r}$ satisfying
  $\pi(\overline{B_{c,r}})=\{\pi x:\beta x=c,\ r\in R(x)\}$.
* At depth $i>0$, given a finite tuple $S$ of depth-$(i-1)$ targets,
  give a depth-$(i-1)$ presentation of $R\uparrow_i S$. All components
  use **the same level** $i$. Each component has its own demand at
  the common $x$. An empty tuple just restricts depth.

We prove generation for this interface first. The last section reduces it
to **one target** per operation. The tuple version has the shorter proof
because two tuples at one level concatenate. Below, $D,F,J$ and their
operations are componentwise. A slot $r$ specifies a label in one
component $S_a$ and every test of that slot uses only that target.

Finite unions, arbitrary finite changes of labels by a relation
(with downset output), and adjoining a finite observer as a label
ordered by equality preserve depth. At zero use unions or a joint
observer. Above zero all commute with decoration, up to permutation.
A label change need not preserve the monoid structure. Check target
properties separately when needed. Weakened products also preserve
depth. At zero concatenate traces over factorizations, since projection
of a clopen product gives the product of the projections. At positive
depth use multiplicativity of $D$ and weaken from the full two factor
values. This gives equality even for demands that are not products.

Relations on the empty word and letters with known labels have every
depth. Start with literal traces. At step $i$ restrict each supplied
target $S$ to zero. For $i\ge2$ look up its labels at the given literal by an isolating observer, since
$\mathrm{Bool}(P_1)$ isolates finite words. At $i=1$ compute
$E=D_1^S(\varepsilon)$ by the identity test on the traces of $S$ at
$\delta$-values $d$ with $\delta\varepsilon\preceq d$. Insertion at
the unit gives $\varepsilon\le_{P_1}y$ iff $\varepsilon\le_C y$.
For a letter $a$ use $E S(a) E$, by transferring marked cuts with
positive $C$ neighbourhoods of the empty flanks and using compactness.
The result is again a finite literal relation with known labels.

**Keeping the same depth.** For $1\le k\le n$, a depth-$n$ relation $R$
and a tuple $S$ at depth $k-1$, we can present $R\uparrow_k S$ at
**depth $n$**. Induct on $n$. Given the next tuple $T$ at depth $n-1$,
if $k=n$ use $R\uparrow_n (S,T)$ directly. If $k<n$ first form
$R\uparrow_n T$ and apply induction at $n-1$ with $S$. Decorations
commute because they leave the source point unchanged.

**Local replacement.** Write $\equiv_k$ for agreement on $P_k$ and
$\equiv_0$ for equality under $\pi$. Suppose for every $\beta$ we can
construct a depth-$k$ relation $E_\beta$ realizing exactly the same
triples
$$
 (\beta x,r,[x]_{\equiv_k})\qquad (r\in E(x))
$$
as $E$. Then $E$ has depth $k$. At zero use the traces of $E_\beta$
at $\beta$. Otherwise $E_\beta\uparrow_k T$ serves for
$E\uparrow_k T$ one level lower, since $D_k^T$ is constant on
$\equiv_k$ classes and $\equiv_k$ refines $\equiv_{k-1}$. Apply
induction. This permits a different finite construction for each
observer, including observers outside the test classes.

## Exact additions

Fix $i\ge1$, a target $Q$ and a target tuple $S$, all at depth $i-1$.
Suppose the labels $t=(l,F)$ of $Q$ satisfy $F\subseteq D_i^S(h)$ at their sources $h$.
Write
$$
 J_a(H)=\bigcup_{H\le_{V_i} z} S_a(z),\qquad
 t[J]=(l,F\cup FJF).
$$
Let $C_S(Q)$ consist of the weakenings of all strict updates $t[J(H)]>t$
at $H^2=H$, $t^2=t\in Q(H)$. It is closed by allowing any subset of
the finitely many middles witnessing a strict update. It is sound by
insertion and multiplication of upper witnesses.

**Claim.** $C_S(Q)$ has depth $i-1$. The key equality, with extra coordinates
grouped into $l$, is
$$
 C_S(Q)\uparrow_k T=C_S(Q\uparrow_k T).                         \tag{1}
$$
Indeed at an idempotent source $H$ the full value $D_k^T(H)$ is
idempotent. Use that value in the old label on the right, then weaken
to any requested demand. Conversely forget the extra coordinate in
the idempotent old label and keep its demand at the same $H$.
Strictness concerns only $F$. To prove the claim at successive depths
$k=1,\ldots,i-1$, keep $Q\uparrow_k T$ at depth $i-1$ by the first
lemma and apply the claim at $k-1$ to that target. It remains to give
the zero-depth computation.

For each idempotent $t$ and idempotent $\beta$-value $c$ collect in
$J^*$ the labels $r$ satisfying
$$
 t\in Q(h),\quad \beta h=c,\quad r\in S_a(z),\quad
 h\le_{V_i} z,\quad \pi h=\pi z=1                              \tag{2}
$$
for some $h,z$. At $i=1$ test the two identity traces independently
using $(\beta,\delta)$ on $Q$ and $\delta$ on $S_a$, requiring
$\delta h\preceq\delta z$. At $i>1$ adjoin $(\beta,\delta)$ to $Q$
and restrict to depth $i-2$, obtaining $Q'$. Form $S_a\uparrow_{i-1}Q'$
and test at depth zero for identity with $\delta$-value $d'$, label
$r$ and demand containing $(t,c,d)$ for some $d\preceq d'$. This
gives $z\le_{P_{i-1}}h$, hence equal group values. Condition (I)
supplies precisely the other comparison in $V_i$.

If $t[J^*]>t$, emit this label and its weakenings at $c$ with trace
$\{\varepsilon\}$. All actual generators are covered since idempotents
map to group identity and $V_i$ contains the Boolean group tests.
For the converse take one witness per passing label, multiply their
$h$'s to $w$ and put $H=w^\omega$. Strictness ensures a nonempty
product. This retains $t,c$. At each occurrence $w=u h v$ write
$H=(w^{\omega-1}u)h(vw^\omega)$. Both flanks carry $t$ by closed
products. Replace them by actual $P_i$ uppers in $S_a$ of any labels in $F_a$
and replace $h$ by its $z$. All three replacements increase in $V_i$,
so $FJ^*F\subseteq J(H)$. Since $F^2=F$, the actual update at $H$
dominates the emitted one. This proves the claim including its trace.

## Generation and strict queries

Generation at zero uses paths from the unit in the finite observer and
label monoid with edge languages the traces, accepting final labels
dominating the desired label at the exact observer value. For a fixed
path the projected closures multiply. Over all paths take the closure
of their union in the group image, which commutes with compact
projection and gives exactly the projected closed hull. Closed generation
preserves cuts by refining a proposed cut against the factor boundaries
and passing to limits, as detailed in [Exact projections](exact-burst.md).

Suppose generation is known through $i-1$. Given $B$ at depth $i$
and target tuple $S$ at depth $i-1$, we need $E=[B]\uparrow_i S$ at depth
$i-1$. For any $\beta$ adjoin it to $B$ as a label to get $B'$. Form
$$
 Q_0=[B'\uparrow_i S],\qquad
 Q_{n+1}=[Q_n\cup Q_n C_S(Q_n) Q_n]
$$
using weakened products. These are depth-$(i-1)$ targets by induction
and the claim. For cuts inside a new generator refine against $H=HH$,
keep the update on the intact copy and cut the other at its old label.
The update absorbs the old label on both sides. The padding handles
cuts outside that generator. Soundness and the underlying $[B']$
labels persist throughout.

Use the maximum strict two-sided ideal depth $b$ in the label monoid
including $\beta$. Erase the observer coordinate from $Q_b$ to obtain
$E_\beta$. Apply the [finite cover lemma](one-forest.md) with atoms
$B'$, targets $S_a$, lower class $V_i$ and $W=P_i$. Its initial
relation is exactly $Q_0$, since the full sets $D_i^{S_a}$ at each
atom generate all their weakenings. The lemma's internal application
gives, for every record in $E$ at $x$, that record in $Q_b$ with
observer coordinate $\beta x$ at a source agreeing with $x$ on
every $V_i$-test. For $i>1$ the complements of all $P_{i-1}$ tests
belong to $V_i$. For $i=1$ the Boolean group tests belong to $V_1$.
Thus the replacement source is equivalent to $x$ under
$\equiv_{i-1}$. Soundness gives the other inclusion of triples.

Local replacement now proves generation at depth $i$. In particular
the observer must enter **before** fixing the ideal bound. No one
$Q_b$ independent of $\beta$ is asserted to coincide with $E$.

For the expansion at level $j$, generate the graph of $\mu$ and
the weakened diagonal at depth $j-1$. Use the same padded additions
with $i=j$ and graph target to obtain each required old row at depth
$j-1$. For a strict output slot use (2) directly with its prescribed
observer. Failure gives a $V_j$ separator of the identity-fibre old
domain from the whole middle row, because comparison would force the
middle into the identity fibre. Enumerate separators and check
containment by zero-depth traces at the joint observer with a recognizer
of the candidate. On success in (2) the one-occurrence flank argument
above gives the update in the exact cell. Powering the gap witness
puts it in the identity fibre. Thus the [literal application of the same finite cover lemma](one-forest.md#literal-use-and-effectiveness)
constructs the output expansion with [the group schedule](direct-groups.md#effective-schedule-for-the-output-expansion). For a nontrivial group this decides the restricted
query (2), without claiming the unrestricted comparison.

## Reduction to one target

Define binary depth by allowing exactly one target, itself presented in
the binary sense, at each positive depth. All the elementary finite
operations above work unchanged. Binary depth can still be restricted.
Use the unit-only target on $\{\varepsilon\}$ one depth lower and
erase the extra label, since the empty demand is always available.
This and the literal construction follow together by induction, as
the literal computation only restricts targets of smaller depth.

The two presentations convert effectively in both directions by
induction on depth $n$. To convert from tuples to binary, convert the
supplied target at depth $n-1$, use a singleton tuple and convert the
answer back. In the other direction, an empty tuple uses restriction
and induction. For a nonempty tuple convert its targets to binary
depth $n-1$ and merge them as follows.

Form a target $U$ from disjoint tagged copies of their
label monoids, with a fresh identity and zero. Cross products are zero.
Keep the local orders and make both new elements incomparable with
all other elements. Carry the old tagged labels at each word, zero
everywhere, and the new identity only at $\varepsilon$. This is an
ordered monoid and a target. For cuts of zero use two zeros, and
$xy=\varepsilon$ forces $x=y=\varepsilon$. It has depth $n-1$ by
finite unions and relabeling, using generation of the trivial graph
from literals at tuple depth $n-1$ and conversion by induction for
the everywhere-zero row.

Form $R\uparrow_n U$ at depth $n-1$ and split its demand into its
tag restrictions, discarding both new elements. The result is exactly
the required tuple decoration. Each tag has its original upper labels,
and the tagged union of the allowed downsets is an allowed downset,
even if some are empty. Splitting is used only as a finite relabeling.
The separately defined tuple decoration supplies the product and cut
laws. In particular no intersection of independently presented domains
at a common word is required.

Finally convert this depth-$(n-1)$ answer back by induction.
There is no circular dependence. Tuple generation was proved without
the conversion. Equivalently the binary proof uses the tagged merge
only in the equal-level case of the first lemma, with generation
available one level lower.

The binary interface eliminates lists from the definition. Equation
(1) folds the extra idempotent demands into the old label $t$ in
the addition proof. This need not reduce the enumeration. The input
still supplies a procedure for a variable target, and the
conversion recovers simultaneous requests. Thus this reformulation
does not establish a weaker computational hypothesis.

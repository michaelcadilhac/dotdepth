# Attainment with bounded lists throughout

Research note for [Paperman III](../clean-13/paperman-ideals.tex), source version 71b0979d.
Assume Sections 1–3, including the normal form and the easy inclusion. We use the
original algorithm and bound. The proof also applies to the quotienting lattices
in the opening of Section 4.

Fix the new edge of level $k$ to $S$. Write $T[n]$ for $T$ with that edge of
multiplicity $n$ at the root, $K=K_S$, $N=1+\binom{|K|}{2}$ and
$R(u)=\bigcup_{u\le_k v}D_S(v)$. We want
$$
t\in D_T(u),\quad m\in R(u)
\quad\Longrightarrow\quad (t,m)\in D_{T[1]}(u).
$$

**Idea.** The proof can trade more choices of readings for a shorter list.
Assign to each nonempty $P\subseteq K$
a length $b(P)$ between $1$ and $N$. We will guarantee every list of up to
$b(P)$ entries of $P$, repetitions allowed. When a merge enlarges an idempotent
set of choices, the required list length drops by at least one. This pays for
the extra input position *before* making the merge.

## 1. A merge at an idempotent root

Strengthen deletion in Section 2 of Paperman III. One may retain any subsequence
on a root edge, erasing the edge for the empty subsequence. In that induction, if the
merged position survives, keep both inputs and merge at the shifted index.
Otherwise delete both and take the $\omega$-power of what remains. Products and
limits commute with deletion.

**Splitting.** For every tree $U$ under the cap, $D_U(xy)=D_U(x)D_U(y)$.
Use the original normal form, inducting on remaining root increases. The unit
and letters split. For an output $t$ of a merge on $p$ at $h=h^2=xy$, let
$p_L,p_R$ keep respectively the left and right flanks. Then $p_Lt=t=tp_R$
by $p^2=p$. Equidivisibility applied to $xy=hh$ gives, for instance,
$h=xw$, $y=wh$. Split $p$ at $x,w$ by induction, project to $p_L$ and
multiply the second factor by $t$. The other case uses $p_R$.
Products split by equidivisibility, limits by openness of multiplication
and compactness, as in Section 4.2 of Paperman III.

For any root edge $\rho$ of level $j$ to $S_\rho$ put
$R_\rho(x)=\bigcup_{x\le_j y}D_{S_\rho}(y)$. This has compact graph and
$R_\rho(xy)=R_\rho(x)R_\rho(y)$. Indeed the upper witnesses split at the
prescribed cut, by compactness applied to concatenations of finite intersections
of languages containing the two factors in their closures. Polynomial closure
allows ordinary as well as marked concatenation. Indeed $UV$ is the union
of $(Ua^{-1})aV$ over letters $a$, with $V$ added when $\varepsilon\in U$.
Now use splitting of $D_{S_\rho}$.
In particular these facts hold for $R$.

**At $h=h^2$ we can merge any $p\in D_{U^+}(h)$ around any $m\in R_\rho(h)$.**
Here $U^+$ has one more position on $\rho$ than $U$, still within the cap.
By splitting, $B=D_{U^+}(h)=B^2$. For any finite set $B=B^2$ in a monoid,
$B=B I(B) B$ where $I(B)$ denotes its idempotents. Factor into enough members
of $B$ to get two equal nonempty prefix products before the end, giving
$xyz=xy^\omega z$ with $xy=x$.

Thus $p=L i V$ with $L,i,V\in B$ and $i^2=i$. Write $\ell,r$ for the two
selected positions. Merge $i$ around $V_\ell m L_r\in R_\rho(h)$ by extraction
and multiplicativity. Multiply on the left by $L$ keeping $\ell$ and on the
right by $V$ keeping $r$. The merged coordinate is
$$
L_\ell i_\ell (V_\ell m L_r)i_r V_r=p_\ell m p_r .
$$
Every other coordinate is unchanged. This consequence at a prescribed
idempotent root leaves the algorithm's test $p^2=p$ at an arbitrary parent intact.

## 2. One finite refinement per extra root position

For a finite quotient $\alpha$ write
$\alpha D_U=\{(\alpha(x),p):p\in D_U(x)\}$. These are projections of the
actual closed submonoids. Nothing here requires computing them.

Fix an arbitrary finite quotient $\alpha_0$ refining $\mu$. Vary only the
root multiplicities of the old tree and the new edge under their original
caps. The child trees stay fixed. Let $d(U)$ count all root positions of $U$
and $B$ be the maximum of $d(U)$ over these finitely many trees.

Choose successively finer quotients $\alpha_0,\ldots,\alpha_B=\gamma$.
For $d=d(U)$ require the following implication simultaneously for every
possible merge into $U$.
$$
\begin{gathered}
 p\in D_{U^+}(x),\qquad m\in R_\rho(h),\qquad
 \alpha_{d+1}(x)=\alpha_{d+1}(h)=\alpha_{d+1}(h)^2\\
 \Longrightarrow
 (\alpha_d(h),\operatorname{merge}_{\rho,i}(p,m))\in\alpha_dD_U.
\end{gathered}
$$
Such a refinement exists. For fixed finite data the pairs $(x,h)$ satisfying
the two memberships and violating the conclusion form a compact set.
If every refinement of $\alpha_d$ left such a pair satisfying the displayed
equalities, a common refinement of any finite collection would do so too.
Compactness would give $x=h=h^2$, contradicting Section 1 above.
Take a common refinement for the finitely many choices.

## 3. What a set of readings guarantees

We use just two properties of $b$ in addition to $1\le b\le N$. Section 6
below proves them. Products here are setwise.
$$
 b(XY)\le\min(b(X),b(Y)),\qquad
 b(G)<b(F)\quad\text{if }F^2=F\subsetneq G=G^2,\quad FG=GF=G.
$$

Put $C_c=\bigcup_{\gamma(h)=c}R(h)$, so $C_c C_{c'}\subseteq C_{cc'}$.
For an old tree $U$, $s=(c,t)\in\gamma(A^*)\times K_U$ and nonempty $P\subseteq K$,
write $s\Vdash P$ if $P\subseteq C_c$ and for every $1\le n\le b(P)$,
$$
 (\pi_d(c),t,a_1,\ldots,a_n)\in\alpha_dD_{U[n]}
 \qquad(d=d(U)+n,\ (a_1,\ldots,a_n)\in P^{\times n}),
$$
where $\pi_d$ projects $\gamma$ to $\alpha_d$. Every list has its own witness.
The requirement $P\subseteq C_c$ is explicit because the witness in this
display need agree with $c$ only at the coarser quotient.

* **Products.** $s\Vdash P$, $s'\Vdash Q$ imply $ss'\Vdash PQ$. Factor each
  requested entry separately. The two lists have the same length and use
  the same quotient. The first inequality on $b$ permits both.
* **Old merge.** Suppose $p$ is the old premise at $h=h^2$, $m\in R_\rho(h)$
  and $(\gamma(h),p)\Vdash P$ on $U^+$. For each requested list of length
  $n$, put $d=d(U)+n$. Its witness is available at $\alpha_{d+1}$.
  Section 2 gives the merged tuple with
  that list at $\alpha_d$. No condition on the entries of the list is needed.
* **New merge.** Suppose $s^2=s$, $s\Vdash F$ and $F^2=F$. Then
  $s\Vdash G$ for $G=F C_c F$. Indeed $C_c$ is a semigroup containing $F$,
  so $F\subseteq G\subseteq C_c$, $FG=GF=G$ and $G^2=G$. If the enlargement
  is strict, $n\le b(G)$ gives $n+1\le b(F)$. Put $d=d(U)+n$.
  For each $j$ a single merge
  of positions $j,j+1$ supplies at $\alpha_d$ every list in
  $F^{\times(j-1)}\times G\times F^{\times(n-j)}$ alongside the old tuple.
  Indeed the middle has a witness at image $c$ by definition of $C_c$.
  Its image at $\alpha_{d+1}$ is the same idempotent $\pi_{d+1}(c)$
  as that of the witness for the entire input list.
  Multiply these $n$ sets of tuples in order. The old image remains fixed.
  Each coordinate ranges independently over $F^{j-1} G F^{n-j}=G$,
  giving all of $G^{\times n}$. Here $F^0=\{1_K\}$.

## 4. Passing to limits of products

Fix an old tree $U$ and write $X=(u,t)$ for a point of the compact monoid
$\{(u,t):t\in D_U(u)\}$. Put $\eta(X)=(\gamma(u),t)$ and $R(X)=R(u)$.
Call $P$ a bound for $X$ if
$$
R(X)\subseteq P,\qquad \eta(X)\Vdash P.
$$
A larger set can require shorter lists. We never infer support for a subset
from support for a superset.

**Claim.** If every point of a compact set $L$ has a bound $P$ with
$b(P)\le r$, then so does every point of $\overline{L^+}$.

Induct on $r\ge1$. Cover $L$ by finitely many compact pieces, each with a
fixed label $(s,P)$ such that $b(P)\le r$, $\eta(X)=s$ and $P$ bounds each member $X$.
Indeed $R(X)\subseteq P$ is open by compactness of the graph and finiteness of
$K$. Use clopen neighborhoods fixing $\eta$. Multiply labels componentwise.
Product labels still bound their products, by Section 3 and splitting.

Mark a product label $(s,P)$ if **some** $Q\supseteq P$ satisfies $s\Vdash Q$
and $b(Q)<r$. We allow any such $Q$, including sets outside the chosen labels.
Marked labels form a two-sided ideal among the product labels, by multiplying
the larger bound. Thus every factor of an unmarked product is unmarked.
For any unmarked idempotent label $(s,F)$ with $s=(c,t)$,
$$
F C_c F=F.
$$
Indeed a strict enlargement in Section 3 would mark it.

Consider a convergent sequence of products with the same unmarked label $(s,P)$.
Its limit still has bound $P$. Apply Simon's factorization forest theorem to
the strings of labels in their finite semigroup. Use the bounded height to
induct, passing to subsequences to fix the node type and child labels as needed.
Leaves follow from the compact pieces, binary nodes from products of limits.
At higher arity the children have a common idempotent label $(s,F)$, equal
to the node label. Pass to limits of the first child, the nonempty middle
product and the last child. The outer two have readings in $F$ by induction.
The middle has image $s$, hence readings in $C_c$. The whole limit therefore
has readings in $F C_c F=F$.

In an arbitrary string cut off the shortest nonempty prefix with marked
product, and repeat until the suffix is empty or unmarked. Each cut-off prefix
consists of a possibly empty unmarked string followed by a letter. Every limit
of such prefix products has its original bound after fixing the two labels
and the final letter's piece by extraction. Its marked label supplies a
bound $Q$ with $b(Q)<r$. Thus the compact closure of all cut-off prefix
products satisfies the induction hypothesis at $r-1$. Apply it to the product
of those prefixes and multiply by the limit of the unmarked suffix, fixing
its label by extraction. Omit absent factors. At $r=1$ there are no marks.
This proves the claim.

## 5. Attainment

Induct on the number of remaining increases on the old root edges. For each old
tree $U$ the normal-form generators, including unit and letters, form a compact
set by closedness of all premises. Their products are dense in the old relation
by leastness. Indeed replacing that relation alone by the closure of these
products retains every incoming generator and only restricts premises.
By Section 4 with $r=N$ it suffices to bound the generators.

* The unit supports $\{1_K\}$ by the diagonal. New merge gives $C_1$, covering
  $R(\varepsilon)$.
* At a letter $a$, the diagonal supports $\{\operatorname{diag}_S(a)\}$.
  The marked cut at $a$ gives
  $R(a)\subseteq R(\varepsilon)\operatorname{diag}_S(a)R(\varepsilon)$.
  Indeed any witness above $a$ splits around that letter with the two outside
  factors above $\varepsilon$, by compactness using marked products. Split
  its tuple accordingly. At the isolated word $a$, a product of normal-form
  generators has just one letter and all other roots equal to $\varepsilon$,
  since a finite idempotent word is empty. Absorb the outside tuples using
  $D_S(\varepsilon)\subseteq R(\varepsilon)=R(\varepsilon)^2$.
  Multiply the bounds for unit, letter and unit.
* At an old normal-form merge the induction hypothesis gives a bound at
  its premise on $U^+$. The old-merge argument of Section 3 carries it to
  the output. Its root is unchanged, so the bound still covers the readings.

Now take $U=T$. Since $b(P)\ge1$, for each $m\in R(u)$ we obtain $(t,m)$
at a root agreeing with $u$ modulo $\alpha_{d(T)+1}$ and hence modulo
$\alpha_0$. Vary $\alpha_0$ and use closedness of $D_{T[1]}$ to obtain
$(t,m)\in D_{T[1]}(u)$.

## 6. The algebra behind the original quadratic bound

For a nonempty idempotent subset $F$ of $K$, order by inclusion the distinct
sets $xF$ with $x\in xF$. Let $\rho(F)$ be the number of unordered incomparable
pairs among them. For these representatives, $yF\subseteq xF$ iff $y\in xF$.

**Two-sided multiplication.** If $Q=L F V$ is also nonempty and idempotent, then
$\rho(Q)\le\rho(F)$. For each $xQ$ choose a representative and a factorization
$x=x\ell a i b v$ with $\ell\in L$, $v\in V$, $a,b\in F$ and $i\in I(F)$,
using $F=FI(F)F$. Put $z=x\ell a i$. We have $z=zi\in zF$.
The assignment $xQ\mapsto zF$ reflects inclusion. With primes for $yQ$,
$$
 z'F\subseteq zF\ \Longrightarrow\
 y=z'b'v'\in zF b'v'\subseteq x\ell Fv'\subseteq xQ.
$$
It is therefore injective and preserves incomparability.

**Strict enlargement.** Suppose $F\subsetneq G=G^2$ and $FG=GF=G$.
The map $xF\mapsto xG$ is well defined and order preserving, by right
multiplication by $G$. It is onto. Since $G=G I(F) G$, write any
$x\in xG$ as $x=x a i b$ with $a,b\in G$ and $i\in I(F)$.
Then $z=x a i\in zF$ and $zG=xG$.

There are $d\in G\setminus F$ and $e,f\in I(F)$ with $ed=d=df$.
Indeed $G=F I(F)G I(F)F$, so some element of $I(F)G I(F)$ lies outside $F$.
Now $dF\not\subseteq eF$ but $dG\subseteq eG$.
If $dF,eF$ were incomparable, we have lost a pair. Otherwise their images
coincide. In that case $dF,fF$ were incomparable. Indeed $d\notin fF$,
and $dx=f$ for $x\in F$ would imply $d^{n+1}x=d^n$ for $n\ge1$.
Right multiplication by $x$ would permute the finite set of positive powers
of $d$, giving $d=fx^j\in F$ for some $j\ge0$.
Thus the pair $dF,fF$ either becomes comparable or has the same image as the
distinct incomparable pair $eF,fF$. Every incomparable image pair lifts to
an incomparable pair by monotonicity and surjectivity. Hence $\rho(G)<\rho(F)$.

For arbitrary nonempty $X$ put
$$
 b(X)=1+\max\{\rho(F):F=A X B,\ F^2=F,\ A,B\subseteq K\text{ nonempty}\}.
$$
An idempotent power of $X$ occurs among these products. For idempotent $X$
the first argument gives $b(X)=1+\rho(X)$. Every two-sided multiple of
$XY$ is one of both $X$ and $Y$. This proves both properties used in Section 3
and $1\le b(X)\le 1+\binom{|K|}{2}$.

### If the numerical bound may change

One can avoid the case of coincident images by counting ordered failures of
inclusion instead of incomparable pairs. The same inclusion-reflecting map
preserves failures. The monotone surjection lifts each failure in the image,
while the failure $dF\not\subseteq eF$ is lost. This gives the cap
$1+|K|(|K|-1)$.

A shorter alternative is $b(X)=|\{A X:\varnothing\ne A\subseteq K\}|$.
The image size of a composite does not exceed either image size. For the
strict enlargement above, $GF=G$ puts every $AG$ in the image for $F$,
but $F$ is absent from the image for $G$ since $FG=G\ne F$.
This replaces the preceding ideal argument at the cost of the larger cap
$2^{|K|}-1$. It is unnecessary for the original bound.

### Scope

Only the proof changes. The idempotent test in the algorithm and its
normal-form generators remain unchanged. The algorithm's termination argument
uses the cap as before. The group extension still uses exact attainment and
the original normal form. The additional assertion in Paperman III about
dropping all caps in the auxiliary finite derivation system is outside this
argument. It is not a premise of the algorithm or of the group extension.

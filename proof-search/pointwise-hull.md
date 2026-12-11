# Pointwise completeness of decorated generation

Use the notation and [finite cover lemma](stable-expansion-proof.md#one-finite-cover-lemma)
of the stable expansion proof. Let $V$ be any quotienting lattice of
regular languages, $W=\mathrm{Pol}(V)$, and $K=\widehat{A^*}$. Let $B$
be compact atoms on a finite ordered monoid $L$, including the unit,
and $S_a$ a finite family of targets on $D_a$. Write
$$
 E=\prod_a\mathcal D(D_a),\qquad
 D(x)_a=\bigcup_{x\le_W z} S_a(z),\qquad
 (R\uparrow S)(x)=\{(l,F):l\in R(x),\ F\subseteq D(x)\}.
$$
Products in $E$ are downward setwise products in each coordinate.
The brackets denote the closed product hull with unit and weakening.
Start at $Q_0=[B\uparrow S]$ and put $Q_{n+1}=[Q_n\cup C_S(Q_n)]$.
At $H^2=H$ the operation $C_S$ takes the weakenings of strict updates
$$
 (l,F)\longmapsto(l,F\cup FJ(H)F),\qquad
 J(H)_a=\bigcup_{H\le_V z} S_a(z)
$$
from idempotent records at $H$.

**Pointwise hull theorem.** Let $d(F)$ be the maximum length in strict
steps of a descending chain of principal two-sided ideals of $E$ ending
at $EFE$, and $b=\max_F d(F)$. Then
$$
 l\in[B](x)\quad\Longrightarrow\quad
 (l,D(x))\in Q_{d(D(x))}(x),\qquad
 Q_b=[B]\uparrow S.
$$
In particular this gives $Q_b=[B]\uparrow_i S$ for $W=P_i$. The bound
depends only on the demand monoid. The semantic assertion needs no cut
hypothesis on $B$. Cuts on the generators are used in the effective
generation argument. Here the finite cover lemma also applies when
$Q_0$ has no cuts. Its proof uses only the unit, closedness, weakening,
products and soundness of the rows. All transfers of cuts in that
proof concern the targets $S_a$.

## Proof

All rows are sound, meaning $Q_n\subseteq[B]\uparrow S$. Indeed the
right side is closed under limits, products and weakening by compactness
and compatibility. Insertion gives $H\le_W HzH$ for $H\le_V z$ at an
idempotent $H$. Choosing actual upper witnesses for the flanks and
multiplying in the target proves soundness of each update.

**Rank.** In the finite cover lemma use $d(l,F)=d(F)$. Products have
depth at least that of either factor. For a strict update $G>F=F^2$
one has $FG=GF=G$. Then $EGE\subsetneq EFE$. Otherwise $F=uGv$
gives $|FE|\le |GE|$, and $GE\subseteq FE$ gives equality of these
right ideals. Left multiplication by $G$ maps $FE$ onto itself since
$GF=G$, and increases each element weakly since $G\ge F$. Such a
permutation of a finite poset fixes every element, contradicting
$GF>F$. This proves the strict jump. These are the only rank properties
used in concatenating certificates, paying for a strict gap and restarting
the forest. The forest still uses the **whole** finite record. Weakening
need not preserve depth.

**Observer.** For any continuous morphism $\beta:K\to Z$ to a finite
monoid, let $R^\beta$ append $\beta x$ to the base label at $x$, ordered
by equality. Up to permutation of coordinates,
$$
 [R^\beta]=[R]^\beta,\qquad
 R^\beta\uparrow S=(R\uparrow S)^\beta,\qquad
 C_S(R^\beta)=C_S(R)^\beta .
$$
The graph embedding preserves products and unit, commutes with weakening
and is a homeomorphism onto its closed image. Demands depend only on
the source. At an update $\beta H$ is automatically idempotent, and
neither eligibility of a middle nor strictness changes. The lift also
commutes with unions and products of relations, hence with padding.
It preserves cuts whenever present by $\beta(xy)=\beta x\,\beta y$.
Thus the lifted rounds are exactly $Q_n^\beta$ for every $n$.

**Cover.** Fix $\beta$ and use the finite cover lemma on $B^\beta$
with trivial initial $V$-observation. No $\beta$-fibre need belong to
$V$. For each atom $u$ choose a $W$-neighbourhood $U$ with
$\gamma(U)=D(u)$, where $\gamma(U)_a=\bigcup_{z\in U}S_a(z)$.
For each missing slot, intersect finitely many positive tests true at
$u$ excluding its compact target row, then intersect over missing slots.
Every upper of $u$ belongs to $U$, proving equality. At fixed lifted
base label and finest test cell, take a finite subcover of the compact
atom row in that cell. Each centre certifies its neighbourhood there
using its full record from round zero.

Retain the depth in the last step of the cover lemma. For $l\in[B](x)$
approximate the lifted entry by products of lifted atoms with labels
dominating $(l,\beta x)$. Use the unit atom for an empty product.
On a subsequence the product label, finest cell, certifying language
$U$ and demand $F$ are fixed. One certificate witness $H$ suffices.
The clopen $U$ contains $x$, so $D(x)\subseteq\gamma(U)\subseteq F$.
Weaken only the base label, which leaves the rank unchanged. This gives
$$
 \beta H=\beta x,\qquad (l,F)\in Q_{d(F)}(H),\qquad F\supseteq D(x).
$$

The closed set
$$
 \bigcup_{F\supseteq D(x)}\{H:(l,F)\in Q_{d(F)}(H)\}
$$
is independent of $\beta$ and meets every finite quotient cell of $x$.
These cells form a neighbourhood basis in $K$, so the set contains $x$.
There soundness forces $F=D(x)$. Weakening and nesting of the rounds
give the asserted equality. $\square$

## Consequences and comparison

* The right side is stable by insertion, so the rounds are stationary
  from $b$. Every closed weakened submonoid containing the decorated
  atoms and closed under the updates contains all rounds. Thus the
  displayed hull is the least such submonoid. The empty target tuple
  gives $b=0$. For a smaller demand $F\subseteq D(x)$ the conclusion
  uses the depth of the full support, without asserting a bound by
  $d(F)$.
* For a morphism $\mu$ with equality order take $S(x)=\{\mu x\}$
  and start at the weakened diagonal $(\mu x,\{\mu x\})$. Then
  $(\mu x,D(x))\in Q_{d(D(x))}(x)$ directly, with no extra round.
  Indeed use the literal atoms labelled by $(\mu,\beta)$ in the
  [expansion application](stable-expansion-proof.md#application-to-the-expansion).
  At the unit apply the cover's enlargement step with fine value $1$.
  The new demand contains $\mu(U_1)$ since both original flanks contain
  $1$. Its witness keeps $\beta\varepsilon=1$. Multiplying this witness
  around the diagonal letter gives the exact base label $(\mu a,\beta a)$
  and covers the rating of $U_1aU_1$. Product depth supplies the required
  row and precision. This gives all atom certificates for the proof above.
* For closed generation at depth $i$, group the top operations and form
  $Q_0=[B\uparrow_i S]$ and the $b$ padded rounds **before** adjoining
  any query observer. Query this one depth-$(i-1)$ presentation with
  the remaining operations and the given $\beta$. Equality on $K$
  preserves every further common-source condition and every projected
  trace automatically. There is no replacement step or need to prove
  that lower observations factor through $V_i$-equivalence here.
  The calculation of traces still uses observers, including in the
  lower comparison for additions. The proof gives no decision procedure
  for membership at an arbitrarily specified profinite point.
* In [main-fix.tex](../src/main-fix.tex), the one-round identity (S1)
  is already at the same word. The rank argument (S3) bounds derivable
  records there by stronger ones, using the full record monoid.
  Completeness (S2) supplies the true demand at a $V$-equivalent
  replacement, used in “Closed generation by lifted bursts”. The
  pointwise equality is stronger than the stated (S2), and is also
  implicit in those results. Apply (S2) to $B^\beta$, drop the lifted
  coordinate and use stationarity of the **unlifted** rounds to remove
  any larger bound. Closedness then gives the record at $x$ as above,
  and (S3) run with the demand rank gives the sharper depth since
  soundness forces the stronger demand to equal $D(x)$. The proof
  here obtains this directly from the finite cover, with the demand-only
  rank and without relaxed rounds, a stationarity premise or a
  completeness theorem for saturation.

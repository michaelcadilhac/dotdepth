# Paperman IV · Matchings on subset states

The [subset algorithm](paperman-subsets-all-levels.md) needs only sets
as states, even in the proof. Record how their elements correspond
on each arrow. This replaces the ordered lifts in that note. The
finite calculation, bounds and singleton attachment theorem are unchanged.

## Arrows and their endpoints

Use $X_T=D_T\times\prod_{\rho:T\to S}\binom{X_S}{n_\rho}$.
An arrow between two states specifies on each root edge a bijection
from the source subset to the target subset. Compose at equal states
by composing bijections. For a family $H$ of arrows write $|H|$ for
its endpoint relation. Then $|HK|=|H||K|$ since any two witnesses
at a common state compose. The only idempotent arrows are identities.

Write $P_T(u)=|H_T(u)|$ and $R_\rho(u)=\bigcup_{u\le_k z}P_S(z)$.
Take the least closed family of rooted arrows $H_T$ closed under
products and containing the identities at $\varepsilon$ and every
letter arrow. At $b$ a letter arrow uses a root transition under $b$
and bijections contained in the child letter relations $A_S(b)$.
Use also this rule at $h^2=h$. In an **identity** of $H_Q(h)$ replace
two pairs $x\mapsto x,y\mapsto y$ on $\rho$ by $x\mapsto y$ whenever
$(x,y)\in R_\rho(h)$, reducing the multiplicity by one.
Every matched pair belongs to $R_\rho(u)$ at root $u$, by the rules,
closedness and compatibility.

**Restriction and cuts.** Keep any submatching on each edge, removing
empty edges. Restrict a product by following the chosen pairs through
its intermediate states. As in [IV §2](../clean-13/paperman-transitions.tex),
every restriction belongs to the corresponding family and splits at
every cut $u=vbw$ into arrows at $v,b,w$, the middle a letter or
identity. Products use equidivisibility and limits use openness of the
cut map and finiteness. For a merge omit both original pairs if the
new pair is dropped. Otherwise retain both and merge again. Keeping
just one or the other gives the two endpoint identities. Split the
appropriate one according to which copy of $h=hh$ contains the cut
and compose with the restricted merge. Leastness proves both claims.

**Merging any arrow.** At $h^2=h$ in $p\in H_Q(h)$ replace two distinct pairs $a\mapsto b,c\mapsto d$
by $a\mapsto d$ if $(b,c)\in R_\rho(h)$. Indeed $E=H_Q(h)=E^2$ by
splitting. Factor $p$ into enough $E$-steps to repeat a nonempty
prefix product before the end. Thus $p=LiV$ with $L,i,V\in E$ and
$Li=L$, so $i$ is an identity by cancellation of bijections.
Put $s=L(a),t=L(c)$ on this edge. Merge $i$ around
$s\mapsto b\to c\mapsto t$ in $R_\rho(h)^3\subseteq R_\rho(h)$.
Prepend $L$ omitting $c\mapsto t$ and append $V$ omitting $s\mapsto b$.

## Attachment and the transfer to an idempotent

In IV §4 keep the entire old arrow $p\in H_T(u)$. A matching
$x_i\mapsto y_i$ in $R(u)$ on the fresh edge is attainable jointly
with $p$ if $(x_i,y_j)\notin R(u)$ for $i<j$. The order only tests shortcuts.
A repeated source or target gives a shortcut, as does any collision
at a cut, by joining the earlier prefix to the later suffix.
In the product argument modulo $\alpha$, first take a shortcut at the
original root if one exists. Otherwise all the factorizations are matchings.
The same holds for the longer list after expansion, by absence of
shortcuts in the flank relation. The preceding merge applies both to
split pairs and to old merges while preserving every other pair.

In the path monoid of IV record the full arrow in the finite quotients.
At an idempotent the arrow is an identity, so the local test applies
unchanged. For a split list use exact induction at the flank root $t$
and transfer the **same matching** to the center $h$ by
$H_r(t)\subseteq H_r(h)$ for each enlarged family. These neighborhoods
exist by finiteness and closedness. Merge there without testing shortcuts
again. For a singleton this gives $P_{T'}(u)=P_T(u)\times R(u)$,
the reverse inclusion by restriction and soundness.

Uniqueness can disappear in this transfer. Take a one-state parent
looping on $a$ and a level-two edge to the three-cycle on $a$.
At $t=a^{m!}$, $m\ge3$, we have $R(t)=I$ since level two contains
all singletons. At $h=a^\omega$ we have $R(h)$ full by inserting
$a$ or $aa$ in $h$ as in IV §3. The full three-element set has its
identity at $h$. On $\{1,2\}$ we now have both the identity and a
swap, using three merges $1\to3,2\to1,3\to2$ in succession.

## Forgetting matchings

At fixed endpoints, roots are the closure of roots of paths of
generators by IV §3. Indeed one may choose any matching on each
generator witnessing the indicated endpoints. These choices compose,
and forgetting the finite matching data commutes with compact closure.
A loop with matching $p$ at $v$ gives $(v,p)^\omega=(v^\omega,1)$
at that state. This supplies the identity needed in the subset note's
insertion argument, also for its [group extension](paperman-subset-groups.md).

For the [direct forest variant](paperman-direct-forests.md) the
intermediate assertion concerns the whole arrow. In $UCU$ equal
outer arrows do not determine the composite. Two identities can
enclose the swap above. Label Simon's forest by $(\beta(v),p)$ in
the product with the finite semigroup of arrows with zero for
mismatches. At higher arity the common arrow is then an identity.
Restrict both the compact set $K$ and the middle set $C$ to this
same class of pairs, so every nonempty block
and its limits preserve that arrow. The compact block proof now applies.

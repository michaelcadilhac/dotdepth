# Independent check of the stable quotient

I checked [the proof](stable-quotient-proof.md) at SHA-256
`f710d0251f58b25c0a55997afc05e282d365dedaacdaa3d69abc5837dff638bd`.
I first derived the image statements from the expansion in
[the preceding proof](round-expansion-proof.md), then checked the
construction and the claims in this version. I found no gap under
the stated hypotheses.

## From one source to all separators

Write $K_a=q^{-1}(\uparrow a)$ and $X=\mu^{-1}(F)$. Given
$a\in q(X)$, choose a word $u\in X$ with $q(u)=a$ and set
$x=\lambda u$. Surjectivity onto the joint image gives
$$
  \mu(K_a)=\{p(y):a\le d_q(y)\}=\rho(x).
$$
Correctness supplies one $H$ with $\mu H=\mu u$ and upper witnesses
for all these labels. It follows that $H\in\overline X$, even if
$\lambda H\ne x$. Every $P_j$ language $L$ containing $X$ contains
$H$ in its clopen extension, hence also all the upper witnesses.
The image of a clopen extension under $\mu$ is the image of its
finite words, since every nonempty intersection with a fibre is open.
Thus $\mu(K_a)\subseteq\mu(L)$.

The union $U_F$ of the $K_a$ over $q(X)$ contains $X$. Each $K_a$
is the intersection of the tests true at $a$, so $U_F\in P_j$.
Taking the union of the image inclusions, then using $L=U_F$, proves
the claimed equality with the intersection of all possible images.
The empty union covers $F=\varnothing$. For $Y=\mu^{-1}(G)$,
disjointness from $Y$ is exactly avoidance of $G$ by the image.
The same formula gives both the ordered-state test and the
single-label record test. The quotient is fixed before $F,G$ are chosen.

### Separate observation on finite covers

If $X\subseteq\bigcup_{i=1}^n L_i$ with each $L_i\in P_j$, then
$$
  \forall a\in q(X)\quad \exists i\quad \mu(K_a)\subseteq\mu(L_i).
$$
Indeed, for the chosen $a$, finiteness gives
$H\in\overline X\subseteq\bigcup_i\overline{L_i}$. Choose one $i$
containing $H$ in its extension. All upper witnesses at this same
$H$ lie there. The index can depend on $a$ and is independent of the
label in $\mu(K_a)$. The $L_i$ need no common recognizer with $X$.

### Boundary on a unary alphabet

For the trivial base the unary scattered-subword tests are thresholds.
Their Boolean closure consists of all finite and cofinite languages.
A marked product with an empty factor is empty. Otherwise its length
set is finite if all factors are finite, and contains a tail if one
factor does. Hence $P_2$ is exactly this Boolean closure.

With $\mu$ recording parity and $X$ the even words, every $P_2$
superset has both images and can lose another odd word. There is no
least language. A finite $P_2$ test morphism is constant on a tail,
so $K_a$ for the tail value contains both parities. Deleting one
odd word in that tail from $A^*$ disproves refinement by language
inclusion even for a one-member cover. The cover of $X$ by its
infinitely many singletons disproves the image assertion for arbitrary
covers. Taking $X$ instead to be one long even singleton shows why
recognition of $X$ by $\mu$ matters.

At a finite word the singleton test forces the upper witness to be
that word. At $a^\omega$ both parities occur above the source because
$a^{\omega+1}$ agrees on all finite and cofinite tests. In the subset
monoid the singletons are units, the full set generates the ideal
consisting of the full and empty sets, and the empty set generates
the bottom ideal. This verifies the depths zero and one in the example
and the need to bound the row by the full support.

## Checks on the construction

**Orders and stability.** In (2) one unmarked copy suffices because
the chosen morphism sees all two-sided quotients of the factors.
Transferring cuts uses finite intersections of positive tests before
compactness. The forest implication needs smaller height only on the
two flanks of a high-arity node. The entire middle has the same
idempotent image, so its transferred cut supplies the directed pair.
At the unit both outer labels can be $1$. For the constructed $q$
the implication also follows directly from test inclusion. For the
triangle, (2) gives $d_q(e)\le d_q(e)d_q(y)d_q(e)$, and either
outside occurrence can be increased independently. This uses pairs
for $\lambda$ on the fixed alphabet.

**Rows and cuts.** The graph $S(z)=\{\mu z\}$ satisfies both target
laws by multiplicativity with equality order. Reversal uses the earlier
row with its finite observation adjoined, $Q'=O_{(\beta,\delta)}Q$.
This is again a target because the observation factors at every cut.
The product law for support uses cut transfer and
the target cut law in the reverse inclusion. Multiplication on the
free profinite monoid is open because clopen products are clopen.
Together with comparison of two cuts by simultaneous approximation,
this justifies passage from splittable generators to their closed
products. The update splits using an intact copy of $H$ in $H^2$
and absorption by the trigger on either side. For strict growth
$G>F=F^2$ with $FG=GF=G$, equality of the principal ideals would
make left multiplication by $G$ an increasing permutation of $FE$
moving $F$ strictly upwards, which is impossible.

**The cover and the limit.** The failed test at step $k$ is retained
at precision $k+1$, exactly the precision available before a strict
enlargement. Successful witnesses multiply in one idempotent cell
at precision $k$. The depth bound applies to the assembled update
itself. No monotonicity of depth under weakening is needed. Earliest
end and then shortest length exclude marked subintervals in the
prefix and both flanks. The next recursive pass therefore starts with
strictly deeper pieces, apart from the separated tail. The ordinary
forest bound applies to the whole record and fine value. At limits,
fixing these finite data and the cover language permits reuse of one
witness. Varying the passive observer then places $x$ itself in the
finite closed union in the proof of (3). This step depends on the
rows being independent of the observer.

**Rewriting and evaluation.** At an idempotent source the full new
support is idempotent by multiplicativity. This proves the lift of
each old trigger in (5), including its strictness, with weakening
after insertion. Paths in (6) retain the entire finite record.
Their labels describe projected closures, so an addition edge reading
$\varepsilon$ only asserts group value $1$. For (7) the reversed
request uses a single entry at $z$ containing the observed old label
at $h$. The comparison $z\le_{P_{i-1}}h$ forces equal group values,
and (I) supplies the forward $C$ test. The example at the first
jump checks out since $ab=011$ is idempotent and $bb=000$.

For independently passing middles, the product $w$ of their old
sources retains $t,c$, as do its positive limiting powers. In the
factorization of $w^\omega$ around each occurrence the flanks carry
$t$ even at the endpoints. Thus $FJ^*F\subseteq J(w^\omega)$, and
$F^2=F$ gives the required domination after the outer multiplication.
The termination induction allows a list of arbitrary finite length.
At index zero a reversal uses the side term's list property and the
observed input at the next lower index. At positive index the original
round follows a rewritten prefix retaining its list property. Each
trailing round has index at most the list bound, so the induction
one index down suffices for the whole suffix.

## Which rows must be evaluated?

The terminal trace table at $Q_b$ suffices for the record readout by
nonemptiness. The quotient construction can skip that table. At step
$k$ it queries (7) on $Q_d$ with $d=b-k-1$. A positive answer proves
existence in $Q_{d+1}$ by powering and insertion, including when
$d+1=b$. A negative answer permits enumeration of a separating test.
Its containment check uses only $Q_d$ with an enlarged observer, and
the middle fibre is regular for the graph target. This supplies the
finite list without deciding which certificates work.

Reversals may evaluate complete auxiliary blocks. They add rounds of
lower index and copy the old rounds with unchanged side terms. They
never append the missing level-$j$ round to the main row. Finally
the base label of every main record at $H$ is $\mu H$, by the seed,
preservation under updates, equality order and continuity. This is
why the certificate for $(u,\mu u)$ supplies the required source
even with the trivial passive observer.

# Keep the source itself

The [original difficulty](../src/main-flawed.tex) is the mismatch of three first
words. The [audited proof](stable-expansion-proof.md) answers it locally,
then leaves the reader with a second question. Why does an algorithm
about one source have to replace it by a word agreeing on all lower
tests? It can keep the source itself. This gives a stronger theorem and
lets generation handle one target at a time.

## 1. Pointwise equality

For compact atoms $B$ including the unit, a single target $S$ and
$W=\mathrm{Pol}(V)$, set $Q_0=[B\uparrow_W S]$ and use the usual
idempotent additions and closed products. Then as relations on $K$,
$$
                    Q_b=[B]\uparrow_W S .
$$
The right side is therefore the least closed, weakened, product-closed
relation containing the decorated atoms and admitting the local
idempotent rule. Soundness gives one inclusion and stability of the
right side. The finite cover proves the other inclusion as follows.

Let $\beta$ be **any** finite word morphism. Use
$\eta_k=(\beta,\theta_k)$ throughout the cover, with $\theta_0$ trivial
and $\theta_{k+1}$ recording the previous and new $V$-tests and their
quotients. Cells, products, atom subcovers, and the forest use both
coordinates. For a fine value $(a,p)$ use only
$$
              U_{(a,p)}=\{z:p\le\theta_b z\}
$$
in the gap language. The actual gap belongs to this language. Every
negative separator transfers by the $\theta$ coordinate alone. The
positive witnesses multiply in the same exact, idempotent joint cell.
No $\beta$-fibre has to be a $V$-test. The internal atom neighbourhoods
work at fixed joint cell exactly as before.

For $l\in[B](x)$ the cover now gives $(l,D_W^S(x))\in Q_b(H)$ with
$\beta H=\beta x$. The row $Q_b$ and its bound were fixed before
choosing $\beta$. Every basic clopen neighbourhood of $x$ therefore
meets the same closed record fibre, which proves the claim. The bound
can even use just the two-sided ideals of $\mathcal D(D)$, since
strictness and absorption hold in the support coordinate. The old
bound already works if $\beta$ is kept outside the records.

This strengthens the observer-dependent conclusion in
[the earlier plan](ten-point-plan.md) and [the binary proof](binary-operation.md).
It does not make the explicit output cover circular. There take
$\beta$ trivial and start from the diagonal, using the unit gap and
only the strict lower calls as before. The equality above uses fully
decorated atoms internally.

## 2. A single target in each generation

Retain the finite-string definition of a presentation. For the proof
only, restrict a depth-$i$ presentation to strings with at most $m$
requests of level $i$ and arbitrarily many lower requests. Call this
budget $(i,m)$. Generation preserves this budget, uniformly in $m$.

Induct on $i$, starting with the regular path construction at zero,
then on $m$. Budget $(i,0)$ is depth $i-1$. Otherwise move one
level-$i$ request $S$ first, if present. The atoms $B\uparrow_i S$
have budget $(i,m-1)$ by prepending that request. By induction so
does their closed hull $Q_0$.

Each addition $C_S(Q)$ preserves the residual budget. Commute an
arbitrary permitted string onto $Q$ by (7). With the string fixed,
the decorated $Q$ still has depth $i-1$, since one may append any
lower string. This suffices for the exact addition calculation,
including its reversal at $i-1$. Each padded hull uses the induction
hypothesis at $m-1$. Thus $Q_b$ has the residual budget. By pointwise
equality, the rest of the original string can be queried directly on
$Q_b$. This is uniform since the initial string supplies $m$.

This removes tuples from the cover, the updates and the reversal.
It uses no tags and never intersects separate traces. In particular
two different level-one requests on the same nonempty cell still
require one source. The first remains in the exact relation when
processing the second. The group identity test still applies to the
whole entry and the mixed first jump still requires both comparisons.

## 3. An optional intrinsic statement

Call a relation computable at every depth if it provides the
presentations uniformly in the requested depth. Literals, observer
joins, finite unions, weakening, products, and cut-admitting closed
generation preserve this property. So do $R\uparrow_i S$ and
$C_S(Q)$ for any fixed $i$ under their usual target and soundness
hypotheses. For the first, prepend the operation at depth $\max(n,i)$
when asked for depth $n$. For the second, commute the requested
string onto $Q$ at depth $\max(n,i-1)$, leaving arbitrary lower
requests available for reversal. Thus every well-formed finite
expression in these operations has exact regular group traces by
structural induction. This statement explains the purpose of the
presentation contract. It makes no claim about termination of
arbitrary symbolic rewriting.

I would lead with the triangle and the three-source difficulty, state
the pointwise identity as the reason for keeping rows, and give the
two uses of the cover side by side. End the lower computation with the
one-target induction. Keep the original forest readout separate from
the construction and retain the mixed example as a sharpness remark.

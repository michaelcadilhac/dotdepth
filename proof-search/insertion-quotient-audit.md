# Independent audit of the insertion quotient

I checked the [insertion proof](insertion-quotient-proof.md) at SHA-256
`34f690e442a0fecf45609c7cf5833404c8437ebdde7a8ee3cef5c6e81d0fcd36`
against the [preceding proof](simplified-quotient-proof.md) at SHA-256
`809c5100571f3740f3b9624c0477a1b12abb8ef010fcb13b5da77dc82c42bc85`.
The eight changes work together under the stated hypotheses. The
new global round bound is strictly smaller for every finite ordered
label monoid. The precise minimality claim and comparisons appear below.

## A. The triangle implication follows from (3)

**Valid without circularity.** The proof of (3) uses polynomial
insertion, cut transfer, compact separation and the finite forest
argument. It assumes neither an expansion nor the implication after
(1). For the graph target, the diagonal seed lies in
$$
 R(u)=\{(\mu u,F): F\subseteq\rho(\lambda u)\}.
$$
This relation is closed by continuity into finite monoids. It admits
products, the unit and weakening by the relational morphism laws.
If $Q_n\subseteq R$, a generator at $H^2=H$ with middle $z$ has
$(\lambda H,\lambda z)$ directed in $V$. The triangle puts
$F\{\mu z\}F$ in $\rho(\lambda H)$, so $Q_{n+1}\subseteq R$.
There is no need to assume that $R$ admits cuts or is pointwise sound.
Now (3) gives the implication. Correctness supplies the converse
for the record readout at a common source of the same $\mu$-image.

The introductory forest example also works. Apply compact separation
with the graph of $\lambda$, the $e$-fibre and the forbidden second
components of pairs from $e$. This gives the one middle language
used in the example.

## B. Searching successive prefixes

**Valid with the same height bound.** Use the original pairs of the
current suffix for every prefix tree. At the first strict gap in a
bottom-up traversal, both outside children retain their ordinary
product pair. The gap gives an interval of depth greater than $r$
and height at most $h$. Any segment before it is a shorter prefix
already certified by an earlier tree. Prepending that segment costs
at most one level and preserves the depth gain. The part after the
interval remains available in the suffix, even if the tree included it.

Disjoint deeper prefixes each cost at most $h+1$ additional height.
Their costs enter through a maximum. Recursing on the new records
and appending the optional tail costs at most $h+2$ per increase
in $r$, giving $h+(b-r)(h+2)$ from the base case $r=b$.
The bound controls height even when the number of disjoint increases
is large. The same finite language list and clopen passage to limits
therefore suffice.

## C. Simultaneous compact separation

**Valid for both lattices.** The union of the forbidden target fibres
is compact by closedness and finiteness. Absence of a comparison gives
a positive test for each pair of points. Compactness first gives a
finite intersection at a fixed source and then a finite union over
the sources. At an atom the resulting neighbourhood contains all
upper witnesses and excludes exactly the missing labels in its rating.

For fixed $t,c$ the enlarged compact set $X'$ in the algorithm is
independent of $m$. Any comparison from it forces group value $1$
on the other side. Hence all strict labels failing (7) can be excluded
by one test. In the graph application the forbidden union is regular.
Containment of $X'$ uses only traces of $Q_d$ with a larger observer.
Successful witnesses multiply in the same idempotent coarse cell
$c$ and dominate the required update. The final main row need not
be evaluated to obtain these tests.

## D. A single middle label generates each addition

**Valid after closing under products and weakening.** At a fixed
trigger $H^2=H$, $t=t^2\in Q(H)$, every single strict update is a
weakening of the previous simultaneous update. Conversely the product
of the strict single updates dominates each of them by absorption
of $t$. All its factors have source $H$, so its source is again $H$.
Weakening recovers the simultaneous update. When none are strict,
$t$ already suffices. This gives equality at each source for every
round. The generator still splits by absorption, and decoration in
(5) lifts the trigger with the full new idempotent support, using
the same middle witness.

For (7) a passing $m$ need not itself be available at $H=h^\omega$.
Both flanks in $H=h^{\omega-1}h h^\omega$ carry $t$. Hence every
label of $J=F(\downarrow m)F$ is available as a middle at $H$,
possibly using different witnesses. Combining updates there gives
$t[J]=g_m(t)$ because $F^2=F$. This proves membership in the round
and is enough for both the cover and the path construction.

## E. Least insertion depth

**Valid for the two stated inequalities.** A free step satisfies
$|(AFB)E|\le |A(FE)|\le |FE|$. At a strict insertion the identities
$FG=GF=G$ give $GE\subseteq FE$. If $Gx=F$, then
$G^{n+1}x=G^n$ for $n\ge1$. Since $G=GF\le G^2$, its powers
stabilize. Multiplying $G^{N+1}=G^N$ on the right by $x^N$ would
give $G=F$. Thus the right-ideal size strictly decreases.
All cycles have cost zero, so the maximum path cost is computable
after contracting strongly connected components.

Appending steps proves the product and strict growth inequalities
for $d$. Conversely any nonnegative integer function satisfying them
is nondecreasing along free steps and gains at least one on paid
steps. It dominates every path cost at the endpoint, hence dominates
$d$ pointwise. This quantifies over every $J\in E$, including the
cover update with $J=\gamma(U)$. A rank for single generators alone
would give no such conclusion by weakening their product. The proof
makes no claim of optimal running time or minimum rounds for each
particular input.

## F. Putting observers in the literal table

**Valid with a fresh equality coordinate.** Every finite product
at $x$ carries $\alpha x$, including the empty product at the unit.
Weakening leaves this coordinate fixed, and continuity preserves it
in limits. Thus adjoining the coordinate commutes with closed products
in both directions. At $H^2=H$, $\alpha H$ is idempotent, so triggers
lift and project with unchanged strictness. The side terms are
unchanged. This also preserves the letter identity because the two
empty factors contribute the observer unit. Rewriting can still
read the initial table without calling evaluation.

## G. Termination on lists with the data erased

**Valid for arbitrary finite insertions in the outer list.** The
observed prefix erases to $P$, so reversal inserts only copies of
$(i-1,P)$ into $S$. The move relation allows these copies at arbitrary
positions and leaves the existing side lists fixed. For $k=0$ the
move to a modified $S$ is covered by $E_{i-1}(S)$ because the prefix
has $E_{i-2}$ when $i>1$. For positive $k$, successive permitted
insertions compose. The part before the last original round retains
$E_{\max(k,i-1)}$. Induction at $k-1$ handles that round and each
trailing insertion, since a new level $l$ has $l-1\le k-1$.
The same argument from the empty list proves the other base assertion.

Structural induction uses both the prefix and the last side tree.
It excludes infinite branches without a uniform bound on the number
of abstract successors. Actual calls have finite branching and finite
local work, so their call trees are finite. Induction on those trees
justifies trace and comparison correctness.

## H. What a trace represents

**Accurate.** The observer and label are indices of the trace.
Equation (6) prescribes only its projected closure. In particular
an edge reading $\varepsilon$ can represent a source of group value
$1$ and observer value $c\ne1$. Part D realizes each such edge at
the correct indices. Conversely every actual generator passes (7)
with its own idempotent source. Products of projected closures,
acceptance at dominating labels and closure over all paths give
exactly (6). The reversed comparison still reads an entire record
at one source, with the forward $C$ test where required.

## Strict global improvement and examples

Write $d_{\mathrm{ideal}}(F)$ for the old maximum number of strict
principal two-sided ideal descents ending at $EFE$. A free step can
only shrink the ideal. At a paid step $G=FGF$ gives
$EGE\subseteq EFE$. Equality would give $F=AGB$ and hence a free
step back, contradicting strict decrease of right-ideal size.
Consequently $d(F)\le d_{\mathrm{ideal}}(F)$ for every demand.
Also $d(F)$ is bounded by the number of distinct right-ideal sizes
strictly larger than $|FE|$.

**The maximum improves strictly.** For $b>0$, truncate a path of
cost $b$ immediately after its last paid step. Its endpoint is
nonempty. For $b=0$ take the length-zero path at $\downarrow1$.
The resulting ideal chain has at least $b$ strict descents and can
be extended by the strictly smaller ideal $\{\varnothing\}$. Thus
$$
 b+1\le \max_F d_{\mathrm{ideal}}(F).
$$
This comparison uses the full downset monoid, including the empty
demand, as in the preceding proof.

**A zero adjoined to the trivial group.** Let $D=\{1,0\}$ have
equality order and absorbing zero. Put $Z=\{0\}$. In $E=2^D$,
the ideals generated by $\{1\},D,Z,\varnothing$ form a descending
chain of sizes $4,3,2,1$. The only paid step is $\{1\}\to D$.
The maximum drops from three to one and the value at $Z$ from
two to one.

**A zero adjoined to the group of order two.** Let $D=\{1,g,0\}$
have equality order, $g^2=1$ and absorbing zero. Write
$A=\{1,0\}$, $B=\{g,0\}$, $C=\{1,g\}$ and $Z=\{0\}$.
The following principal ideals are also right ideals by commutativity.

| Generator | Ideal |
| --- | --- |
| $\{1\},\{g\}$ | $E$ |
| $A,B$ | $\{A,B,D,Z,\varnothing\}$ |
| $C$ | $\{C,D,Z,\varnothing\}$ |
| $D$ | $\{D,Z,\varnothing\}$ |
| $Z$ | $\{Z,\varnothing\}$ |
| $\varnothing$ | $\{\varnothing\}$ |

The ideals of sizes five and four are incomparable. Only $\{1\}$,
$A$ and $C$ can start paid steps, and the latter two lead only to
$D$. The path $\{1\}\to C\to D$ attains cost two and continues
freely to $Z$ and then $\varnothing$. The distinct-size count, old
ideal depth and new insertion depth have maxima $5,4,2$ respectively
and values $4,3,2$ at $Z$.

I independently computed both examples and ran
[the finite check](check_insertion_depth.py). It reproduced the
depths and enumerated $1,2,7,35$ monoids up to isomorphism of sizes
one through four, using equality order. The general comparison above
also covers ordered monoids.

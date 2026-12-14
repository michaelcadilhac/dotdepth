# Bounding tuple depth by incomparable right ideals

A replacement for the depth argument in [§4 of the tuple note](../clean-13/paperman-tuples.tex).
The [previous note](../clean-13/paperman.tex) measured progress in a power monoid.
Here the order comes from right multiplication **on the monoid of a single
reading**. No set is stored in a tuple.

## The bound

Fix the finite quotient of §2, the old bounds and the new branch with reading
monoid $K$, $q=|K|$. Depth counts insertions on this branch, taking maxima
at products. Every provable tuple has a proof of depth at most
$$
                              \binom q2 .
$$
This is uniform in the quotient, the number of positions, and all old data.
The comparison used for a middle reading must be independent of the extra
positions retained. This holds for (1) of the note, also over group bases.

## Proof

Take a proof of least new depth. Follow it downwards. At a product choose
a factor whose **least** depth equals that of the product. Such a factor
exists, since otherwise both could be proved more cheaply. Its given proof
is already optimal by the maximum rule. At an insertion follow its input,
decreasing the corresponding old bound if the insertion is old. Here a
cheaper input would give a cheaper output. Thus every selected subproof
is optimal for its inherited bounds. The number of new insertions on
this path is exactly the depth.

**At an insertion input.** For an idempotent input $p$ and a depth allowance
$b$ sufficient for $p$, put
$$
 B_p(b)=\{a\in K:\ p\text{ can be proved with one extra new position }a
                   \text{ at depth at most }b\}.
$$
Keep the entire tuple, root image and old bounds fixed. This is a semigroup
by multiplication since $p^2=p$. It contains every actual new entry of $p$
by duplication. Different extra positions may use different proofs.

Write $B=B_p(b)$. Order by inclusion the distinct sets
$$
             xB,\qquad x=xa\text{ for some actual new entry }a\text{ of }p .
$$
These are the cyclic subsets for the right action of $B$ on $K$.
In particular $x\in xB$, so $yB\subseteq xB$ iff $y\in xB$ for the
indicated representatives. Let $r_p(b)$ count **unordered incomparable
pairs** of these sets. It lies between $0$ and $\binom q2$.

**Strict descent.** Let $t$ be the insertion output, $b$ the least depth of $t$.
Measure the same input $p$ first at its least depth and then at $b$. At an old insertion
the depths agree. At a new insertion they are $b-1,b$.

Put $B=B_p(b-1)$, $B'=B_p(b)$ and $d=emf$.
Then $d\notin B$, since projecting the extra $d$ into the merged position
would give $t$ more cheaply. But $d\in B'$ by inserting on duplicates
of $e,f$ and retaining $p$. Increasing the depth gives an order-preserving
surjection $xB\mapsto xB'$ on a fixed set of representatives, so it can
only lose incomparable pairs.

It loses at least one. The elements $e,f,d$ are allowed representatives
since $e^2=e$, $f^2=f$, $df=d$. We have $d\notin eB$ but $d\in eB'$
since $ed=d$. This settles the case where $eB,dB$ were incomparable.
Otherwise they merge. Now $dB,fB$ were incomparable. Indeed $d\notin fB$,
and $dx=f$ with $x\in B$ would give $d^{n+1}x=d^n$ for every $n\ge1$.
Right multiplication by $x$ would permute the finite set of positive
powers of $d$, forcing $d=fx^k\in B$. Thus the pair $dB,fB$ either
disappears or has the same incomparable image as the distinct pair
$eB,fB$. In either case
$$
                          r_p(b)+1\le r_p(b-1).
$$

**Between consecutive insertions.** The next input outwards is
$Q=L t R$, with products only, hence of least depth $b$. Empty contexts
are units. We prove $r_Q(b)\le r_p(b)$. Write $B'=B_p(b)$, $C=B_Q(b)$.

Choose one $x$ per ideal $xC$ and an actual new entry $\ell c r$ of $Q$
fixing $x$, split along $L,t,R$. In the left projection $p_L$ of the
input, the entry corresponding to $c$ is $a=c$ if retained, $a=e$ if
merged. In both cases $a^2=a$, $ac=c$. Put
$$
                  u_x=x\ell a,\qquad u_x a=u_x,\qquad u_x c r=x .
$$
For $y$ use primed letters. Then
$$
 u_y=u_x g,\quad g\in B'
 \quad\Longrightarrow\quad y=x\ell a g c' r'\in xC .
$$
Indeed use the ordinary product $L\,p_L\,p_L\,t\,R=Q$.
In the extra position use respectively $\ell,a,g,c',r'$, by duplication
and projection of the proof with extra $g$. This respects the inherited
old bounds, and all factors cost at most $b$. Consequently
$xC\mapsto u_x B'$ is injective and sends incomparable pairs to
incomparable pairs.

Thus, going outwards, the rank never increases between inputs and
decreases for each new insertion. Count the last insertion by its own
drop, even if there is no further input. This proves the bound.

## A refinement for direct powers

One may count only incomparable pairs $xB,yB$ for which the ambient
two-sided ideals $KxK,KyK$ are comparable. This condition is independent
of representatives since $xB=yB$ implies $xK=yK$. The transfer preserves
it since $u_xK=xK$. In the strict step $d\in eK\cap Kf$, and in the
merge case $eK=dK$. All the pairs used to prove a loss are therefore
counted.

The resulting budget is bounded by the number of unordered pairs of
distinct elements of $K$ with comparable two-sided ideals. For $K=M^n$
put $a=|\{(x,y)\in M^2:y\in MxM\}|$ and
$c=|\{(x,y)\in M^2:MxM=MyM\}|$. The budget
$$
                    a^n-\frac{c^n+|M|^n}{2}
$$
suffices, by coordinatewise comparison, counting strict comparisons once
and ties between distinct elements twice before dividing ties by two.
For the two-element semilattice this gives $3^n-2^n$.

Ambient **right** ideals alone do not support this refinement. In the
two-by-two matrix units with zero and identity, take
$e=e_{11}, f=e_{22}, d=e_{12}, B=\{0,e,f,e_{21}\}$. For actual
entries $e,f$ the representatives are zero and the matrix units.
Within either row the second column reaches the first, and every
representative reaches zero. There is no incomparable pair with
comparable ambient right ideals, even though $d=edf\notin B$.
This is a local obstruction to that counting argument.

## Assessment

The main proof uses one additional reading and the existing absorption
$p_Lt=t$. It removes the maximization over lists of equations and the
attempt to enlarge such a list. The cost is to compare consecutive
insertion inputs across a product. Only at those inputs does one have
the semigroup needed for the order. In particular $xB$ need not be a
right ideal of the whole of $K$.

The finite calculation, the two-cut proof, descent from refinements,
and termination by erasure require no other change. The smaller bound
may be used for each fresh branch, or the old larger budget may be kept
by monotonicity. Neither estimate is claimed optimal. The direct-power
refinement is optional.

# How much of a premise must a comparison edge remember?

**Separate research on ideal structure.** This sharpens a multiplicity
bound for the ordinary hierarchy. The [general decidability proof](FUTURE.md#goal-of-the-current-proof-search)
does not use this refinement.

Research on [Paperman III](../clean-13/paperman-ideals.tex), ordinary
hierarchy, §§1–4. We keep the same termination proof. There is no
search over finer quotients. [The separate alphabet argument](paperman-minimal-ideal.md)
eliminates the comparison altogether in a class of instances.

## A smaller comparison edge

Let $\ell(M)$ be the maximum number of distinct principal left ideals
in a regular $\mathcal J$-class of $M$. In other words, count the
$\mathcal L$-classes in each such class and take the maximum.
If the unfolding of $Q$ has $r$ vertices, then $K_Q=M^r$, so
$\ell(K_Q)=\ell(M)^r$ by componentwise divisibility.

**Theorem.** Keep III's bounds on input edges. For a merge on a root
edge of level $k>1$ heading to $S$, write $Q=T^+$ as in III. Attach
$Q$ to $S$ at level $k-1$ as before, but give the new edge the bound
$$
                   \ell(K_Q)\quad\text{in place of } |K_Q|.
$$
Keep each edge's assigned bound whenever that edge is copied. For
**every** $(d,b)\in U(S')$ add the generators
$$
                      \operatorname{merge}_i(b^\omega,d)
$$
at the allowed positions. Level one, diagonal generators and product
closure are unchanged. No call to compute $U(Q)$ separately is needed.

This computes the projected monoids of the families with these assigned
bounds, hence the original realization images on input trees. The
auxiliary tables can change. Only the *new comparison edges* receive
the smaller bound. In particular the input to separation still has
bound $|M|$.

## Attainment for one principal left ideal

Fix $K=K_Q$ and $p^2=p\in K$. At a root $z$ keep $d\in D_S(z)$.
If $p\in D_Q(h)$ for some $z\le_{k-1}h$, a single appended position
can supply
$$
                   (d,b)\in D_{S'}(z),\qquad Kp b=Kp.       \tag{1}
$$
Thus $p b^\omega=p$. Indeed right multiplication by $b$ permutes
the finite set $Kp$.

To prove (1), in §4 use equations $X_i q_i=Y_i$ between principal
left ideals of elements $\mathcal J$-equivalent to $p$. Right
multiplication is well defined since $(Kx)q=K(xq)$. Every intermediate
ideal between such endpoints is still in this list. If $x$ and $xuv$
are $\mathcal J$-equivalent, the two-sided ideal of $xu$ lies between
their equal two-sided ideals. The number of distinct targets is
therefore at most $\ell(K)$.

Here are the checks on the proof of §4. Distinct targets are forced
by the same no-shortcut condition. In a product use the intermediate
ideals after the first factor and after the marked letter. In an
expansion $Xadb=Y$ use $Xq=Xa$ and $(Xad)q'=Y$. All intermediate
ideals lie in the required class. A shortcut extends by the same
prefix and suffix as before, by associativity. The induction on
remaining increases, transfer to the idempotent and Simon argument
use only the bound on list length and these two operations. Splitting,
deletion, and the arbitrary-merge lemma concern the actual tuples,
which have kept all their coordinates. Finally ask for the one
equation $(Kp)b=Kp$, solvable individually by $p$.

## Why this suffices for the computation

**Soundness.** Take $(d,b)$ at roots $z\le_{k-1}v$ by taking tuples
apart. Write $h=v^\omega$. In the ordinary hierarchy
$hvh=v^{\omega+1}\equiv_{k-1}h$, so $hzh\le_{k-1}h$.
Polynomial insertion gives $h\le_k hzh$.
Now $b^\omega\in D_Q(h)$ and its flanks $g,l$ satisfy
$$
                gdl\in R_\rho(h)R_\rho(z)R_\rho(h)
                          \subseteq R_\rho(hzh)\subseteq R_\rho(h).
$$
Use $gdl$ as the actual middle. Idempotence gives the proposed output.

The power identity follows by induction starting at the trivial base.
At the next level insert $v^{\omega+1}$ into $h$ using the preceding
equivalence. This gives $h\le_i v^{\omega+1}$. Multiplication gives
the increasing chain $v^{\omega+n}$, with the factorial subsequence
converging back to $h$. Closedness gives equivalence.

**Completeness.** In an actual merge put $p=(s,e,f)$, grouping all
untouched coordinates as $s$. Its output is $(s,m)$ where $m=edf$.
Use **the output entry itself** as middle. By taking the tuple apart,
$m\in D_S(z)$ at some $h\le_k z$, hence $z\le_{k-1}h$. Apply (1) with
$d=m$ to get $(m,b)$ in the smaller comparison. Write $b^\omega=(t,g,l)$.
Then $p b^\omega=p$ says $st=s$, $eg=e$, $fl=f$. Consequently
$$
                  (s,e)(t,gml)=(s,edf).
$$
The second factor is an algorithm generator. The first is the premise
with its right flank deleted. At level one the same argument uses
$(s,e)(1,m)=(s,m)$ with the unit insertion.

To see that the first factor is already generated, fix the output
tree $T$ and the computed monoid $G_T$, assuming the recursive calls
correct. Restrict the rooted families simultaneously to tuples whose
every root subsequence projecting onto $T$ lies in $G_T$. Only root
multiplicities may vary in this projection. Letters, unit, products
and limits preserve the restriction. A projection omitting a merge
output is a projection of its premise. If it retains the output, keep
both flanks to get $p$ in the original family by deletion. Keeping just
the left flank gives $(s,e)\in G_T$ by the restriction on the premise.
The calculation above proves closure. Leastness completes the argument.

The termination proof in III already allows arbitrary finite counts on
new edges. At bound one the new edge never merges and can be omitted:
its only possible value at $z$ is the diagonal of $\mu(z)$. Every old
derivation lifts with this diagonal, since it is idempotent at an
idempotent root. In this case use $U(S)$ alone.

## Limits of the gain

For the two-by-two matrix units with zero and identity, $\ell(M)=2$
and $|M|=6$. Thus a fresh comparison with $r$ premise coordinates
costs at most $2^r$ positions instead of $6^r$. This compares bounds on
positions, not total runtime.

Making every comparison edge have bound one fails. Map $a,b$ to
$e_{12},e_{21}$. For a single level-two edge, each new level-one edge
would be frozen. Every $(d,b')$ would have $b'$ diagonal at $d$.
Since $d^{\omega+1}=d^\omega$ here, the generators remain diagonal
at every width. But $(ab)^\omega\le_2 (ab)^\omega a(ab)^\omega$ gives
the pair $(e_{11},0)$.

For general monoids this is a reduction in the length of some
recursions and in what the comparison must supply. It retains the
substantial argument of §4 and adds the left-ideal version of its
equations. It does not preserve the claim that a fresh comparison
enumerates all exact middle-premise pairs. The theorem here uses the
ordinary hierarchy. In particular the power identity in the soundness
proof must not be assumed over a group base.

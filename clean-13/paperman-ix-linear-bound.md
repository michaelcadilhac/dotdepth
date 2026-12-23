# Paperman IX · A linear multiplicity bound

This alternative replaces the argument beginning at “The bound” in [§3 of Paperman IX](paperman-ix.pdf). In §§2–7 replace the cap $|K_S|^2$ by $2|K_S|-1$ for each type $S$. All generation and permission sets below use the new cap. Deletion, splitting and the derived rule for merging an arbitrary generated premise at an idempotent work unchanged.

## Theorem

Let $S$ be absent at the root of $T$. Put $K=K_S$, $q=|K|$, $R=R_S$, and write $D_n$ for generation with $n$ new copies. For nonempty subsets of $K$ put

$$
\rho(F)=\max\{|B|: F=XBY,\ X,B,Y\subseteq K\}.
$$

For every profinite source $u$ we have

$$
D_n(u)=D_T(u)\times R(u)^{\times n}
\qquad(1\le n\le 2q-\rho(R(u))).
$$

Set products are setwise and $\times$ denotes Cartesian product. Since $1\le \rho(F)\le q$, the range includes $1,\ldots,q$ and stays within the new cap. Deletion and permission give the inclusion from left to right.

## One additional copy

Passing to a factor cannot increase $\rho$. If $F\subsetneq C=FCF$ then $\rho(F)<\rho(C)$. Indeed for $F=XBY$ maximizing $|B|$ we have $C=X(B\cup BYCXB)Y$, with a strictly larger middle set.

Suppose $(h,s)$ is idempotent in the graph of $D_T$, $F^2=F\subseteq R(h)$ and $C=FR(h)F$. Thus $F\subseteq C=FCF$ and $FC=CF=C$. For $1\le n$ and $n+1\le 2q-1$ we claim

$$
\{s\}\times F^{\times(n+1)}\subseteq D_{n+1}(h)
\quad\Longrightarrow\quad
\{s\}\times C^{\times n}\subseteq D_n(h).
$$

For each $i=1,\ldots,n$ separately merge positions $i,i+1$ around an arbitrary element of $R(h)$. The arbitrary-premise rule gives all tuples with $C$ in position $i$ and $F$ elsewhere, keeping $s$. Multiply these $n$ sets of tuples. Each coordinate receives $C$ once with factors $F$ on either side. This gives the entire Cartesian power, including for $n=1$.

## Attainment modulo a finite morphism

Fix $t\in D_T(u)$ and $n+\rho(R(u))\le 2q$. Induct on $2q-1-n$ plus the unused multiplicities of the old root types. At each $z$, throughout its class under a sufficiently fine finite morphism, we have

$$
R(w)\subseteq R(z),\qquad D_r(w)\subseteq D_r(z)\quad(1\le r\le 2q-1).
\tag{1}
$$

Otherwise take $w_i\to z$ retaining an excluded value, contradicting preservation under limits. Fix such an $\alpha=\eta_i$ at $u$.

If $u=l x r$, $\alpha(v)=\alpha(x)$ and $R(x)\subseteq C\subseteq R(v)$, then splitting and (1) give

$$
R(u)\subseteq R(l) C R(r)\subseteq R(l v r)\subseteq R(u).
$$

Thus $\rho(C)\le\rho(R(u))$. This is why we keep track of factors of $u$.

Call $(x,s)$ with $s\in D_T(x)$ good if some $v$ with $\alpha(v)=\alpha(x)$ satisfies $\{s\}\times R(x)^{\times n}\subseteq D_n(v)$. The same $v$ works for every tuple. Goodness at $(u,t)$ suffices by (1). Good pairs multiply by splitting. Bad pairs contain their limits since a witness at a limit works for all sufficiently late terms by (1).

Generators whose sources divide $u$ are good. For the unit start with $F=\{1\}$. If $R(\varepsilon)=F$ use the unit directly. Otherwise $\rho(R(u))\ge\rho(R(\varepsilon))\ge2$, so $n+1\le 2q-1$. Apply the preceding merge argument at the unit. Letters follow from the diagonal and splitting around the letter. For an old merge at $h$, we have $\rho(R(h))\le\rho(R(u))$. Induction on the premise, which uses one more old copy, appends all $n$ entries at $h$. Repeat the old merge at $h$ by the arbitrary-premise rule, retaining these entries.

## Identical ends

Suppose $(u,t)$ bad. For each $\eta_m$ refining $\alpha$ apply Simon’s factorization forest theorem to products of generators labelled by $(\eta_m(x),s)$. Choose the least height bound admitting a sequence with bad limit whose source divides $u$. Limits of consecutive pieces still have sources dividing $u$, by extraction of both contexts. Generators contain their limits. Binary roots give good limits by minimality. Thus on a subsequence the children have one idempotent label $(c,s)$ and all their limits are good.

Choose $N$ so any sequence of $N$ nonempty subsets of $K$ has a nonempty interval with idempotent product. Colour pairs of cuts by the intervening product and apply finite Ramsey to obtain a monochromatic triangle. Group children into consecutive blocks of length $N$, leaving a bounded remainder.

For each $\ell$ cut after the last block with the first block’s $\eta_\ell$-image and repeat on the suffix. Each cut exhausts an image. Fix this bounded decomposition on a subsequence and take limits. Some piece has bad limit, hence eventually at least three blocks, since boundedly many children give good limits. Let $\ell\to\infty$ and extract simultaneous limits of the children of the end blocks and the intervening product. We obtain a bad $v y v$, suppressing $s$.

Each limiting child of the first block is good by diagonal extraction at fixed $m$. Apply the choice of $N$ to **the permission sets of these limits**. By splitting, $v=l d r$ for a nonempty interval of children with $F=R(d)=F^2$. Use this same factorization at both ends. Removing the good outer factors $l,r$ when present leaves a bad $d z d$, still a factor of $u$, with $d$ good, $z=r y l$ and $\eta_m(d)=\eta_m(z)=c$.

## Common idempotent

Let $m\to\infty$, fixing $s$ on a subsequence. Extract limits of $d,z$. Their common idempotent images force the same idempotent limit $h$. Hence $s\in D_T(h)$ and $s^2=s$. For large $m$, (1) at $h$ applies to $d,z$ and they agree with $h$ under $\alpha$. Put $C=FR(h)F$. Then

$$
R(dzd)\subseteq C\subseteq R(h).
$$

If $C=F$, the witness for $d$ works for $dzd$. Otherwise apply the factor inequality with $x=dzd$, $v=h$ to obtain $\rho(F)<\rho(C)\le\rho(R(u))$. Consequently $n+1+\rho(R(d))\le2q$. Induction at $d$ appends all $n+1$ entries from $F$ at that very source. Transfer to $h$ by (1), then use the additional copy as above. This makes $h$ a witness for $dzd$, again a contradiction.

## Consequences for the algorithm

Use the new bound throughout the finite enumerations and root duplications. Input reduction leaves at most $q$ copies of a type. Compression in §5 appends at most $q$ distinct labellings of a fresh type, which the theorem supplies. The cost argument uses finiteness of the cap and strict decrease on duplication. The ordinary source trees in §6 remain unrestricted. The search of §7 and its Boolean corollary are unchanged.

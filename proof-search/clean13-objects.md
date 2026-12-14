# Which objects does the Paperman proof need?

The [four-page note](../clean-13/paperman.tex) now uses the direct induction
and the shorter finite approximation proof below. The finite algorithm,
both stopping bounds and the hypotheses on the group base stay fixed.
The [previous architecture note](clean12-architecture.md) gives the arguments
they replace.

**Audit.** James and Blondin–Pérez independently checked both limit
arguments and the direct induction, then reread the revised note.
Two qualifications matter. The depth-one applications enable *all*
idempotent inputs on the chosen coordinate. In the group extension,
every successful insertion contributes its empty-label edges even if
its output was already reachable. For neutral $z$ the extra path test
applies to $m$ in $C_1$ and to $q$ in $C_i$ for $i>1$.
The alternative using arbitrary compact sets of factors is recorded
here only. It requires a stronger induction hypothesis.

## The two uses of one coordinate

The target is $\mathcal T$. The only pointwise result needed is the following.
At a profinite word $u$, keep a tuple $p$ obtainable before activating a
coordinate $(k,i)$. With supplier $S$ and all idempotent inputs enabled there,
the greatest possible value of that coordinate alongside $p$ is

$$
                       D(u)=\bigcup_{u\le_i v} S(v).
$$

The old tuple omits the inactive coordinate. Write $P$ for the old family
and $Q$ for the new one. The two applications explain the two arguments
of this operation.

* **One image.** At depth one take the old value $\mu(u)$, take
  $S(v)=\{\mu(v)\}$, and activate only $(0,j)$. The result is exactly
  the set of all upper images required for $\mathcal T$. The same
  specialization for $\alpha$ and a single polynomial closure proves
  the upper lattice formula.
* **One reversed comparison.** Keep $m$ at $z$ and add the set of all
  tuples obtainable at $h$ with $z\le_{i-1}h$. This gives the single
  $q$ the second finite test requires.

Neither application needs the simultaneously greatest tuple $p_n(u)$
or the recursively fully enabled families $P_n$. They can be omitted
without changing the algorithm. The simultaneous theorem remains a
corollary by activating the coordinates one at a time. In contrast, the
freedom to prescribe $p$ is essential to this argument. A larger old
tuple need not give $\pi_k q=m$.

## A direct proof of the finite tests

The former Section 4 defined success of all strict insertion outputs,
an operation $S*_\ell T$, and a recursive condition on its success.
We can state the induction using just what the tests read. It still
requires induction on the comparison level.

Say that a tuple **occurs** if it is in the appropriate table at some
finite stage. For Section 5, **occurs at $u$** means ordinary occurrence
and, if $u$ is neutral, occurrence with a neutral point in the closure of
the path language at some finite stage. In the ordinary hierarchy occurrence
at $u$ just means occurrence. This terminology concerns the finite tests
only. It does not test realization at an individual profinite input.

For a depth-$k$ family $S$ use these hypotheses.

* $C_1(S)$ says that for all $z$, every $m\in S(z)$ occurs at $z$.
* $C_i(S)$, for $i>1$, says the following for every family $T$ of depth
  $n>k$ satisfying $C_{i-1}(T)$. Whenever $m\in S(z)$, $t\in T(h)$
  and $z\le_{i-1}h$, there is a $q\in M_{n+1}$ occurring at $z$ with

  $$
                \pi_k q=m,\qquad t\in q_{n,i-1}.
  $$

**Claim.** If each active coordinate $(k,i)$ of $P$ has a supplier
satisfying $C_i$, then $C_1(P)$.

First observe how to prove $C_i(S)$ for $i>1$ from suitable instances of
the claim. Copy $S$ into depth $n+1$ with the additional coordinates
inactive. Activate only $(n,i-1)$ among the new coordinates, with supplier
$T$ and all idempotent inputs. If the claim applies to this family,
attainment gives a tuple $q$ at $z$ with the required projection and
containing $t$, and the claim gives its occurrence. There is no need to
name the extension or to require success of every insertion in the
definition of $C_i$.

Prove the claim simultaneously at all depths by induction on the numbers of
enabled inputs in $P$ at levels $j,\ldots,1$, in lexicographic order. Count
only the inputs of $P$ itself. Consider any strict semantic insertion from
$t\in P(h)$ at $(k,i)$ with $m\in S(z)$, where $h^2=h$, $t^2=t$ and
$h\le_{\mathcal V_i}z$. Disable that input, obtaining $P^-$. Deletion
keeps $t$ at $h$. We have $C_{i-1}(P^-)$ when $i>1$:

* For $i=2$ this is the induction hypothesis.
* For $i>2$ apply the preceding observation to $P^-$. Each necessary
  extension has the old suppliers and just one new supplier satisfying
  $C_{i-2}$. One input at level $i$ disappeared and only level $i-2$
  gained inputs. Thus the induction hypothesis applies at the larger depth.

Consequently $C_i(S)$ supplies the required $q$ since $z\le_{i-1}h$.
For $i=1$ use $C_1(P^-)$ and $C_1(S)$ directly. The finite test thus
licenses this insertion. In Section 5, $h,z$ are neutral and
$\delta_t\preceq\delta_m$ follows from the actual comparison.

There are finitely many output tuples. Persistence gives a common finite
stage licensing all of them. Generator products and limits now give
$C_1(P)$. For the neutral assertion, label insertion generators by
$\varepsilon$ and letters by themselves. Products approaching $(u,t)$
eventually have tuple $t$. Their path labels agree modulo $\mathcal G$
with the products' first components. A limit of these labels agrees with
$u$. This is why licensing insertion outputs, even if already reachable
as products, still matters inside the proof.

Once the claim is proved, the observation gives every $C_i(P)$ under
the same supplier hypotheses. Induction on family depth discharges those
hypotheses, starting with no suppliers. Apply $C_1$ at depth one with
only $(0,j)$ active. Attainment and soundness give
$\bigcup_N L_N=\mathcal T$.

This replaces a recursive condition on a constructed family by a recursive
condition on the witnesses. It would be misleading to claim that reversal
or the need to combine the two witnesses has disappeared.

## Passing to limits without the tables $Q_x$

Keep splitting, deletion and lifting of the generators as in Section 3.
The remaining difficulty is that along $u_d\to u$, the set $D(u)$ may
contain more than the eventual values $D(u_d)$. The following argument
works with a single prescribed quotient at a time. It replaces the
indexed approximations, the choice of a representative meeting a list
of closed sets, the products of preimages, and the Ramsey argument on
blocks. It uses Simon's ordinary theorem and induction on the same
right-ideal size as deletion.

For a finite quotient $\alpha$, a **bound** for $(u,p)$ at $\alpha$
is simply a set $E\subseteq M_k$ such that

$$
 D(u)\subseteq E,\qquad
 (p,E)\in Q(v)\text{ for some }v\text{ with }\alpha(v)=\alpha(u).
 \tag{1}
$$

We use $c(E)=|E2^{M_k}|$. Bounds multiply since $D$ is multiplicative
and $Q$ is a submonoid. We never take an arbitrary subset of a value
of $Q$.

**One step of refinement.** For each finite quotient $\beta$ there is
a finer $\gamma$ with the following property. Suppose

$$
 (\gamma(v),p,E)^2=(\gamma(v),p,E),\qquad
 (p,E)\in Q(v),\qquad \gamma(z)=\gamma(v),\quad m\in D(z).
$$

Then $(p,E[m])\in Q(w)$ for some $w$ with $\beta(w)=\beta(v)$.
Otherwise take counterexamples along a cofinal increasing sequence of
refinements of $\beta$. Fix $p,E,m$ by extraction and pass to convergent
subsequences. Both $v,z$ tend to the same idempotent $h$ since the
refinements eventually see each finite quotient. Closedness yields
$(p,E)\in Q(h)$ and $m\in D(h)$. Thus $m\in S(y)$ with $h\le_i y$,
hence $h\le_{\mathcal V_i} y$. Insert at $h$ and take $w=h$, a
contradiction since $\beta(v)$ is eventually $\beta(h)$.

**Compact products.** Given $\alpha$ and $r\ge0$, there exists a finer
finite quotient $\gamma$ such that for every compact set $X$ of pairs
$(u,p)$ the following implication holds:

$$
 \begin{split}
 &\text{Every point of }X\text{ has a bound at }\gamma
       \text{ with }c(E)\le r\\
 &\qquad\Longrightarrow\quad
 \text{every point of }\overline{X^+}\text{ has a bound at }\alpha .
 \end{split} \tag{2}
$$

Here $X^+$ denotes nonempty finite products. For $r=0$ there are no
points to consider. For $r>0$ take $\beta$ given by (2) for $\alpha,r-1$,
then take $\gamma$ given by the one-step refinement for $\beta$.

Label the factors in $X$ by triples $(\gamma(u),p,E)$ using bounds as
in (2). We may arrange that each label has a compact set of possible
factors. Indeed, for fixed $\gamma(u),p,E$, the occurrence in (1)
depends only on the label. The inclusion $D(u)\subseteq E$ holds on
an open set since membership in $D$ is closed for each element.
Refine this open cover of $X$ to a finite clopen partition. In
particular every product label $(x,p,E)$ has $(p,E)\in Q(v)$ for
some $v$ with $\gamma(v)=x$, by multiplication.

Consider three consecutive nonempty factors of a string, each itself
a block, all with the same idempotent product label $(e,p,E)$. The
only case we must treat separately is

$$
    E D(z) E\not\subseteq E\quad\text{for some }z\text{ with }\gamma(z)=e .
    \tag{3}
$$

**Strings containing no such triple.** Every limit of their products
with fixed product label $(x,p,E)$ still satisfies $D(u)\subseteq E$.
Apply Simon to the finite monoid of labels and induct on the bounded
height, passing to subsequences. Leaves use compactness of each labelled
piece. Binary nodes use multiplication. At a node of arity at least
three, take limits of the first child, the nonempty middle and the last
child. All three have the same idempotent label $(e,p,E)$ before taking
limits. The outside limits have bounds $E$ by induction. The middle
limit $z$ has $\gamma(z)=e$. The absence of (3) gives the result.
Occurrence at $\gamma$ follows from the fixed label.

**Strings containing such a triple.** Choose a maximal disjoint collection
of inclusion-minimal intervals exhibiting (3), each with a witnessing
three-block decomposition. Every intervening stretch and both end stretches
contain no such triple. The first and last blocks of each chosen interval
also contain none, by minimality.

For one chosen interval of type $(e,p,E)$, any limit of its products
is therefore bounded in the set-inclusion sense by

$$
                  E\,\Big(\bigcup_{\gamma(z)=e}D(z)\Big)\,E .
$$

Indeed, pass to limits of its three blocks and use the preceding paragraph
on the two outside blocks. Put $J=\bigcup_{\gamma(z)=e}D(z)$. For every
$m\in J$, the one-step refinement gives $(p,E[m])$ at the common
$\beta$-image of the interval, which is idempotent. Multiply those
pairs together with $(p,E)$. The resulting $(p,G)$ has $G\supseteq EJE$
since $E^2=E$ and $E\subseteq E[m]$. Moreover, (3) makes at least one
insertion strict, so

$$
               c(G)\le c(E[m])<c(E)\le r
$$

for that factor. Thus we have a bound in the full sense of (1) at
$\beta$ of count at most $r-1$.

Attach each unused stretch to an adjacent chosen interval, attaching
the initial stretch to the first. Each resulting block contains one
chosen interval and at most two stretches. Let $Y$ be the closure of
the set of all such block products. Each point of $Y$ has a bound at
$\beta$ of count at most $r-1$. To see this, fix the finitely many
labels of the pieces by extraction, take their limits and multiply
the bounds just proved. Neither outside factor increases the count.
All strings of this second kind have product in $Y^+$, so (2) at
$r-1$ finishes the proof. No bound on the number of chosen intervals
is needed.

**Application.** Take $X=B_P$, including the unit. Generator lifting
gives the bound $D(u)$ at every quotient and $c(D(u))\le 2^{|M_k|}$.
Thus every $(u,p)\in P=\overline{X^+}$ has a bound at every prescribed
$\alpha$. Along a cofinal chain fix $E$ by extraction. Its witnesses
in (1) converge to $u$. Closedness gives $(p,E)\in Q(u)$ and the
already proved upper inclusion gives $E=D(u)$. This proves attainment.

The order of quantifiers in (2) matters. One must choose $\beta$ before
forming $Y$. An argument that chooses one quotient per block cannot
justify the final application of the induction hypothesis.

## The shorter version I would use in the four-page note

There is a tradeoff in (2). It removes the finite auxiliary table, but
requires a uniform assertion over *all* compact sets of factors. Here
is a different combination. Keep a single finite submonoid and Simon.
Remove the varying precisions, the list of closed sets, the special
representatives and the products of preimages. The first paragraph
adapts the [maximal-count argument](clean7-products.md#removing-the-recursive-restrictions-from-the-proofs-in-5).
The second uses limits of node products directly.

**Finite approximation.** For each finite quotient $\gamma$ take the
image of $Q$ under $(v,p,E)\mapsto(\gamma(v),p,E)$ and close it under
products and

$$
 (e,p,E)^2=(e,p,E)\quad\Longrightarrow\quad(e,p,E[m])
 \qquad(m\in D(z),\ \gamma(z)=e).
$$

Denote the resulting submonoid by $R_\gamma$. These submonoids project
into one another under refinement. Their pullbacks intersect in $Q$.
Otherwise take a point $(u,p,E)$ of the intersection outside $Q$
maximizing $c(E)$. Fix a quotient $\alpha$ separating it from $Q$.
Along a cofinal chain refining $\alpha$, factor $(\gamma(u),p,E)$
into seeds and strict insertion outputs. Some output projects outside
the $\alpha$-image of $Q$, since that image is a submonoid. Its input
has strictly larger count than $c(E)$. Pass to fixed input tuple
$(p',F)$, middle $m$ and witnesses $z_\gamma\to h$ with $m\in D(z_\gamma)$
and $\gamma(z_\gamma)$ the idempotent input image. Then $h^2=h$,
$m\in D(h)$ and $(h,p',F)$ lies in every pullback, hence in $Q$ by
maximality. Insertion at $h$ contradicts rejection at $\alpha$.

**Limits of products.** Fix $\gamma$. Apply Simon to the generators
labelled $(\gamma(u),p)$. Prove by height that for every limit $(u,p)$
of node products there is an $E\supseteq D(u)$ with
$(\gamma(u),p,E)\in R_\gamma$. Leaves use compactness of $B_P$ and
generator lifting. Binary nodes use multiplication and subsequences.

At a node with common idempotent child type $(e,p)$, take the compact
closure of the possible child products of this type at smaller heights.
Assign bounds $E$ from the induction hypothesis on finitely many clopen
pieces of that closure. This is possible since $D(v)\subseteq E$ is
open in $v$. Thus a fixed child bound remains valid at limits of children
with that bound.

Split each string of children into blocks of fixed length large enough
that each has an interval of idempotent product of bounds (Ramsey),
plus a bounded tail. Colour each block by one such product $E$.
Pass to a subsequence fixing the first colour, the first and last
blocks of that colour in their finite labels, and the positions of
the chosen intervals. If these are different blocks, take limits of
the two intervals and of the intervening product. The outside limits
have bound $E$. A nonempty middle has limit $z$ of image $e$.
Multiplying the separate insertions into $(e,p,E)$ gives a bound for
$E D(z) E$. For an empty middle use $E^2=E$. The unused boundary
pieces have bounded length. If the colour occurs just once, keep
the first block unchanged. The suffix has fewer colours, so induction
on their number finishes the argument.

For any $(u,p)\in P$, bounded height now gives such a bound at every
$\gamma$. The possible bounds decrease under refinement and are finite.
One survives all refinements, hence belongs to $Q(u)$ alongside $p$ by
the intersection result, and equals $D(u)$ by soundness.

**Why keep some approximation?** A single exact finite image of $Q$
can have the input $(p,E)$ at one representative and the middle in
$D(z)$ at another. Neither fact permits insertion at the other's
representative. The finite closure explicitly allows this mismatch.
Maximality of the count excludes any resulting error that persists
through every refinement. Simply declaring the image stable would
skip this argument.

For example, take all regular languages for $\mathcal V$, let
$\mu(a)=g$ generate the group of order two, and take $\gamma$ trivial.
At depth one the only set at $u$ is $\{\mu(u)\}$, since the preorder
is equality. In the quotient we can combine the input at $\varepsilon$
with $g\in D(a)$ to obtain $\{1,g\}$. This set never occurs in the exact
image. Refining by $\mu$ separates the two representatives.

## Other choices

* Retain the upper lattice. For ordinary logic one could enumerate
  finite lists of formulas instead, but the extension does not assume
  an enumeration of the base. The finite preorder also supplies a
  separator at stopping. Introduce the upper lattice by its recursion
  and identify it with the pullbacks of upsets, without a second name
  for the one-step preorder.
* Keep the right-ideal count. It is one reason both deletion and
  approximation work. For strictness, $EG=GE=G$ and $E\subsetneq G$
  imply $E\subsetneq G\subseteq G^2\subseteq\cdots$. If $E=GX$,
  right multiplication by $X$ shifts this chain back one place,
  since $G^{n+1}X=G^nE=G^n$ for $n\ge1$. This contradicts eventual
  equality. Thus $E$ itself witnesses strict loss of right products.
* Keep the distinction between an actual tuple and a subset of a
  coordinate. Only the final readout is automatically downward closed.
  At depth one even the trivial monoid realizes the empty request,
  although no generated set is empty.
* The initial tuple is the iterated singleton embedding of $\mu(a)$.
  Since the forced values $\{\beta_k(u)\}$ return in the proof, the
  recursion defining $\beta_n$ earns its place.

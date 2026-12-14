# Derivations and realizations of the same tuple

Research note for [Paperman III](../clean-13/paperman-ideals.tex).
All references to sections are to that note. The algorithm is unchanged.

## The claim

Given a finite morphism $\mu$ and a tree $T$ of comparisons, a realization
at $u$ assigns profinite words to the positions of the tree, starting at
$u$, and satisfies every comparison. We want the tuples of their $\mu$-images.
The single edge $(j,1)$ asks for the pairs used in separation.

Here is a way to organize the proof around a single notion of derivability.
For any prescribed bounds on insertion depth, the recursive algorithm computes
exactly the tuples derivable at some profinite word. With full budgets,
derivability at $u$ is equivalent to realization at that very $u$.
The latter assertion holds for arbitrary quotienting lattices of regular languages
$\mathcal V_k$ and $\mathcal W_k=\operatorname{Pol}(\mathcal V_k)$.
The algorithmic assertion uses the hierarchy in §1 or the group extension
in §5 with its stated oracle and hypotheses.

## One rule at every finite quotient

Fix a finite quotient $\gamma$ refining $\mu$. Keep the tuple monoids
$K_T$ of §1 unchanged. Keep the $\mu$-image at the root of the tuple
and record its $\gamma$-image alongside it.
A pair $(c,t)$ consists of an observed root $c\in\gamma(A^*)$ and a tuple
$t\in K_T$. Start with the unit and, for each letter $a$, the pair of
$\gamma(a)$ and the diagonal tuple of $\mu(a)$. Close under products and
the following insertion rule.

For a root edge $(k,n)$ to $S$, use one more position on the edge in $T^-$.
From
$$
 (c,p)\text{ derived for }T^-,\qquad (d,m)\text{ derived for }S,
 \qquad c^2=c,\quad p^2=p,
$$
infer $(c,r)$ for $T$ if $(c,d)$ is a $\mathcal V_k$-pair of $\gamma$.
That is, some $h,z$ satisfy $\gamma(h)=c$, $\gamma(z)=d$ and
$h\le_{\mathcal V_k}z$. In $p$, merge two entries $e,f$ on that edge into
$emf$, keeping all others, to form $r$. Positions on an edge may be permuted.
Both premises are derived at the **same quotient**. In particular, the
second premise no longer uses an independently defined profinite family.
The comparison witness $h$ need only have image $c$. It need not be
idempotent or support the input tuple at that exact word. This freedom
can produce spurious tuples, as the level-two example below shows.

Depth on an edge counts its insertions along a branch, taking maxima at
products. Equivalently, with budgets prescribed, the first premise spends
one unit on the chosen edge, and the second uses just the unchanged budgets of
$S$. The latter has no copy of its incoming edge. Edges are distinguished
by their occurrences, even for isomorphic subtrees.

Write $t\in D_T(u)$ if $(\gamma(u),t)$ is derivable at **every** finite
quotient refining $\mu$, with the same budgets. The derivations may differ.
This describes the mathematical object. The algorithm does not enumerate
quotients or assume a decision procedure for their $\mathcal V_k$-pairs.
In particular the finite rule uses a premise on $S$. The algorithm at
level $k>1$ instead calls $S^+$ to impose the joint comparison.

The two assertions are
$$
 O(T)=\bigcup_u D_T(u)\quad\text{for all budgets},\qquad
 D_T(u)=\{t:\ t\text{ is realized at }u\}\quad\text{at full budgets}.
$$
For the second assertion the full allowance on each edge to $S$ is
$\binom{|K_S|}{2}$. No named family for realizations is needed.

## Why the same rule works at profinite words

Finite derivations project to coarser quotients. Thus the graph of $D_T$
is a closed submonoid. It is generated as a closed submonoid by the letter
pairs and the same insertions at actual idempotent roots
$$
 h^2=h,\quad p^2=p\in D_{T^-}(h),\quad
 h\le_{\mathcal V_k}z,\quad m\in D_S(z).
$$

Here is a short proof. In $\widehat{A^*}\times K_T$, let $G_\gamma$ consist
of the unit, the letter pairs and the outputs $(h,r)$ with
$\gamma(h)^2=\gamma(h)$, $h\le_{\mathcal V_k}z$, and the two finite premises
derived at $\gamma(h),\gamma(z)$, respectively, with $p^2=p$.
These sets are compact by projection and decrease under refinement.
Their intersection consists exactly of the generators just displayed.
Indeed the finitely many choices of edge, positions, $p,m$ and the compact
choice of $z$ can be made simultaneously by the finite intersection property.
Idempotence in every quotient gives $h^2=h$.

Project only the root by a fixed finite quotient $\alpha$ refining $\mu$.
For all sufficiently fine $\gamma$ refining $\alpha$, the images of $G_\gamma$
at $\alpha$ coincide with the image of their intersection. This follows by
compactness for each of the finitely many possible images. The images of
$G_\gamma$ at $\gamma$ generate precisely the derivable pairs there, by
cutting derivations at the last insertions below products. Thus every tuple
derivable at every quotient projects at $\alpha$ into the monoid generated
by the images of the exact generators. Vary $\alpha$ and use closedness.
The converse follows by projecting the exact generators.

In particular $D_T$ coincides at **all** budgets with the old $P_T$, by
induction on height and then on the root budgets. This is a characterization,
so the separate definition of $P_T$ and the return argument at the end of
§4 can both be dropped. The compactness argument above replaces the latter.

## Attainment and the bound

The generator characterization gives the splitting argument of §2.
For an insertion at $h$ with output $r$, its two input projections
$p_L,p_R$ satisfy $p_Lr=r=rp_R$. Compare a cut of $h$ with $h=hh$ and
split the appropriate projection at lower budget. Products and limits use
equidivisibility and openness of multiplication. The usual argument at
letters also applies. These assertions concern $D_T$ at profinite words.
Splitting can fail at a single finite quotient. For example, on $\{a,b\}$
let $\gamma=\mu$ record length capped at two and parity of the number of
$b$'s. For one level-two position, the root image of $aa$ is the idempotent
image of $bb$. At that image insert $b$ between two diagonal entries, using
$b\le_1 bb$. The upper entry now has odd parity. It cannot split along
$aa=a\cdot a$. At root image $\gamma(a)$ only the diagonal is derivable,
since the only possible insertion factors have root image $\gamma(\varepsilon)$
and then both comparison witnesses must be empty.

For any root edge to $S$ every entry of a tuple in $D_T(u)$ on that edge
belongs to $\bigcup_{u\le_k v}D_S(v)$. To see this use induction on root
budgets and the generators. At a merge the two entries are available above
$h$, and $h\le_k hzh$. Multiply their witnesses with the middle one. The
property is preserved by products and limits. Forgetting an edge preserves
the remaining tuple. These facts already give the easy direction below.

Add an edge $(k,n)$ to $S$ at the root of $T$, obtaining $T'$. Only that
edge needs full budget. Then
$$
 D_{T'}(u)= D_T(u)\times
 \left(\bigcup_{u\le_k v}D_S(v)\right)^n .
$$

For the reverse inclusion use §3 with $D$ throughout. In the generator
step the old middle at $z$ is derivable at $\gamma(z)$ by definition.
In the two-cut step the profinite word of $YZJXY$ has the required root
image. Each middle above it has a witness $z$ with its own derivation
at $\gamma(z)$, giving the finite comparison because
$\mathcal V_k\subseteq\mathcal W_k$. Thus all requested tuples are derivable
at each $\gamma$ with some finite depth on the added edge, possibly depending
on $\gamma$ and on the requested tuple.

The right-action proof in §4 reduces that depth without increasing the
others. On the path through an insertion take its first premise. The second
premise has no occurrence of the added root edge and can be reused when
one duplicates positions. Its comparison depends only on the two root
images. Thus every step in the argument with $B_p(b)$ still works. This
proves the reverse inclusion directly by the definition of $D$. Iterating
from leaves proves the full-budget assertion.

In fact at a fixed $\gamma$ the full bounds can also be imposed *after*
a finite derivation. Reduce one root edge at a time keeping the others
within their old depths, then normalize the middle subderivations on
smaller trees. Hence a tuple is realized at $u$ iff it admits a finite
derivation at $\gamma(u)$ for every $\gamma$, even if the definition
puts no depth restrictions on those derivations.

## Why the recursive calls are exact also at partial budgets

In the ordinary hierarchy, for $\bigcup_u D_T(u)\subseteq O(T)$ apply
the generator characterization.
At level one use the two recursive calls. At a higher level $h\le_{\mathcal V_k}z$
means $z\le_{k-1}h$. Attainment on the fresh edge of $S^+$ puts $(m,p)$
at $z$ with the original budgets inherited. Closure under products and
limits finishes the induction.

For the converse use the stronger induction hypothesis for $D$ in place
of realization. The calls supply $p\in D_{T^-}(v)$, $m\in D_S(z)$ with
$v\le_{\mathcal V_k}z$. This is immediate at level one and uses projection
and the edge-entry property on $S^+$ otherwise.
Put $u=v^\omega$ and $\ell=v^{\omega-1}$. Both powers still admit $p$.
The two entries $e,f$ to be merged are therefore available at some
$x\ge_k\ell$ and $y\ge_k u$, respectively, in $D_S$. Consequently
$$
 u=\ell v u\le_{\mathcal V_k}\ell z u
             \le_{\mathcal V_k}xzy,\qquad d=emf\in D_S(xzy).
$$
Use the exact insertion at $u$ with middle **$d$**. It produces
$edf=emf$ since $e^2=e$ and $f^2=f$. This uses precisely the available
one unit of depth. It also retains all other entries. This is the only
extra argument needed to obtain exactness at partial budgets.

For §5 retain the path languages. The two inductive implications become
$$
 t\in D_T(u)\ \Longrightarrow\ \exists w\in\overline{L_t},\ w\equiv_{\mathcal G}u,
 \qquad
 w\in\overline{L_t}\ \Longrightarrow\
 \exists u\equiv_{\mathcal G}w,\ t\in D_T(u).
$$
For the first, the exact insertion generators use neutral roots and neutral middles
and satisfy the same finite comparison as in §5. For the second take
$\ell=u$ at level one, $\ell=v^{\omega-1}$ otherwise.
The existing argument gives $u\le_{\mathcal V_k}\ell z u$ using neutrality
and the finite comparison on the base. Now use the same $xzy$ and $edf$
argument. Products along paths and compactness give the stated implications.
Use the joined morphism from §5 before projecting away the auxiliary component.
The lifting argument below justifies this projection at the original budgets.

## A finite consequence

Fix a finite quotient $\alpha$ refining $\mu$. Project the root of every
finite derivation at $\gamma$ to $\alpha$ and retain the tuple unchanged.
For all sufficiently fine $\gamma$ the resulting table is exactly
$$
 \{(\alpha(u),t): t\in D_T(u)\}.
$$
Indeed this follows at once from stabilization of the projected generators.
For $\alpha=\mu$ the root image is already in the tuple. Thus $O(T)$ is
the eventual table after projection. This fact supplies no test for whether
one particular quotient is sufficiently fine.

One can also compute the displayed table by running the algorithm with
$\alpha$ in place of $\mu$ throughout. Keep the given budgets unchanged.
Give each **fresh** edge its full budget for its actual enlarged tuple monoid.
Retain the root image under $\alpha$ and project the tuple back to $\mu$.

To check this, finite derivations with the finer labels project to those
with the coarser labels. Conversely fix $\gamma$ refining $\alpha$ and lift
any finite derivation with the coarser labels, keeping its root image at
$\gamma$. At an insertion take an idempotent power of the lifted input.
This preserves the root image $c$ and projected input $p$, both idempotent,
and costs no depth. Lift the middle independently. At a fixed $u$ the possible
lifted tuples are finite and decrease under refinement, so there is a common
lift. This argument applies also when joining $\delta$ for §5.
The recursive algorithm needs no stabilization threshold.

## Two distinctions that remain essential

**One quotient can give a false positive, even at full budget.**
Adapt the [separated-witness example](clean6-finite-search.md#the-question-and-the-first-loss-of-information).
On $E,O,X$, let $a$ exchange $E,O$, let $b$ send $O$ to $E$ and $E$ to $X$,
and let $c$ act identically. All letters fix $X$. Compose left to right,
record the presence of $c$ by a bit, and collapse both constant-$X$ values
to $0$. Take $\gamma=\mu$ this morphism onto its image.
Write $g=\mu(a), B=\mu(b), C=\mu(c), p=gB$.
Then $g^2=1$, $B^2=0$ and $p^2=p\ne0$.

For the single edge $(2,2)$ start in its premise with three positions.
Derive three entries $g$ at root image $1$ by
inserting from the unit, independently in each position, then multiplying.
Indeed $a\le_1 a^\omega$. Multiply by the diagonal for $b$ and square to
obtain $(0,p,p,p)$. Since $c\le_1(cbb)^\omega$ and
$\mu((cbb)^\omega)=0$, merge two entries around $C$. This gives
$(0,p,pCp)$ at depth two. Both middles have letter derivations at a leaf.
But the two nonzero entries disagree about the presence of $c$, which
$\le_2$ preserves in both directions. They cannot be realized together.
The two root witnesses for the same finite image cannot be exchanged.

**Partial depth is a real restriction.** For a level-one edge to a leaf,
at zero depth every tuple is diagonal. At $\varepsilon$ the upper word
$a$ is allowed and may have $\mu(a)\ne1$. Thus dropping budgets from
the semantics of intermediate calls would lose information.

## Assessment

This route removes one independent definition and one passage back from
finite derivations. It proves more about intermediate outputs. The essential
costs remain the compact generator argument, the two cuts and the descent
under right multiplication. A finite derivation at one quotient, survival at
all quotients, and a realization are still logically different assertions.
The first two now use one rule. The theorem identifies the last two at full
depth. There is no need to define relations on arbitrary topological monoids.

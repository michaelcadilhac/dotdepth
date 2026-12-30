# Scientific record for clean-7

## H0. Scope and status before the first build

This continues [clean-6 G0–G11](../../clean-6/records/science.md)
and [the independent deletion audit](../../../proof-search/clean6-deletion-audit.md).
The preserved [H source](../../clean-6/main.tex) has SHA-256
5db133dbf2eb82517ae06e8988abdc38768cb2b640bbd1770ec41e7c718675be,
matching its [manifest](../../clean-6/records/current.sha256).
The audit has SHA-256
1275a511ebd136d4834945b4d77666bbf0c18039e6401053b8bc32d49fc4bf25.
The [brief](../brief.md), [structure](../../../proof-search/clean6-structure.md),
[proposal](../../../proof-search/clean6-deletion.md),
[finite computation](../../../proof-search/clean6-finite-search.md),
[structural argument](../../../proof-search/clean6-intrinsic-search.md),
[approximation proof](../../../proof-search/clean6-approximation.md)
and [worked example](../../../proof-search/clean6-example.md) are the
supporting records. H1–H10 specify which arguments apply in this version.

I approve implementing this mathematics under the hypotheses below.
The first manuscript and its two editions still need checking against this
record. This assessment neither certifies an as-yet unexamined edition
nor reports a student or reviewer verdict.

* Use simultaneous least families $P_X(u)$ for one morphism. The symbol
  $X[u]$ in the independent audit means $P_X(u)$ here. The finite answer
  for $X$ is $O(X)$. We retain the ordinary greatest-set theorem for
  every quotienting lattice, the common-witness computation at every
  positive logical level, separation, membership, construction of a
  sentence on positive instances, and the conditional group applications.
* Use the number of right products $|FE|$ throughout. The local monoid
  alternative in the finite search and the complementary count in G2
  are unnecessary. Use deletion on finite images in H6 in place of
  successive refinements indexed by ranks. Retain the ordinary round
  bound only as a consequence of the same count.
* Prescribed lists of rounds with independent starting morphisms in
  clean-6 G4 are outside the new input class. No equivalence with all
  those lists, witness construction for arbitrary profinite words, or
  time or space improvement has been established. The finite algorithm
  never computes a family at a supplied profinite input. H9 states the
  precise limitation for one representation of such inputs.

## H1. Ordinary question and background

Fix a finite alphabet $A$, a finite monoid $M$ given by its table, a
morphism $\mu:A^*\to M$ given on letters, and a positive integer $j$.
For the effective problem restrict $\mu$ to its reachable image. Two
input automata give a common such morphism by their simultaneous actions.
Over $A^*$ start with the two constant languages at level zero and use
$\Sigma_i=\mathrm{Pol}(\Pi_{i-1})$, $\Pi_i=\mathrm{co}\Sigma_i$.
The logical statement concerns their restrictions to $A^+$.
For a quotienting lattice $\mathcal V$ of regular languages containing
both constants let $\mathcal W=\mathrm{Pol}(\mathcal V)$.
Marked products permit empty factors and zero marks. Finite unions of
these products form a quotienting lattice, also closed under marked and
unmarked concatenation. In [clean-6 §2](../../clean-6/main.tex) the
proof of Lemma 6 superimposes the two mark lists and records membership
in all quotients of factor languages. The intersection of positive tests
at each gap preserves the original requirements by two-sided compatibility.
Letter quotients consume a letter in a factor or at a matching mark.
Unmarked concatenation follows by taking the first letter of the second
factor, with a separate case for the empty word. Boolean closure before
the next polynomial step gives the same logical levels since this step
already contains the preceding class and its dual.

Write $U=\widehat{A^*}$ and suppress hats on extensions in this record.
A word is a simultaneous limit of finite-word images. The finite
coordinates are countable up to renaming. Diagonal extraction gives
compactness, and joins allow any finite number of coordinates to be
tested together. Products of recognizable sets are recognizable by
regular concatenation, density and compactness. Every finite word is
isolated. Multiplication and the idempotent power $u^\omega=\lim u^{n!}$
are continuous coordinatewise. An inequality $u\le_{\mathcal W}v$ means
every language in $\mathcal W$ containing $u$ contains $v$, with languages
extended to their clopen closures. It is closed and compatible with
products by quotient closure and passage to limits.

For this $\mathcal W$ the target is
$$
 \mathcal T=\{(s,F):\exists u\in U,\ \mu(u)=s,\quad
    \forall m\in F\ \exists v\in U,\ u\le_{\mathcal W}v,\ \mu(v)=m\}.
$$
The same $u$ serves the entire set. For compact source and target sets,
absence of comparable witnesses gives a separator by finite intersection
of tests excluding all targets for one source, then finite union covering
all sources. Compactness supplies both finite choices. This includes
empty sets by the constants. Thus, for languages with accepting image
sets $I,J$, separation holds exactly when $(s,\{m\})$ is absent for all
$s\in I,m\in J$. Taking the complement as second input gives membership.

Two further facts proved in [clean-6 §2.3](../../clean-6/main.tex) are
used throughout. If $u_1 c u_2\le_{\mathcal W}v$ with $c$ a letter or
$\varepsilon$, then $v=v_1 c v_2$ with $u_i\le_{\mathcal W}v_i$. Test
finite intersections on both factors, form their product with $c$, then
pass to a common limit of the resulting factorizations. If $w^2=w$
and $w\le_{\mathcal V}z$, then $w\le_{\mathcal W}wzw$. In a finite
morphism recognizing a marked product and every quotient of its factors,
use representatives of $w,z$. With $k$ marks, $k+3$ copies of the first
representative leave an unmarked interior copy, including the empty
representative interpreted at a cut. Substitution of the second
representative preserves the relevant two-sided quotient. These proofs
apply to each quotienting lattice below.

## H2. Trees and their meaning

At a vertex $X$ with distinct outgoing edges $e$ to $T_e$ use
$$
 H_X=M\times\prod_e 2^{H_{T_e}},\qquad
 \beta_X(a)=(\mu(a),(\{\beta_{T_e}(a)\})_e).
$$
The leaf has $H_X=M$ and $\beta_X=\mu$. Sets multiply setwise, with
unit $\{1\}$. Each edge has a positive level $i$ and a specified
subset of the idempotents of its set monoid. A fresh edge permits all.
Even an edge with no permissions retains its coordinate.

Define the children first. The pairs $(u,t)$ with $t\in P_X(u)$ form
the least closed submonoid of $U\times H_X$ containing the letter pairs
and satisfying all the root rules. It exists by intersection and
contains the graph of $\beta_X$ by products and density. On an edge
with child $T$, require $t\in P_X(h)$, $F=t_e$ permitted,
$h\le_{\mathcal V}z$, and $m\in P_T(z)$. Put
$G=F\cup F\{m\}F$. For strict enlargement place $r$ at $h^\omega$,
where $r=t^\omega$ except that $r_e=G$. A nonstrict output is already
there by powers and limits. Only $F$ must be idempotent. The scalar
remains $\mu(u)$ by every rule, and $t^\omega r=rt^\omega=r$ because
$FG=GF=G$. The group restriction of H8 applies throughout that version.

For the finite pure-order recursion $\mathcal V=\Pi_{i-1}$. For the
**structural** proof one may assign a quotienting lattice directly
to an edge and use its polynomial closure there. In particular, the
ordinary theorem for arbitrary $\mathcal V$ uses a single unrestricted
edge with that base joining two one-vertex trees. Its tuples are exactly
$(\mu(u),F)$ for $F$ in the least ordinary family at $u$. Attaching
the forced scalar to any solution of the ordinary rules gives a solution
for this tree. Erasing it from the least tree solution gives an ordinary
solution, including the nonstrict rule by powering. The two minimality
inclusions prove equality. H4–H6 give the greatest member at each word.
No algorithm evaluates a comparison or reverses a call for an arbitrary
lattice in this argument.

## H3. Deletion, generators and the optional bound

Fix an edge with child $T$, put $E=2^{H_T}$ and count
$c(F)=|FE|$, where $FE=\{FB:B\in E\}$. Then $1\le c(F)\le |E|$,
and $(AFB)E\subseteq A(FE)$ gives $c(AFB)\le c(F)$.
For a strict enlargement $G$, $GE\subseteq FE$. Equality would make
left multiplication by $G$ permute $FE$ since $G(FE)=GE$. Its orbit
from $F$ starts at $F\subsetneq G$ and never decreases under inclusion,
a contradiction. Thus $c(G)<c(F)$.

Delete only the permission for $F$ on this edge to obtain $X^-$.
Enlarge its graph by all pairs with selected count less than $c(F)$.
This is closed and multiplicatively stable. The deleted rule enters the
added part and every rule preserves it, including powers on untouched
coordinates. Minimality and monotonicity imply pointwise agreement on
every tuple with this coordinate equal to $F$. The proof works with any
fixed initial submonoid on a finite word quotient and any fixed tests
permitting middles there.

Let $B_X$ consist of the unit, letter pairs and all strict conclusions
using the correspondingly deleted premise $t\in P_{X^-}(h)$. Every
such generator occurs. All possible strict conclusions on the full
family are included by deletion. The closed hull of finite products of
$B_X$ therefore satisfies all rules and equals the graph of $P_X$.
The generators form a compact set by the closed hypotheses on $h,z$,
finitely many label choices, and continuity of $h\mapsto h^\omega$.

For the ordinary one-edge family only, begin at stage zero with the
singleton images and in each round add all insertions and close under
products and limits. A pair new at its word in round $n>0$ has count
at most $|E|-n$. For a new insertion its premise must be new in the
preceding round if $n>1$, since the same middle would otherwise have
worked earlier. The update is strict. A new product has a new factor,
and a limit outside the previous closed graph is eventually outside
with fixed finite value. This proves the induction. The lower bound
one gives stabilization by $2^{|M|}-1$ rounds. The stable result is
the least family by inclusion in every solution. This bound does no
work in the occurrence recursion.

## H4. The full-edge theorem and its soundness

Adjoin to $Y$ a fresh full edge to $T$ for $\mathcal W=\mathrm{Pol}(\mathcal V)$,
obtaining $Z$. With $D(u)=\bigcup_{u\le_{\mathcal W}v}P_T(v)$, the
assertion needed for each word $u$, old tuple $t$ and $J\subseteq H_T$ is
$$
 \exists K\ [(t,K)\in P_Z(u),\ J\subseteq K]
 \quad\Longleftrightarrow\quad t\in P_Y(u),\ J\subseteq D(u).
$$
In particular the old projection is exact and the greatest set beside
each old tuple is $D(u)$. The family itself need not be downward closed.

First $P_X(uv)=P_X(u)P_X(v)$ for all trees. Induct on the number of
root permissions using H3. For an inserted generator $r$ at
$w=h^\omega=uv$, compare this cut to $w=ww$. If $w=uq$, $v=qw$,
split $t^\omega=ab$ at $u,q$ by induction in $X^-$ and use $r=a(br)$.
If $u=wq$, $w=qv$, split at $q,v$ and use $r=(ra)b$.
The unit and letters split in their initial graph. The simultaneous
approximation argument of [clean-6, factorization proof](../../clean-6/main.tex)
orders the cuts and cuts a finite product in one factor. Products of
recognizable neighbourhoods are recognizable, so prescribed cuts at
a limit lift along a subsequence. Fix the two finite values on a further
subsequence and pass to closedness. At a letter only the letter generator
can contribute that letter, since the other generators lie at idempotent
words and the letter is isolated. Thus
$P_X(a)=P_X(\varepsilon)\{\beta_X(a)\}P_X(\varepsilon)$.

H1 now gives $D(uv)=D(u)D(v)$ and
$D(a)=D(\varepsilon)\{\beta_T(a)\}D(\varepsilon)$.
For the second formula use the marked cut at $\varepsilon a\varepsilon$
and absorb $P_T(\varepsilon)$ into the submonoid $D(\varepsilon)$.
Membership of a fixed value in $D$ is closed by compact projection.
The requirements $t\in P_Y(u)$, $K\subseteq D(u)$ define a closed
submonoid containing all seeds of $Z$. Old insertions power the new set
and project to old insertions. New insertions project to powers.
For their soundness take $v$ a subsequential limit of $h^{n!-1}$,
$n\ge2$, so $w=h^\omega=vh=hv$. Then $w\le_{\mathcal V}vz$ and
$w\le_{\mathcal W}w(vz)w$ by H1. If $F^2=F\subseteq D(h)$, products
and closedness give $F\subseteq D(w)\cap D(v)$. Thus
$F\{m\}F=FF\{m\}F\subseteq D(w)D(v)D(z)D(w)\subseteq D(w)$.
This proves the forward implication by minimality.

## H5. Attainment on generators and every product limit

Induct on the old root permissions of $Y$, keeping the new edge fixed.
At the unit insert every member of $D(\varepsilon)$ separately from
$\{1\}$, using $\mathcal V\subseteq\mathcal W$, and multiply.
The unit itself needs no strict update. Each factor contains $1$, so
their product gives the whole set by soundness. Sandwiching the letter
generator by these pairs gives its greatest set by H4. For an inserted
old generator $r$ at $w=h^\omega$ from $t$ at $h$, induction on $Y^-$
gives both $(t,D(h))$ at $h$ and $(t^\omega,D(w))$ at $w$ in the
smaller tree with the same new edge. By monotonicity both pairs occur
in $Z$. Use the same old witnesses and multiply at $w$ to get
$$
 (r,D(h)^\omega)(t^\omega,D(w))=(r,D(w)).
$$
H2 preserves $r$. Choose $n>0$ with $D(h)^n=D(h)^\omega$.
With $v$ from H4, $w=(hv)^n=h^n v^n$, so
$D(w)=D(h)^\omega D(v)^n$ is absorbed on the left by $D(h)^\omega$.
This uses no equality of $D(h)^\omega$ with $D(w)$.

To complete each induction step, fix a target word $u$ and use H6 to
enlarge the graph of $P_Z$ to a recognizable submonoid $Q$ stable
on the new edge and unchanged at $u$. Refine its recognizer to
$\beta:A^*\to N$ for the finitely many closed sets of idempotent
words, generator fibres of $B_Y$, and membership fibres of $D$.
Each cell $C_x$ then has a representative $v_x$ of the same coarser
image meeting every one of these closed sets that meets $C_x$.
Indeed if every successive join with the first $n$ morphisms failed,
choose points in bad cells converging on a subsequence. Their limit
belongs to each set meeting infinitely many of these cells and
eventually has the right coarser image. Finiteness contradicts failure.
The representative need not lie in $C_x$. For idempotent $x$ the cell
contains a power $w^\omega$, so $v_x$ is idempotent.

Apply the factorization forest theorem to the finite pairs
$(\beta(w),t)$ of a product of generators $(w,t)\in B_Y$. At each node
of old value $t$ retain a product of cells containing the word and one
$F$ with $D(w')\subseteq F$ and $(t,F)\in Q(w')$ throughout this
product. At a leaf use $D(v_x)$ by the generator result. Binary nodes
concatenate and multiply. At larger arity the children have a common
idempotent pair $(x,t)$. Two disjoint intervals with the same
idempotent product $F$ of bounds give $(t,F)$ at $v_x$ since
$Q$ depends only on the coarser image. At $v_x$, each $m\in D(v_x)$
is permitted. Multiply the separate insertions. The old value and word
are idempotent. Padding all factors except one with $F$ gives a bound
containing $F\cup FD(v_x)F$. A nonempty gap can now be replaced by
$C_x$ since its arbitrary word has support contained in $D(v_x)$.
Adjacent intervals require just $FF=F$.

For $E=2^{H_T}$ put $r=2^{3|E|}+1$. Every $r$ consecutive bounds have
a nonempty idempotent interval by a forest in $E$ with a node of
arity at least three. Within the first $r$ choose one such interval.
Retain the prefix through it. Pair it with the last later disjoint
interval of length at most $r$ with the same product if one exists,
retaining that interval and compressing any gap. Continue after the
last retained interval. This eliminates the chosen product from short
intervals in the suffix. Thus at most $|E|$ steps occur. For children
of length at most $k$ in cells the parent needs at most
$|E|(2rk+1)+(r-1)k$ cells. The bound covers binary nodes too.
Bounded height leaves finitely many closed products of cells. Pass
to a subsequence with fixed old value, product of cells and bound.
Their condition holds at the limit $u$, where $Q$ agrees with $P_Z$.
Soundness in $P_Z$ gives equality. This proves H4 in both directions
without assuming continuity of the whole set $D$.

## H6. Approximation by deleting one permission in a finite image

Fix the graph of $P_Z$ and only the new edge. For each middle $m$ the
words $h$ permitting $m$ form a closed set by projection from the
comparison and $m\in P_T(z)$, including the group condition when imposed.
Replace words by their images under an onto finite morphism $a$, and
start with the image of this entire graph. Close under products and
strict insertions for input sets in a chosen subset $J$ of idempotents,
permitting $m$ at an image if some representative permits it. The word
coordinate of the conclusion is the idempotent power of that image.
Write $Q_a^J$ for the pullback. These recognizable submonoids contain
the graph and decrease under refinement. For full $J$ they are stable
for all actual insertions on the new edge.

For fixed coarse $b$, take successive joins $a_n$ of $b$ with the
first $n$ finite morphisms. By induction on $|J|$, the $b$-projection
of $Q_{a_n}^J$ eventually agrees with that of $P_Z$. The empty case
is immediate. Failure infinitely often would give an insertion
generator outside the desired coarse image along a subsequence,
since the initial image projects correctly and the desired image is
a submonoid. Fix input $t$, set $F$, middle $m$ and output $r$ along
a subsequence. Choose permitting representatives $h_n$. Deletion in
the **finite saturation** by H3 gives $t\in Q_{a_n}^{J\setminus\{F\}}(h_n)$.
A subsequential limit $h$ still permits $m$. The decreasing closed
pullbacks for the smaller $J$ all contain $(h,t)$, hence so does the
graph of $P_Z$ by induction and cofinality. Stability gives $r$ at
$h^\omega$, contradicting eventual agreement of $b(h_n)^\omega$
with $b(h)^\omega$. For each $J$ this proves the intersection identity,
as finite projections separate every excluded pair from the closed
graph. Join tests excluding the finitely many missing tuples at $u$,
then choose a sufficiently fine $a$ with full $J$. This is H5's $Q$.
The finite images of the graph and the permitting sets are used only
for existence. They are not required as computable data.

## H7. Exact finite outputs and termination

For each permitted $F$ on edge $e$ with child $T$ at level $i$, try
each $t\in H_X$ with $t_e=F$ and $m\in H_T$ giving a strict enlargement.
The generator test seeks $t\in P_{X^-}(h)$, $m\in P_T(z)$ and
$h\le_{\Pi_{i-1}}z$. At level one membership in $O(X^-)$ and $O(T)$
suffices independently. At higher levels form $Z$ by adding an
unrestricted edge of level $i-1$ from the root of $T$ to a copy of
$X^-$. Reversal gives $z\le_{\Sigma_{i-1}}h$. H4 with the singleton
request $\{t\}$ makes the test exactly $(m,K)\in O(Z)$ for some
$K$ containing $t$. This keeps the whole old tuple at the same $z$.
Generate a submonoid from the letter values and all successful outputs.

For termination call an edge $(i,T)$ safe when every tree obtained
from $T$ by adjoining finitely many safe root edges of lower levels
terminates, including with zero additions. This is a definition by
induction on $i$. For trees with safe root edges fix a bound on root
levels and induct on the vector counting permissions at the root by
decreasing level. The zero vector needs no calls. Deletion decreases
the vector even if one also adds safe edges below $i-1$. Thus for
$i>1$ the edge $(i-1,X^-)$ is safe. Safety of $(i,T)$ covers both
$T$ and the reversed call. Structural induction makes all edges safe,
with a separate finite bound on root levels for each use of the vector
argument. Each call has finite branching and finite local work.

Induction on this finite call tree gives $O(X)=\bigcup_u P_X(u)$.
Indeed H3 identifies precisely the generators certified above, products
lift by independent choices per factor, and limits add no finite tuple.
For the single edge at level $j$ to a leaf take all subsets of each
occurring second coordinate only at the end. H2 and H4 give exactly
$\mathcal T_j$, including the empty subset.

## H8. Group and mixed bases

Use [clean-6 §8](../../clean-6/main.tex) for the base hypotheses and
jump lemma. The quotienting Boolean algebra $\mathcal G$ of group
languages has a decision procedure for separation of $\{\varepsilon\}$
from **any regular language**. For a quotienting lattice
$\mathcal C\supseteq\mathcal G$, assume an effective finite morphism
$\delta$ and a decidable comparison on its images agreeing with the
base preorder whenever both words agree with $\varepsilon$ on
$\mathcal G$. This includes $\mathcal G$ alone with trivial $\delta$,
and its lattice join with an effective finite quotienting lattice using
the latter's membership profile ordered by inclusion.

Use $\mathcal V_1=\mathcal C$ and
$\mathcal V_i=\operatorname{Lat}(\operatorname{co}\mathcal P_{i-1}\cup\mathcal C)$
for $i>1$. Their polynomial closures are the positive half-levels
$\mathcal P_i$. Indeed the new polynomial closure contains the preceding
class via its previous Boolean base, or via $\mathcal C$ for $i=2$,
and it contains the dual, hence their Boolean closure. The other
inclusion follows directly. Comparing $h,z$ on the generators of the
lattice gives both $z\le_{\mathcal P_{i-1}}h$ and $h\le_{\mathcal C}z$.
The second condition can be essential at $i=2$.

Replace $\mu$ throughout by the reachable image of $(\mu,\delta)$ and
require $h\equiv_{\mathcal G}\varepsilon$ in every insertion. This is
closed, forces agreement of $z$ too, and includes all idempotents.
H3 and H6 use closedness. H5 uses idempotence at the unit and the
forest representative, and copies actual old witnesses without change.
No equality of intermediate restricted and unrestricted families is
required.

For each call construct regular languages $K_t$ by the automaton on
$H_X$ starting at $1$ with final state $t$, letter multipliers and
empty transitions for every successful strict multiplier from all
states. For each syntactic morphism $\sigma$ of a language of
$\mathcal G$, its image is a group as a quotient of a finite group.
Every inserted word $h^\omega$ has image $1$ there. Tracking the tuple
and $\sigma$-image along paths therefore gives exactly the products
of the joint generator images. Limits add no finite pair, so
$\sigma(K_t)=\{\sigma(u):t\in P_X(u)\}$. Each base group language
meets $K_t$ exactly when its closure meets that compact fibre.
Boolean closure and compact separation identify failure of separation
of $\{\varepsilon\}$ from $K_t$ with a single occurrence at a word
agreeing with $\varepsilon$ on the entire algebra. Individual path
labels need not realize the tuple.

Compare $\delta_t\preceq\delta_m$ before powering at every level.
At level one test the two identity occurrences separately. Above it
test the joint occurrence of $(m,K)$ at identity with $t\in K$.
The reverse comparison forces agreement on $\mathcal G$ of the upper
word as well. These tests and the automaton assertion follow together
by induction on H7's call tree. Final occurrence uses nonemptiness of
$K_t$ without a group constraint. Project the scalar and upper images
back to $M$, then take subsets. H1 now gives separation and membership
for all positive half-levels under these hypotheses.

## H9. Logic and examples to retain or verify in the text

[Clean-6 §7](../../clean-6/main.tex) proves the language correspondence
on $A^*$ using branch patterns in negation normal form. Mark positions
existentially, restrict the dual formulas to possibly empty gaps and
take disjunctions. Conversely combine leading existential witnesses
after distributing disjunctions and renaming variables. Fix their order,
equalities and letters. In each component decomposition localize a
quantifier by splitting over components, using disjunctive normal form
for existential and conjunctive normal form for universal. Supply true
or false when the local part is absent so empty components are treated
correctly. The remaining positive Boolean combinations give the marked
products by induction and lattice closure. Only on nonempty words merge
the prefixes into one prenex sentence. Effective sentence enumeration
on affirmative instances checks regularity with assignment tracks,
projection and complementation on valid tracks. For separation by one
prenex sentence on all words, handle intersection of the inputs first.
If $\varepsilon$ is outside the first input, add a fresh existential
test. If it is inside, the first block must be empty. For one block
only the universal language can work, and otherwise reverse the inputs
on positive words at level $j-1$, then prefix the negation of a separator
with a fresh universal quantifier. This preserves the intended empty
word behaviour.

* [The cyclic calculations](../../../proof-search/clean6-deletion-audit.md#check-of-the-cyclic-computation-with-two-reversals)
  give every finite tuple and both profinite reversals. In particular
  $h=a^4$, $w=h^\omega$, $v=\lim h^{n!-1}$ along a subsequence give
  $w=vh\le_{\Pi_1}va^3$, hence $w\le_{\Sigma_2}w(va^3)w$ and
  $aw\le_{\Sigma_2}aw(va^3)w=a^4vw^2=w$. The lengths $4n!+1$ and
  $4n!$ help identify the limits. The finite words are incomparable,
  so convergence alone cannot prove this inequality. For the order-four
  cyclic morphism $D_2(w)=M$ by cubing the strict output at $w$,
  whereas $D_2(a^{n!})=\{1\}$ for $n\ge4$ by isolation. A uniform
  algorithm using only finite-image queries makes a finite transcript
  on $w$ repeated at sufficiently late $a^{n!}$. Hence those queries
  cannot yield exact pointwise evaluation on all inputs. A promised
  particular word or richer representation is outside this inference.
* [The three-state calculation](../../../proof-search/clean6-deletion-audit.md#check-of-the-three-state-obstruction)
  proves that separate occurrence and comparison tests authorize a
  strict false insertion even after final downward closure. The pair
  $p,pmp$ forces incompatible absence and presence of $c$. This example
  excludes that particular shortcut.
* In [clean-6, examples on factors of aba and bab](../../clean-6/main.tex)
  the scattered subwords common to both are $\varepsilon,a,b,ab,ba$,
  all with nonzero image. At level one $aa$ and $bb$ of image zero
  separately give $\{0,aba\}$ and $\{0,bab\}$ as their greatest sets.
  Products at the unit give the whole monoid from the square of
  $\{1,a,b,ab\}$. If one nonzero upper word occurs it is a factor
  of one of those two words, so a zero-image source below it must
  be $aa$ or $bb$. This verifies the two maximal sets.
* The mixed-base example at the end of [clean-6 §8](../../clean-6/main.tex)
  uses monotone maps on $0<1<2$ fixing $0$, $a\mapsto022$, $b\mapsto001$,
  with pointwise order. Since $\varepsilon\le_{\mathcal C}a^\omega$,
  polynomial insertion at the unit and multiplication by $b$ give
  $b^\omega\le_{\mathcal P_1}(a^\omega b)^\omega$. But the latter
  maps to $011$, while the former and the inserted sandwich map to
  $000$. The upset of $011$ therefore forbids dropping the forward
  comparison at level two.

## H10. Imported dependency and remaining scope

H5 uses Simon's factorization forest theorem with the height bound
attributed to Kufleitner §2. I checked [the local statement](../../../src/main-fix.tex)
at lines 398–409 and [the recorded source check](../../clean-1/reviews/reviewer-v1.md)
at line 35. Apply evaluation on the alphabet of a finite monoid $S$
to a nonempty finite sequence. Leaves have height zero, total height
is at most $3|S|$, and internal nodes of arity above two have child
products equal to a common idempotent. Use $S=N\times H_Y$ and $S=E$
in the two applications. The unit generator handles the empty product.
[Clean-4 E10](../../clean-4/records/science.md#e10-scope-dependencies-and-authorization)
records the scope of earlier related-work checks. This is a local-source
assessment. I did not consult the web or conduct a literature priority
search. The general preservation of decidable separation under polynomial
closure of arbitrary quotienting lattices remains unanswered here.
The initial implementation review must still check the two editions,
their claims, examples, references and proof details against H1–H9.

## H11. Scientific assessment of revision B

I examined all 2,362 lines of [the frozen source](../build/b/main.tex),
the [full](../build/b/main.pdf) and [logic-only](../build/b/logic-only.pdf)
editions, and the [build rule](../build.sh). The frozen and working files
matched the [B manifest](b.sha256) at the time of checking. B's source
SHA-256 is 051c280f9cad2a18619fe7b03b0b102a4063bdad7a5fc7fe4023379f4c0c0c68.
The [A](a.patch) and [B](b.patch) patch bodies match the successive
differences from clean-6 H. I independently extracted both PDF texts
and rendered all pages with Poppler at 1100 pixels on the long side,
matching the supplied text and page images byte for byte. I inspected
all 30 full pages. Short pages 1, 3–6, 12–21 and 23–24 are byte-identical
to the corresponding full renderings. I inspected short pages 2, 7–11,
22 and 25–26 separately. The short copy ends with the empty-word case
and its own references. The diagram on page 13 and the mathematical
displays retain all required labels and operators. The two copies use
the appropriate references to Simon and Kufleitner. I found no missing
mathematical cross-reference.

In B, $M_X$ is H2's $H_X$. When an edge is added, B uses $Y$ for
the old tree and $X$ for the new child, hence $D_X$ is H4's $D$ with
$T=X$. In Lemma 26, $Q_\alpha^J$ denotes the finite saturation itself,
where H6 used the same letter for its pullback. B passes to the pullback
at lines 1650–1655. All three distinctions are respected.

**Question and hypotheses.** B 44–97, 126–183 and 193–305 specify
one sentence, the direction of separation, the nonempty domain and the
joint morphism. Equation (2) fixes one lower word before quantifying
the upper images. Example 2 excludes taking unions over lower words
of the same image. B 308–390 gives an ordinary family by least inclusion
at all words simultaneously. Proposition 10 verifies containment
without using completeness. The single insertion compares $h,z$ before
powering. It uses both limiting contexts in H4, and the product with
the extra copy of $F$ is justified by $F^2=F$. B 395–463 describes
existential occurrence and the use of the finite cover in the proof.
The finite morphism in that cover may depend on the target word.
Example 11 and B 853–859 give exactly the uniform finite-query
impossibility of H9, valid also for adaptive queries.

**Background and reductions.** B 503–796 proves the marked-product
closure properties, compactness, product closure of recognizable sets,
the compact separation test, the marked and unmarked cuts and polynomial
insertion used in H1. Compact separation applies to the closures of
the input fibres. The covering argument uses the same lower word in the
forward direction and takes a finite subcover of the compact fibre in
the converse. The empty list also works by the empty cover convention.
The cited related-work assertions retain the qualifications in H10.
The mathematical reasoning does not rely on a literature priority claim.

**The algorithm.** Lemma 12 at B 884–898 counts right products in
the set monoid. Its permutation argument uses the finite orbit of $F$
and order preservation of left multiplication. Examples 13 and 14
compute the two branches in the audit. B 978–986 now justifies the
actual comparison $aw\le_{\Sigma_2}w$ by Lemma 9. The right branch of
the third tree in the diagram is a copy of the second with the further
choice removed. The old edge at the root still has its original
exclusion. Definition 15 and B 1038–1073 retain all coordinates, try
the finite candidates, change only the designated coordinate of the
powered tuple, and compute a submonoid before the final subset step.
Lemma 16 minimizes the count vector only among trees with safe root
edges and the same bound on root levels. The additional safe edges
below the selected level leave the drop strict at that level. This
proves safety of the newly attached edge, without any bound on the
levels already inside its child. Structural induction then covers
arbitrary finite trees.

**Exactness.** B 1144–1186 defines the root rules after the children
are fixed. The rule includes nonstrict outputs, already present by
products and limits. The explicit change of comparison on an edge
for arbitrary $\mathcal V$ authorizes the structural case. Lemma 18
preserves the whole tuple at every word via the enlarged families
of H3. This argument allows extra tuples with arbitrary other
coordinates, valid since only closure under the stated rules is
required for comparison with the least family. Lemma 19's compact
generator set includes the unit. Remark 20's bound starts from round
zero and counts a set as new at its particular word. Theorem 21
requires an unrestricted new edge and gives the maximum separately
for each old tuple at the same word. B 1294–1304 checks both minimality
inclusions for the ordinary theorem with two one-vertex trees, including
the initial images at every profinite word. B 1308–1344 invokes the
finite recursion only for the logical levels. Its reversed test asks
for $m$ and a set containing $t$ at the same $z$. Products lift
independently per factor. Eventual equality of a finite value at a limit
justifies the projected occurrence equality alone.

**Proof of Theorem 21.** B 1368–1465 establishes arbitrary cuts by
induction on root choices. The subsequence argument lifts a finite
collection of prescribed factorizations by recognizable product
neighbourhoods. Both orientations of the cut of $w=ww$ use the smaller
tree and (10). The letter and empty cuts include the unit. Lemma 23
then gives exact products and closed membership above a word. Equation
(11) holds in the original family. In B 1474–1558 the unit insertions
give every requested value together by multiplication, the marked
cut gives the letter formula, and Lemma 25 uses both the trigger and
its power in the tree with the deleted choice. The copied insertion
tests no idempotence on the added set. The replacement of that
set by its maximum at $u$ uses $u=h^n v^n$ and multiplication, as in H5.

Lemma 26 works for every closed stable submonoid in its fixed ambient
product. The proof at B 1614–1648 uses the direction from finer
saturations into coarser ones. The initial image is a submonoid.
Consequently some strict generator must escape whenever the image
grows. Finite deletion applies at the image of a permitting
representative $h_n$ with the same fixed input and middle on a
subsequence. The induction hypothesis is quantified over every coarse
morphism, so it applies to each $\delta$ at B 1640, and the successive
joins eventually refine the chosen refinement. Closedness recovers
one actual premise at the limit. Stability then contradicts escape.
The resulting equality at a fixed word follows by excluding the finite
list of missing pairs. No algorithm for those finite images is assumed.

Lemma 27 and B 1690–1843 finish the induction on the old root choices,
including the zero case. The representative $v_x$ agrees only on the
coarser recognizer, which suffices to transfer the pairs in $Q$.
The generators and membership tests are closed, and an idempotent
image has a power in its preimage. The finite monoids in the two
forest applications are $N\times M_Y$ and $2^{M_X}$. Equation (12)
holds on a whole product of cells. Products of separate insertions
cover $F\cup FD_X(v_e)F$ by padding with $F$, without requiring
equality to that union. A gap uses $K_e$ only when nonempty, and
adjacent intervals give $FF=F$. Rightmost short matches eliminate
each selected product from later short intervals. This proves the
length recurrence in H5. Bounded height and compact products allow
one fixed bound on a subsequence. Agreement with $P_Z$ at the
target word permits use of (11) exactly there.

**Applications and group extension.** B 1855–1999 checks Example 28
and both directions of the logical correspondence. Moving quantifiers
through independent operands at the last step uses nonempty words.
The component decomposition on possibly empty factors uses the local
constants for absent parts. Enumerating sentences follows an affirmative
decision, and the track construction checks each candidate. The
empty-word reduction handles disjoint inputs and distinguishes $j=1$.

B 2001–2179 gives the level-two comparison with both directions, the
oracle for separation of the empty word from arbitrary regular
languages and the finite base comparison limited to group identity
words. Under the latter restriction the actual scalar is carried
throughout by $\theta$. The source condition is closed and includes
idempotents. It is preserved on the copied old generator by using the
same witnesses. B 2191–2293 computes a regular language for each
tuple retaining each syntactic group image. Equation (16) obtains
one identity occurrence by compact separation. The inductive tests
use the two scalar projections before powers and require a joint
identity occurrence on reversal. Every empty transition has a
generator at a word of group image one, and limits add no finite
pair. The final projection uses unrestricted occurrence. Example 35
checks necessity of the base comparison even with both witnesses
idempotent. The open questions at B 2355–2358 extend beyond the
proved scope.

**Finite checks.** I read and reran [the local script](check-examples.py).
The counts and assertions matched [the report](finite-checks.md).
In particular there were 14 labelled tables with 941 permission
choices for the two level-one edges and 16 choices for the cyclic
case. The factor test gave 119 occurrences and 430 output pairs.
The cyclic test checks one successful branch at each of two levels,
including both inherited exclusions at the second reversal. The
three-state and unary checks test supporting examples outside the
current body. These finite computations check the indicated arithmetic,
without certifying the general claims or the profinite arguments.

**Verdict and precision suggestions.** I accept the mathematics of B
in both editions with H0 and H10's scope and source qualifications.
I found no gap in the proofs. At B 1515–1519 the tuple types and
insertion implicitly require $Y$ to have an old level-two edge to a
leaf allowing $\{1\}$ and the cyclic morphism of Example 11. I asked
the writer to specify these choices. I also recommended stating the
unit $\{1\}$ and coordinatewise multiplication for nested set monoids,
describing the idempotent word at B 2203–2205 as the location of the
output, and citing deletion when comparing (14) to (9) at B 2299.
The last point uses equality of premises with $t_e=F$ on the chosen
edge. These are clarifications of the mathematics just checked.
This verdict concerns the frozen B editions only.

## H12. Scientific assessment of revision E

I verified [C](c.patch), [D](d.patch) and [E](e.patch) byte for byte
against the successive changes from B and checked the
[C](c.sha256), [D](d.sha256) and [E](e.sha256) manifests.
E's [source](../build/e/main.tex) has SHA-256
55f2169f43ef8141d8b5e01f31aaa804ff7c54a2ed42beb253d5b64ed2f33f9b.
Both [full](../build/e/main.pdf) and [logic-only](../build/e/logic-only.pdf)
PDFs agree with their supplied text and page images on independent
extraction and rendering as in H11. I read the changed passages in
context and inspected the distinct changed renderings. The 30 full
and 26 short pages retain the proof references and the tree labels.
Rerunning [the finite checks](check-examples.py) reproduced H11's
results within the same limits.

**Overview and powers.** E 91–99 and 893–918 count the products $FY$
in the whole set monoid. The strict drop concerns enlargement by
insertion, exactly as in H3. The singleton unit and coordinatewise
multiplication now apply explicitly also to the iterated monoids.
For E 446–459 take one unrestricted edge between leaves as in H2.
Project the enlargement of Lemma 26 onto word and set. A rule for
a set may use any old scalar beside it at that word, since the
updated set is independent of the scalar. Projection preserves
stability and dependence on a finite image, with exact agreement
at the chosen word. The old leaf has just unit and letter generators.
The bounded products of closed cells in H5 therefore cover all
finite words, with one bound throughout each product by (12).
A product recurring along a subsequence contains the limit, where
$D(u)\subseteq F\in P(u)$ gives equality by Proposition 10.
This argument never requires finding the approximating morphism.
At E 683–690 the exponents $n!$ and $2n!$ eventually lie in the
periodic range with residue zero. The stabilized value equals its
square in each coordinate. The same reasoning gives
$(a^4)^\omega=a^\omega$. The finite-query limitation in H9 still
concerns a uniform evaluation procedure.

**Calls and generators.** E 968–1036 shows $e^\omega=e$ for the unit.
Both level-three edges in the last tree forbid insertion from $\{1\}$.
The copy of the middle tree also forbids insertion from $\{e\}$ on
its level-two edge. The test on the fresh level-one edge still has
the unit available after excluding $\{f\}$. The diagram and products
thus use exactly the copies in H7. E 1038–1139 preserves the algorithm
and minimizes the vector of root choices among counterexamples with
a fixed bound on root levels. The additional safe lower edges cannot
change its first strict decrease. E 1155–1158 and 1236–1244 distinguish
leaf images and tuples and retain precisely the strict generators of H3.

**Lifting and approximation.** E 1534–1547 now fixes Example 11's
cyclic morphism and two unrestricted level-two edges to leaves.
The old insertion at $h=a^4$, $z=a$ gives $(1,\{1,g\},\{1\})$ at
$a^\omega$. The old unit still occurs there by powers and limits
with insertion from $\{1\}$ forbidden. H5 for this smaller tree gives
$(1,\{1\},M)$ at the same word. Multiplication restores $M$ alongside
the desired old pair. E 1595–1678 states stability with $h\in U_m$ as
a condition on the source, powers the word and old tuple and updates
the set. Deletion in the finite saturation counts only this set, so
any fixed initial submonoid works, including the finite image in H6.
At E 1805–1818 the list of separate insertions is always nonempty.
Indeed $\beta_X(v_e)\in P_X(v_e)\subseteq D_X(v_e)$ by density and
reflexivity, even with the group restriction. Nonstrict outputs are
powers. Thus the shortened product argument still yields the bound
of H5, including the case of adjacent blocks.

**Group scope and verdict.** E 2030–2037, 2186–2196 and 2226–2231
keep the comparison at the original words, intersect $U_m$ with
the closed identity condition and locate the output at $h^\omega$.
The first word need not be idempotent. Its powered output word has
group image one, permitting the empty label in E 2281–2299.
At E 2321–2325 the trivial-base specialization uses Lemma 18 to
compare (14) and (9) for the specified candidate with $t_e=F$.
Only these premises must agree after deletion. This closes all four
H11 suggestions. I accept the scientific content of both frozen E
editions under H0 and H10. The arbitrary-lattice result remains
structural, the effective results retain H7–H9's inputs and hypotheses,
and the external dependency and open questions are unchanged.

## H13. Scientific assessment of revision G

I verified [F](f.patch) and [G](g.patch) against E and F respectively,
along with both [F](f.sha256) and [G](g.sha256) manifests. The frozen
[G source](../build/g/main.tex) has SHA-256
03761c6df563f892e50faf2d6e14246cb597f3702d392c78c4a5b3e97908a721.
The working source and both PDFs matched G at the time of checking.
Independent text extraction and rendering of the [full](../build/g/main.pdf)
and [logic-only](../build/g/logic-only.pdf) editions matched the
supplied copies. I inspected every rendering changed from E, full pages
2, 11–12, 14 and 17–30 and short pages 11–12, 14 and 17–23.

The reminders in F preserve the following dependencies in G.

* G 862–868 and 1089–1092 distinguish $\mathcal T$, with one common
  witness per pair, from evaluation of $D(u)$ given finite-image
  query access to $u$. The same finite transcript at a sufficiently
  late $a^{n!}$ gives the H9 contradiction. In Lemma 12, $U,V$ are
  arbitrary set factors. The inclusion $(UFV)E\subseteq U(FE)$ gives
  H3's inequality even for empty sets.
* G 1328–1355 identifies the pre-product values as the tuple projection
  of $B_X$. The permission removed in $X^-$ is exactly $t_e$ on $e$.
  The new lower edge goes from $Y$ to a copy of $X^-$, so the pair
  $(m,K)$ at $z$ retains both $m$ and the requirement $t\in K$.
  Lemma 22 uses the same deletion to split $t^\omega$ in the smaller
  tree. Lemma 24's $\beta_X(a)$ is the initial letter tuple. The
  equality for $D_X(a)$ still allows other values at $a$. Lemma 25
  removes only the old permission in $Y$ and retains the same full
  new edge in the inductive call. This is precisely H5's lifting step.
* G 2179–2190 makes the same deletion explicit in (14), preserving
  both identity constraints. G 2315–2320 projects the images above
  each common first word back to $M$ and still takes subsets for
  that word. There is no union over words sharing just one image.

G inserts a page break after the derivation of (14) in the proof of
Theorem 34. Only full pages 28–29 changed from F. Page 29 retains
both transition types, the argument for (15) in both directions and
the final projection with unrestricted occurrence. F and G short
PDFs are byte-identical. I approve the scientific content of both
frozen G editions. H0–H12's hypotheses, source qualifications and
limitations continue to apply. No scientific correction is outstanding.
This verdict is separate from the student and reviewer assessments.

## H14. Scientific assessment of revisions H and I

I verified [H](h.patch) and [I](i.patch) byte for byte against the
successive changes from G, and checked the [H](h.sha256) and
[I](i.sha256) manifests. The [H source](../build/h/main.tex) has
SHA-256 b7af7308b1fc0bfabc4d280c47a80c8276505c514fdd4e24680788314749c89c.
The [I source](../build/i/main.tex) has SHA-256
83a75a89455ece6c701df043c37e8b8aa46838d33232af1f075dbff6072d427b.
The working files matched I when checked. I independently extracted
the text and rendered all pages of both editions of H and I with
Poppler as in H11. Each PDF page matched its supplied rendering.
An obsolete image numbered 31 in H was identified and removed from
the review directory. Both full PDFs have 30 pages and both short
PDFs have 26. I inspected all changed renderings of the
[full](../build/i/main.pdf) and [logic-only](../build/i/logic-only.pdf)
editions against G. Page 7 alone changed in each edition from H to I.
Rerunning [the finite checks](check-examples.py) gave H11's counts.

**The overview on page 7.** The [G student](../reviews/student-g.md)
and [G referee](../reviews/referee-g.md) correctly identified a missing
explanation. Equal idempotent products of bounds alone give no
comparison of an outer word with a gap word. A proposed shortcut
using the gap word $y$ on both sides of the comparison would supply
only $\hat\mu(y)$ directly. The required bound must cover $D(y)$ for
every $y$ in the preimage, and $y$ may also fail the group condition
of H8. H and I 461–486 instead use the representative of Lemma 27.

In the word specialization of H5 and H12, let $\alpha$ recognize
the enlarged family and use the refinement $\beta$ in the forest.
At an internal node of arity at least three each nonempty block of
children has the same idempotent $\beta$-image $e$. For
$K_e=\hat\beta^{-1}(e)$, the representative $h=v_e$ has the same
$\alpha$-image as every word in $K_e$. It is idempotent because
$K_e$ meets the closed set of idempotents, and it satisfies
$D(y)\subseteq D(h)$ for all $y\in K_e$ by the closed membership
conditions. The overview correctly avoids assuming $h\in K_e$.
Multiplying the bounds along either chosen block gives $F$ in the
enlarged family at a word of $K_e$, hence at $h$. Each $m\in D(h)$
has a witness $z$ with $h\le_{\mathcal W}z$, giving
$h\le_{\mathcal V}z$ by $\mathcal V\subseteq\mathcal W$.
Insert separately from $F$ at $h$. The product stays at $h$ by
idempotence and contains $F\cup FD(h)F$ by padding from $F$ and
using $F^2=F$. Its availability transfers to the entire preimage by
agreement on $\alpha$. Between the retained blocks, replacing any
nonempty gap by $K_e$ therefore preserves a bound, since
$D(w_1 y w_2)\subseteq FD(y)F\subseteq FD(h)F$ on that product.
Adjacent blocks require only $FF=F$. The rightmost short match
eliminates the chosen product from the remaining short intervals
as in H5. This resolves the scientific substance of B1.

**Covering.** The wording at H 496 could be read as allowing an
arbitrary class. For $\mathcal W=\{\{a\},\{b\}\}$ the two members
cover $\{a,b\}$ and both miss $\{\varepsilon\}$, yet no member
separates these inputs. I 496 specifies a quotienting lattice.
Finite unions now explicitly give a single separator for a list of
length one. This also matches the hypothesis used after Lemma 7
for the characterization by absence of a common first witness.
This closes the scope issue raised while checking B2.

**Other reminders.** In both editions Lemma 12 still uses the
monotone orbit from $F$ to its strict superset $G$, which cannot
return to $F$ under a permutation. Definition 17 identifies the
letter seed and tests only the allowed input coordinate $t_e$.
All other coordinates take their idempotent powers. The proof of
Theorem 5 names the original family of Definition 4 and preserves
the two minimality arguments at leaves with one unrestricted edge.
The proof of (11) uses the upper tuple sets $D_X$ with the same
product and closed membership properties as $D$. Theorem 21 starts
with the inclusion (11), then fixes one old tuple at the chosen
word and obtains every upper value alongside it. The last step
uses agreement of $Q$ and $P_Z$ exactly there, so (12) and (11)
give both inclusions for the chosen bound. Example 28 returns to
the same eight-element monoid. These changes preserve the types
and quantifiers in B3–B6, B8 and B9.

**Group extension and verdict.** In the full edition, I 2197–2231
uses $\theta=(\mu,\delta)$ and the additional restriction throughout
the trees in (14), as requested in B7. I 2280–2306 retains the
test on $\delta_t,\delta_m$ before powering, with exactly the
permission for $t_e$ on edge $e$ deleted. At level one the two
separate applications of (16) require actual occurrences in the
identity class. Under this condition (13) supplies the comparison.
At a higher level the fresh edge permits all idempotent sets under
the same first-word restriction. One occurrence of $(m,K)$ with
$t\in K$ at an identity word $z$ gives the required $h$ by
Theorem 21 and conversely. Agreement of $h$ and $z$ on the group
algebra follows from the reversed inequality. The automaton still
uses the powered output words for the empty labels, and ordinary
nonemptiness suffices for the final projection. The short edition
omits the extension and its introductory and bibliographic material.

I approve the scientific content of both frozen I editions. H0–H13's
scope, input representations and local-source qualifications continue
to apply. I found no outstanding scientific correction. This assessment
does not assign a student or referee verdict to I.

## H15. Scientific assessment of revision J

I verified [the change from I](j.patch) and [J's manifest](j.sha256)
against [the frozen source](../build/j/main.tex) and both PDFs.
The source has SHA-256
4713cca2014bf284e6e056b8d6426f8e13458fb780ed2239fa527f824288c20b.
The working copies matched J. Independent extraction and rendering
matched all 30 [full](../build/j/main.pdf) and 26
[logic-only](../build/j/logic-only.pdf) pages. I inspected full page 7
and short pages 7–8, the only changed renderings.

J 494–502 recalls that $(s,F)\in\mathcal T$ requires a common first
witness for the images in $F$. The covering test has the correct
opposite polarity. A finite cover of the first preimage covers its
closure, so one member would contain the witness and meet every
listed preimage. Conversely in the absence of a common witness,
each point of that closure has one failing image. Lemma 7 gives
a language covering the point and missing that image, and compactness
gives a finite subcover, exactly as in J 750–765. For $F=\emptyset$
any point of the first preimage is already a common witness, and the
empty cover works precisely when the first preimage is empty.
The quotienting lattice hypothesis of I remains explicit.

I approve the scientific content of both frozen J editions.
H14 and the preceding dependency and scope checks continue to apply.
There is no outstanding scientific correction in this assessment.

## H16. Scientific assessment of revision K

I verified [the change from J](k.patch) and [K's manifest](k.sha256)
against the [frozen source](../build/k/main.tex) and both PDFs.
The source has SHA-256
264cce96f03d1e10ccefbca805a035efb14163e3e3647b8641bc694af8bf512b.
The working files matched K. Independent text extraction and
rendering verified all 30 [full](../build/k/main.pdf) and 26
[logic-only](../build/k/logic-only.pdf) pages. The first pages
are identical to each other and are the only changed renderings.

K 89–100 now asks whether obtaining $F$ can require insertion from
$F$ itself before introducing the count. This addresses J1 of the
[J student report](../reviews/student-j.md). The answer covers every
occurrence at its own word. If $F$ is not idempotent, no such
insertion applies. For $F^2=F$, an insertion leaving the set unchanged
already follows from $F^{n!}=F$ by passage to the limit at $h^\omega$.
A strict enlargement decreases $|FE|$ by Lemma 12. Products and further
insertions cannot restore the count. Adding at every word all sets
of smaller count to the family with this permission deleted gives a
closed solution of all the rules, without adding $F$ anywhere.
This is Lemma 18 in the one-edge case. Thus the reversed test can
use the restricted premise at the same witness.

I approve the scientific content of both frozen K editions.
The separate exposition question J2 concerns the types at the
second reversal in §1.3. The precise argument in §3.2 and Theorem 21
is unchanged. I recommended making the two roles explicit in the
overview. The present verdict does not cover future edits or assign
a student verdict.

## H17. Scientific assessment of revision L

I verified [the change from K](l.patch) and [L's manifest](l.sha256)
against the [frozen source](../build/l/main.tex) and both PDFs.
The source has SHA-256
aefed82a6445033b40448bb4c9e6c2a6592d6eb71280071f65deac7e0c3291db.
The working files matched L. Independent extraction and rendering
matched all 30 [full](../build/l/main.pdf) and 26
[logic-only](../build/l/logic-only.pdf) pages. I inspected changed
full pages 6–7. The page break before Section 2 brings short pages
8–21 and 23–25 into byte-identical agreement with the corresponding
full renderings, as on short page 6. I checked short pages 2, 6–7,
22 and 26 separately, including the forest citation and the ending
with Remark 30 and the short bibliography.

**Both reversals.** L 409–447 now explains the types in J2 of the
[J report](../reviews/student-j.md). First take $R$ to be the original
level-$j$ tree after the permission for $F$ is deleted. We seek
$(s,F)$ in $P_R(h)$ above a word $z$ of image $m$ for
$\Sigma_{j-1}[<]$. This comparison reverses the one in the insertion
premise. For $j>2$ the new tree $S$ can itself test insertions on
its level-$(j-1)$ edge to $R$. Its input has type $(m',K)$ with
$K\subseteq M_R=M\times 2^M$ and $K^2=K$. The middle pair
$p=(s',F')$ belongs to $M_R$. Its insertion updates the set
coordinate to $K\cup K\{p\}K$ with componentwise pair products.
The scalar is powered as in Definition 17. For the second test
delete the permission for $K$ on this edge, obtaining $S^-$. The
witnesses sought are
$$
   p\in P_R(z'),\qquad
   z'\le_{\Sigma_{j-2}[<]}h',\qquad
   (m',K)\in P_{S^-}(h').
$$
Thus the lower word retains $F'$ as part of $p$ and receives a new
set of elements of $M_{S^-}$ containing $(m',K)$. This agrees with
the copy and the inherited permissions of Example 14. For arbitrary
two trees over the fixed morphism, Theorem 21 permits exactly this
retention for every available old tuple, using a fresh unrestricted
edge. This explains the overview's generalization to earlier tuples
and includes images alone as the leaf case.

**Product closure.** L 457–462 and 481–489 address J3. With the two
leaves of the ordinary specialization, write the enlarged family
as $\widetilde P(w)=\{F:\exists s,\ (s,F)\in Q(w)\}$ for the
recognizable stable submonoid of Lemma 26. If $B\in\widetilde P(x)$
and $C\in\widetilde P(y)$, choose corresponding scalars $s,t$.
Multiplication gives $(st,BC)\in Q(xy)$ and hence
$BC\in\widetilde P(xy)$. Insertion descends by H12 and agreement
at the chosen word follows by projecting the equality there.
Consequently each outer block supplies $F$ by multiplication even
when its factors use extra sets of the enlargement. H14 transfers
$F$ to the representative and the product rule combines the
separate insertions. Only the intervening block is replaced by one
factor of image $e$. In L 1830–1857 availability holds on all of
$K_e$, while the upper bound uses both retained outer products of
preimages. Replacing the whole span by $K_e$ would lose the two
outer hypotheses in the displayed inclusion. The formal proof
keeps them, including the adjacency case.

I approve the scientific content of both frozen L editions. No
scientific correction is outstanding. The claims and limitations
in H0–H16 continue to apply. This assessment checks the implemented
mathematics in J2 and J3 and leaves the fresh reading independent.

## H18. Scientific assessment of revision M

I verified [the change from L](m.patch) and [M's manifest](m.sha256)
against the [frozen source](../build/m/main.tex) and both PDFs.
The source has SHA-256
ca13f9b5f766b185b133e536291efae01d0177f39c0bf0f22901ca7fc9fba831.
The working copies matched M. Independent extraction and rendering
matched all 30 [full](../build/m/main.pdf) and 26
[logic-only](../build/m/logic-only.pdf) pages. I inspected the only
changed renderings, page 21 in both editions and full page 28.

The two clarifications answer the mathematical questions in the
[L report](../reviews/student-l.md).

1. M 1630–1643 identifies the new edge with
   $\mathcal W=\mathrm{Pol}(\mathcal V)$. Membership in $U_m$ uses
   a witness $z$ with $h\le_{\mathcal V}z$ and $m\in P_X(z)$.
   The upper set $D_X(h)$ uses $\le_{\mathcal W}$. Since zero marks
   give $\mathcal V\subseteq\mathcal W$, each $m\in D_X(h)$
   satisfies $h\in U_m$. The converse comparison can
   fail. For the trivial lattice and a letter $a$, one has
   $a\le_{\mathcal V}\varepsilon$, while $A^*aA^*$ prevents
   $a\le_{\mathcal W}\varepsilon$. Lemma 26 still enlarges to a
   submonoid stable on the specified new edge.
2. M 2210–2226 fixes the proposed strict insertion, with
   $t\in M_X$ and $m\in M_Y$. Only $h,z$ are sought in (14).
   Deleting the permission for $t_e$ leaves $M_{X^-}=M_X$ and
   preserves the premise at $h$. With $\theta=(\mu,\delta)$,
   $\delta_t$ and $\delta_m$ therefore specify the base images
   of these same witnesses before powering. The group condition
   and the comparison are simultaneous. The level-one and higher
   tests in H8 still concern exactly this candidate.

I approve the scientific content of both frozen M editions under
the recorded scope and source qualifications. I found no outstanding
scientific correction. The student assessment remains independent.

## H19. Scientific assessment of revision N

I verified [the change from M](n.patch) and [N's manifest](n.sha256)
against the [frozen source](../build/n/main.tex) and both PDFs.
The source has SHA-256
187ece5595af30a632310d10769031f60a0342e6bc90ab3be1d12a4bea55ae36.
The working copies matched N. Independent extraction and rendering
matched all 30 [full](../build/n/main.pdf) and 26
[logic-only](../build/n/logic-only.pdf) pages. I checked each changed
rendering. Pages 19 and 20 are identical across editions. I inspected
both versions of page 22 and full page 28.

The four reminders prompted by the [M report](../reviews/student-m.md)
agree with Definition 15 and the hypotheses of the affected results.

1. In N 1475–1490 the closedness assertion in Lemma 23 ranges over
   all $m\in M_X$. If $m$ never occurs in the tree, its membership
   set for $D_X$ is empty and hence closed.
2. N 1624–1630 recalls $M_Z=M_Y\times 2^{M_X}$ just before the
   stability rule and Lemma 26. Appending the new edge to $Y$
   appends exactly one set coordinate with entries from its child
   $X$. Thus $J$ consists of idempotents in $2^{M_X}$. Its choices
   govern that coordinate alone, including when $X$ is a leaf.
3. N 1771–1794 indexes the finitely many generator tests by
   $l\in M_Y$ and upper membership tests by $m\in M_X$. Both are
   families of closed sets of words. The same refinement can
   enforce all these tests and idempotence as required in H5.
4. N 2258–2269 builds the entire tuple monoid from $\theta=(\mu,\delta)$
   with codomain its finite image. The restriction in (14) affects
   permitted insertions. The automaton still has every tuple as a
   state, and an unattained tuple gives an empty language. For each
   prescribed $r$ the one computed language $K_r$ still satisfies
   (15) for every indicated syntactic morphism.

I approve the scientific content of both frozen N editions under
the previously recorded qualifications. No scientific correction
is outstanding. This verdict leaves the student and referee
assessments independent.

## H20. Scientific assessment of revision O

I verified [the change from N](o.patch) and [O's manifest](o.sha256).
The [source](../build/o/main.tex) has SHA-256
8b6791d73dd570ec0f70e66e74cef17d5854fad181ab3606ed88f0cc3f10a176.
Independent extraction and rendering matched all 30
[full](../build/o/main.pdf) and 26 [logic-only](../build/o/logic-only.pdf)
pages. I inspected page 19, the only changed rendering and identical
in both editions. O 1493 correctly recalls the edge from the root
of $Y$ to $X$. Thus (11) projects the old tuple to $P_Y(u)$ and
bounds the added set by $D_X(u)$, as required by Theorem 21.
I approve both frozen O editions on scientific grounds with the
previously recorded scope and qualifications.

## H21. Scientific assessment of revision P

I verified [the change from O](p.patch) and [P's manifest](p.sha256)
against the [source](../build/p/main.tex) and both PDFs. The source
has SHA-256
e5c2fc6538ccaf557d6d92014440c8c6de45d195bb7384adf701e8b0261ef71a.
The working files matched P. Independent extraction and rendering
matched all 30 [full](../build/p/main.pdf) and 26
[logic-only](../build/p/logic-only.pdf) pages. Only pages 1, 2, 5
and 12 changed. I inspected the common renderings of pages 1, 5
and 12 and both tables of contents.

P 89–100, the explanation of (4) and the §3.1 heading resolve the
ambiguity flagged in the [O report](../reviews/student-o.md). The input
is the set $F$ obtained at $h$. The inserted image $m$ comes from
a comparison witness $z$. Membership $m\in F$ would force
$F\{m\}F\subseteq F^3=F$, so that case never enlarges $F$.
The restriction in the abstract covers all insertions with input
set $F$ while testing for $F$. Lemma 18 preserves each such premise
at its word. As explained before Lemma 12, an insertion leaving $F$
unchanged follows already by products and limits. This reconciles
the abstract with the strict growth argument of §3.1 and H16.

I approve both frozen P editions on scientific grounds under the
recorded scope and qualifications. No scientific correction remains.

## H22. Scientific assessment of revision Q

I verified [the change from P](q.patch) and [Q's manifest](q.sha256)
against the [source](../build/q/main.tex) and both PDFs. The source
has SHA-256
b50750d6ae92b04ce4a7befafffa8b2d1dfdff8c43bf737e40e898d7e3edb5b5.
The working files matched Q. Independent extraction and rendering
matched all 30 [full](../build/q/main.pdf) and 26
[logic-only](../build/q/logic-only.pdf) pages. I inspected pages 12,
16, 17 and 20, the only changed pages. Their renderings agree between
editions. The [finite checks](check-examples.py) passed again.

Lemma 12 now places $m$ in $H$, so $\{m\}\in E=2^H$ both for the
word rules and when $H$ is a child tuple monoid. This leaves the
strict decrease proof intact. Remark 20 returns to $\mu\colon A^*\to M$
and counts distinct $FY$ for $Y\subseteq M$. A genuinely new insertion
after the first round requires a premise new in the preceding round.
Products and limits preserve the resulting upper bound on $c$ for new
pairs. Thus $2^{|M|}-1$ rounds suffice for the simultaneous construction
at all words. The remark correctly distinguishes this from the finite
algorithm.

On page 20, $M$ is the cyclic group of order four in Example 11.
Since $X$ is a leaf, $M_X=M$. Here $D_X(a^4)^\omega=\{1\}$ whereas
$D_X(a^\omega)=M$, as cubing $\{1,g\}$ confirms. Multiplying by
$(1,\{1\},M)$ restores the full new coordinate while preserving
the old insertion result, as required for Lemma 25.

I approve both frozen Q editions on scientific grounds under the
recorded scope and qualifications. No scientific correction remains.

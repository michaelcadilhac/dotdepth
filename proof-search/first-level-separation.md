# How much information about the first level suffices?

## Result

Fix an alphabet. For a quotienting lattice $\mathcal V$ of regular languages write
$\mathcal W_1=\operatorname{Pol}(\mathcal V)$ and
$\mathcal W_{j+1}=\operatorname{Pol}(\operatorname{co}\mathcal W_j)$.
Here $\operatorname{co}$ takes complements, and polynomial closure takes finite
unions of marked products $L_0 a_1 L_1\cdots a_m L_m$.

**Theorem 1.** There is a single effectively presented quotienting **Boolean
algebra** $\mathcal V$ over a six-letter alphabet such that

* separation and covering are decidable for both $\mathcal V$ and $\mathcal W_1$,
* all simultaneous $\mathcal W_1$ comparisons from one common first word
  to arbitrarily many independent second words are decidable,
* $\mathcal W_2$-separation is recursively enumerable complete.

In fact, even two successive $\mathcal W_1$ comparisons with a shared middle
word are undecidable for this base. This distinguishes stars from chains.

Thus both the uniform oracle reduction and the implication for one fixed
effective base fail. The negative result concerns general bases. It does
not challenge the ordinary logical hierarchy or the group-base algorithm.

The distinction is visible in the proof. At the first level one can
shorten an intervening word while keeping its image in the input monoid.
At the second level the same word has to support another comparison.
An unbounded sequence of alternations can support it when every bounded
one fails. This lets the second level see a halting threshold that the
first-level algorithm can ignore.

The main positive result is Theorem 3. For a Boolean base with finitely
many idempotents in its agreement quotient, ordinary first-level
separation does suffice, uniformly given a finite quotient distinguishing
those idempotents. Theorems 2 and 4 give alternative sufficient problems
on finite syntax.

Sections 1–5 prove the counterexample. Sections 6–9 give sufficient
hypotheses for the positive levels, with the stronger conclusion for
arbitrary input trees. The structural input is the attainment theorem
in [Paperman III](../clean-13/paperman-ideals.tex), stated below in the
form used here. The undecidability reduction itself is independent of attainment.

## 1. Comparisons and the structural input

All profinite words lie in $\widehat{A^*}$. We use the same symbol for a
morphism and its continuous extension. For a lattice $\mathcal L$, write
$u\le_{\mathcal L} v$ if $u\in\overline H$ implies $v\in\overline H$
for every $H\in\mathcal L$, and $\le_j$ for $\le_{\mathcal W_j}$.
Write $\equiv_{\mathcal L}$ for agreement. For a Boolean algebra,
comparison is agreement. Quotient closure gives compatibility with
multiplication, first in word contexts and then by continuity. The orders
are closed. Complementation reverses comparison.

Separation asks whether some $H\in\mathcal L$ contains a regular $X$
and misses a regular $Y$. Failure is equivalent to the existence of
$u\in\overline X$, $v\in\overline Y$ with $u\le_{\mathcal L}v$.
More generally, a finite $\mathcal L$-cover of $X$, each member of which
misses at least one of $Y_1,\ldots,Y_m$, fails to exist iff
$$
  \exists u\in\overline X\quad
  \forall i\quad\exists v_i\in\overline{Y_i}\quad u\le_{\mathcal L}v_i .
$$
Indeed, if no such $u$ exists, at each $u$ one of the compact
$\overline{Y_i}$ can be excluded by a finite intersection of languages
true at $u$. A finite subcover of $\overline X$ suffices. The reverse
direction follows by taking closures. Here and below a regular language
is true at a profinite word if its closure contains that word.

We use two elementary facts for $\mathcal W=\operatorname{Pol}(\mathcal L)$,
with $\mathcal L$ quotienting.

1. If $h^2=h$ and $h\le_{\mathcal L} hzh$, then $h\le_{\mathcal W}hzh$.
   Indeed, in a marked product true at $h$, write $h$ as enough copies
   of itself to leave a whole interior copy unmarked. Replace it by $hzh$.
   Compatibility preserves the enclosing $\mathcal L$ factor. This also
   applies if $h\le_{\mathcal L}z$. The reverse implication for $hzh$
   follows from $\mathcal L\subseteq\mathcal W$.
2. If $\alpha t\beta\le_{\mathcal W}v$ for a letter $t$, then
   $v=\alpha' t\beta'$ with $\alpha\le_{\mathcal W}\alpha'$ and
   $\beta\le_{\mathcal W}\beta'$. Use finite intersections of requirements
   on each side of $t$, concatenate with the mark $t$, and use compactness
   of the space of factorizations of $v$. Polynomial closures of quotienting
   lattices are lattices closed under marked products. For the intersection
   assertion, interleave the two lists of marks. Membership of each old
   factor can be checked on the resulting pieces using finitely many
   two-sided quotients and intersections.

Both arguments use the usual profinite factorization facts for regular
products. Existence of a factorization follows by compactness and density.
Two factorizations can be refined together by approximating both with
factorizations of the same finite word, using regular neighborhoods.
For the first argument one may equally take a finite union and choose
one marked product true at $h$.

### The tree theorem used in this note

Take a morphism $\mu:A^*\to M$ onto a finite monoid. Edges of a finite
rooted tree point away from the root. An edge of level $k$ requires
$u\le_k v$ from parent to child. All input multiplicities are one.
An auxiliary edge of multiplicity $n$ to $S$ holds $n$ copies of the
whole subtree. The tuple monoid is
$K_T=M\times\prod_{\rho} K_{S_\rho}^{n_\rho}$, with $n_\rho\le |K_{S_\rho}|$.
A realization assigns profinite words satisfying all comparisons, with
one common word at each vertex. Its finite image applies $\mu$ throughout.

Keep the least family $D_T(u)$ of tuples at root $u$ under diagonal letter
pairs, the unit, products and limits of rooted pairs, and the following
merge. On a root edge to $S$ of level $k$, let $T^+$ have one extra
position within the bound. If
$$
 h^2=h,\quad p^2=p\in D_{T^+}(h),\quad h\le_k z,\quad d\in D_S(z),
$$
replace two adjacent entries $e,f$ of $p$ by $edf$, retaining all
others. The result belongs to $D_T(h)$. Write
$P_T(t)=\{u:t\in D_T(u)\}$ and $U(T)=\bigcup_u D_T(u)$.
The graph is generated as a closed submonoid by the letter pairs and
the actual rooted merge outputs. This follows also by restricting the
graph to that closed submonoid and applying leastness.

We take the following results from III, §§2–4.

* All tuples are realization images. Attaching $S$ at the root of $T$
  by one new edge of level $k$ and multiplicity one gives at each $u$
  exactly $D_T(u)\times\bigcup_{u\le_k v}D_S(v)$, even with inherited
  auxiliary multiplicities. This is attainment. It implies exactness on
  input trees. It holds for unrelated polynomial closures of quotienting
  lattices.
* For $k>1$, form $S'$ by attaching $T^+$ below the root of $S$ at
  level $k-1$ with one position. Each $(d,p)\in U(S')$ with $p^2=p$
  gives the indicated merge output, and these are all actual outputs.
  More precisely its witnesses $z\le_{k-1}v$ give an actual output at
  $h=v^\omega$. Put $r=v^{\omega-1}$ and $q=rzh$. Then
  $q\le_{k-1}rvh=h$, so $h\le_k q$ by the first fact above.
  The tuple $p$ persists at $r,h$. The two flanks there give $edf$
  above $q$, hence above $h$, by multiplication. Using $edf$ as
  middle gives $e(edf)f=edf$. Conversely any actual merge supplies
  $v=h$ by complementation. The same argument at an idempotent $h$
  allows $h\le_1 hzh$ in place of $h\le_1 z$ at level one. Indeed
  the two flanks and the middle give $edf$ above $hzh$, and
  $e(edf)f=edf$.
  For this argument the readings on an edge to $S$ at $u$ belong
  to $\bigcup_{u\le_k v}D_S(v)$, as proved by deletion in III.
* Calls to $S,T^+$ at level one and to $S'$ at higher levels terminate.
  A proof is recalled in §6. All finite enrichments of $\mu$ below
  precede the choice of multiplicity bounds.

In particular a **finite** quotienting base has a direct algorithm.
Include its finite recognizing morphism in $\mu$. For a level-one edge
try $p^2=p\in U(T^+)$ and $d\in U(S)$, testing the base comparison
of the root image of $p$ with its sandwich around the root image of $d$.
Power a root of $p$ to obtain an idempotent root with the same tuple.
The two facts above prove exactness. The finite ordered comparison is
obtained by evaluating all the base languages. For stars at level one
alone this is just induction on the sum of the unused root positions.

## 2. An effective Boolean algebra

Let $A=\{a,b,r,s,t,x\}$, $B=A\setminus\{t\}$, and let $\xi$ erase $x$
and fix all other letters. Enumerate machines on blank input by
$k\ge1$, with any halting time $H_k$ positive. If machine $k$ halts,
put $N_k=k+H_k$. Otherwise put $N_k=\infty$.
The threshold depends on the machine. The alphabet never changes.

Between two consecutive occurrences of $t$ call the intervening word
a complete gap. For a halting $k$ use the regular language
$$
 G_k=\{w\in B^*:\xi(w)=ba^n r^k,\ n>N_k\},\qquad
 P_k=A^*tG_k tA^* .
$$
Only the **presence** of such a gap is recorded. The number and order
of occurrences are discarded. Take $P_k=\varnothing$ for nonhalting $k$.

Let $\mathcal V$ be the Boolean algebra generated by the following languages.

* On words without $t$, any regular test on the erased word.
* On words containing $t$, any regular test on the erased prefix before
  the first $t$ or the erased suffix after the last $t$.
* The occurrence languages $P_k$ for halting machines.

The first two clauses include the distinction between the two cases.
All generators are invariant under erasing $x$. They can be enumerated
as automata by dovetailing machine simulations. To take a left or right
quotient, a new complete gap across a cut needs only the boundary pieces
and a regular test on their concatenation. Old internal occurrences
persist. The new prefix and suffix are obtained by retaining or extending
the appropriate boundary pieces. This proves quotient closure, also for
Boolean combinations.

On finite words agreement means the same case, identical erased boundary
data (the whole erased word in the first case), and the same bits $P_k$.
For profinite words use equality of all regular observations on those
boundary pieces. The pieces are well defined by splitting at the first
and last $t$, or by taking limits of finite words. The resulting maps
are continuous on their respective clopen domains since inverse images
of regular tests are regular.

### The finite shortening calculation

Fix an input morphism $\mu:A^*\to M$, put $m=|M|$, and compute
$$
 J=\{j\le m:\text{machine }j\text{ halts within }m\text{ steps}\}.
$$
Every omitted nonempty detector has $N_j\ge m$. In a finite complete
gap erasing to $ba^n r^j$ with $j\notin J$ and $n>m$, shorten the
$a,x$ part until $1\le n\le m$, preserving $\mu$. Indeed, after
successive occurrences of $a$ two of the first $m+1$ nonempty
prefix products measured from the start of this gap coincide.
Delete the intervening factor and repeat.
No $b,r,t$ is removed. Apply this independently in every such gap.

The resulting word has the same $\mu$-image and the same bits in $J$,
and no other detector holds. In particular, when applying this to $twt$
we preserve $\mu(w)$ itself, since each deletion preserves the product
within the gap. We never have to decide whether an omitted machine halts.

### Effective presentation, separation and covering at the base

Given finitely many regular input languages take their common morphism
$\mu$. To test for a common $\mathcal V$-image in the closures, first
choose the presence of $t$ and the bits in $J$. For words without $t$,
intersect the regular erased images of the restricted inputs. Otherwise
the possible pairs of erased boundary pieces for each restricted input
form an effective finite union of products of regular languages.
Indeed, split a recognizing automaton at the first and last $t$, treating
a single $t$ separately. Intersect these unions and test nonemptiness.

These finite tests are necessary even for profinite witnesses. The
closures of the regular sets and rectangles just used are clopen, and
finite words are dense. Conversely, take finite words with common
boundary data and common retained bits. Shorten the complete gaps in
each word. All languages are preserved and all omitted bits now agree.
Thus the test is sufficient. Since $\mathcal V$ is Boolean, this decides
covering by the criterion in §1, hence separation and membership
(by separating a language from its complement). This is stronger than
just an enumeration of the base.

## 3. Why ordinary first-level separation is decidable

For the same $\mu$ let $\mathcal V_0\subseteq\mathcal V$ be the finite
quotienting Boolean algebra generated by $B^*$, the $P_j$ for $j\in J$,
and, for $d\in M$, the languages
$$
 L_d=\xi^{-1}\bigl(\xi(B^*\cap\mu^{-1}(d))\bigr).
$$
All these languages are effective. Take all two-sided quotients and
Boolean combinations. Regularity gives finiteness, and a product of
the syntactic morphisms of the generators recognizes the algebra.
Write $\preceq$ for the order of $\operatorname{Pol}(\mathcal V_0)$.
We have $\le_1\ \subseteq\ \preceq$.

**Claim.** For any star with level-one edges to leaves, the sets of
finite realization images under $\mu$ for these two orders coincide.

Compute the star for the finite base as in §1, adjoining its morphism
before choosing the bounds. We verify the stronger invariant that every
tuple in the weak rooted family, including those at auxiliary
multiplicities, has a realization at the **same** root for $\le_1$
after projecting to $\mu$. We only need the projected images of the
leaves. This is where their being leaves matters.

To apply leastness, impose the invariant on stars and leaves and leave
all other rooted families unchanged. Only stars with one more position
and leaves occur as premises for the stars in question.
The invariant holds for letters and the unit, and survives products by
compatibility and limits by compactness. Consider a weak merge at
$h^2=h$, with weak middle root $z$ satisfying $h\preceq z$. Denote the
two projected flank entries by $e,f$ and the middle by $d=\mu(z)$.
By the invariant there are strong witnesses
$$
 h\le_1 E,\quad h\le_1 F,\qquad
 \mu(E)=e=e^2,\qquad \mu(F)=f=f^2 .
$$
Here $E,F$ denote profinite words. We must find a single strong
successor of $h$ of image $edf$. All untouched leaves can stay as they
are. Since the finite base is Boolean, $h,E,F,z$ agree on
$\mathcal V_0$. In particular $EzF\equiv_{\mathcal V_0}h^3=h$.

**No $t$ in $h$.** Then $z$ is also $t$-free and $h\in\overline{L_d}$.
There is a profinite $w$ with $\xi(w)=\xi(h)$ and $\mu(w)=d$.
Indeed, apply $\xi$ to approximants in $L_d$, lift their erased images
to words of image $d$, and take a convergent subsequence.
Thus $w\equiv_{\mathcal V}h$, so
$h\le_1 hwh\le_1 EwF$, as required.

**A $t$ in $h$.** Split $h=\alpha t\beta$. By marked factorization split
both flanks at this same cut,
$$
 E=\alpha' t\beta',\qquad F=\alpha''t\beta'',\qquad
 \alpha\le_1\alpha',\quad \beta\le_1\beta'' .
$$
The part to replace is between the two displayed occurrences of $t$ in
$$
 EzF=\alpha'\ t\,(\beta' z\alpha'')\,t\ \beta''.
$$
Choose a finite word $w$ with $\mu(w)=\mu(\beta' z\alpha'')$ and
with $twt$ agreeing with $t\beta' z\alpha''t$ on the tests $P_j$
for $j\in J$. These are finitely many clopen conditions. Shorten
the complete gaps of $twt$ as in §2 and keep the name $w$.
Every detector now present in $twt$ already holds in $EzF$, hence in $h$.

We have
$$
                   h\equiv_{\mathcal V} h\alpha t w t\beta h .
$$
Indeed, start with $h^3=h\alpha t\beta h$. Replacing this central $t$
by $twt$ preserves the exterior boundary pieces. The only new complete
gaps are inside $twt$. The outer copies of $h$ retain every old
occurrence bit. This argument also follows by evaluating any single
regular detector on finite approximants. The fact that we record
presence alone is essential here.

The idempotent insertion and compatibility now give
$$
 h\le_1 h\alpha t w t\beta h
   \le_1 E\alpha' t w t\beta''F .
$$
The last image is
$e\,\mu(\alpha' t\beta' z\alpha''t\beta'')\,f=e^2df^2=edf$.
This proves preservation by merges, and leastness gives the invariant.

**Soundness, completeness and stopping.** Weak attainment and the
invariant give strong witnesses for every answer returned. Every strong
witness satisfies the weak comparisons, so weak attainment also gives
the reverse inclusion on input stars. The algorithm need never compute
a strong successor or any omitted threshold. Its finite-base recursion
terminates by §1. Taking the common morphism of the input languages
therefore decides ordinary first-level separation and covering.

The proof cannot simply replace a leaf by an arbitrary subtree.
Shortening preserves the one required finite image. It gives no reason
why an entire additional comparison rooted at the shortened word
should still hold.

## 4. The second level detects halting

Fix $k\ge1$. Use $+$ as positive iteration. Define the regular languages
$$
\begin{aligned}
 C_k&=s\,t^+ b(ax)^+r^k t^+,&
 D_k&=s\,t^+ b\{a,x\}^*aa\{a,x\}^*r^k t^+,\\
 I&=(s\,t^+)^+,& X_k&=C_k^+,\qquad Y_k=D_k^+ I D_k^+ .
\end{aligned}
$$
In $X_k$ every block alternates $a,x$. In $Y_k$ every block has adjacent
$a$'s, and between two blocks there is at least one extra $s\,t^+$.
Both automata are obtained from $k$ without a halting oracle.

**If machine $k$ halts**, $X_k$ is $\mathcal W_2$-separable from $Y_k$.
Take the union of the languages
$$
 A^*t b(ax)^n r^k t A^* \quad(1\le n\le N_k)
 \qquad\text{and}\qquad
 A^*\setminus\bigl(A^*s(A^*\setminus P_k)sA^*\bigr).
$$
The finite factors are literal. Their internal intervals can be forced
empty because $A^+\in\mathcal W_1$, so
$\{\varepsilon\}\in\operatorname{co}\mathcal W_1$.
The last language is in $\operatorname{co}\mathcal W_1$ by Booleanity
of the base and a marked product. An $X_k$-word with no short block
has a detected gap between any two $s$'s. Every $Y_k$-word has an
$s\,t^+s$ factor, and no short alternating block. This proves separation.

**If machine $k$ never halts**, put
$$
 \tau=t^\omega,\quad h=(ax)^\omega,\quad h'=h a^\omega h,\qquad
 u=(s\tau)^\omega,\quad
 v=(s\tau b h r^k\tau)^\omega,\quad
 v'=(s\tau b h' r^k\tau)^\omega .
$$
The two words $\tau$ and $\tau b h r^k\tau$ agree on $\mathcal V$.
Both have empty exterior pieces and the only possible nonempty
special gap has index $k$, for which there is no detector. Thus
$\tau\le_1\tau b h r^k\tau$ by insertion, and $u\le_1 v$.
Also $\varepsilon\equiv_{\mathcal V}x$, hence
$\varepsilon\le_1 x$ by insertion at the unit, and $a^\omega\le_1 h$.

Complementation and idempotent insertion at level two give
$$
 h\le_2 h',\qquad v\le_2 vuv\le_2 v'uv' .
$$
We have $v\in\overline{X_k}$ and $v'uv'\in\overline{Y_k}$, as seen
by approximating every $\omega$ by factorial powers. This proves
nonseparation.

Consequently $X_k$ is $\mathcal W_2$-separable from $Y_k$ exactly when
machine $k$ halts. Since $\mathcal W_1$ membership is decidable, one can
enumerate all the finite unions of marked products for $\mathcal W_2$
and check a proposed separator. This gives the claimed completeness
for the recursively enumerable sets.

**Small checks.** If $k=1$ and $H_1=2$, the threshold is $3$.
The erased gap $ba^3r$ is short, and $ba^4r$ triggers $P_1$.
An $s\,t^+s$ factor never contains this occurrence between its two
$s$'s. For the first-level calculation with $|M|=2$, an unobserved
index $j=5$ can have any halting time. Shortening a gap erasing to
$ba^7r^5$ to at most two $a$'s disables its detector while preserving
the prescribed monoid product. In the second-level reduction a finite
alternating gap and an infinite one have different uses. The latter
permits the insertion of $a^\omega$.

## 5. Exactly which simultaneous witnesses fail?

Even at level one, compare a chain of two edges with a star of two edges.
Ask for
$$
 u\in\overline I,\quad v\in\overline{X_k},\quad w\in\overline{D_k^+},
 \qquad u\le_1 v\le_1 w .
$$
In the nonhalting case take the $u,v,v'$ of §4. Indeed
$h\equiv_{\mathcal V}a^\omega$ by erasing $x$, so
$h\le_1 h a^\omega h$ as well.

In the halting case, $u$ avoids $P_k$, so $v$ must avoid it too.
Every such $v$ in $\overline{X_k}$ belongs to the closure of one of the
following finitely many first-level languages:
$$
       A^* b\, x^*(a x^+)^n (r x^*)^k t A^*
                \qquad(1\le n\le N_k).
$$
Here $x^*\in\mathcal V$, and $x^+=x^*x x^*$ supplies a mark.
No word of $D_k^+$ matches. Every $a$ in the chosen block must be
accounted for and consecutive $a$'s must have an $x$ between them.
This contradicts $v\le_1 w$.

The same proof rules out $u\le_1 w,\ v\le_1 w$ in the halting case,
since agreement on $P_k$ propagates in both directions along either
comparison. In the nonhalting case the chain gives both comparisons.
Thus covering for $\operatorname{co}\mathcal W_1$ is undecidable too,
by the covering criterion with input $D_k^+$ and obstacles $I,X_k$.
Ordinary separation for the complement class just reverses the inputs.

This proves Theorem 1. It does not assert any result about separation
for the Boolean closure of $\mathcal W_1$.

### An explicit obstruction to finite idempotent summaries

Even the functions $z\mapsto [h\le_1 hzh]$ for idempotent $h$ take
infinitely many distinct forms here. Let $h_i=(tba^i)^\omega$,
$i\ge 1$. Then
$$
                 h_i\le_1 h_i r^k h_i
                 \quad\Longleftrightarrow\quad i\le N_k .
$$
The only new candidate gap has erased word $ba^i r^k$.
The exterior pieces agree. If the detector fires, Boolean agreement
fails. Otherwise use §1. The finite thresholds are unbounded since
infinitely many machines halt and $N_k\ge k$. Taking $i$ through a
strictly increasing sequence of finite thresholds gives pairwise
different functions. Thus even identifying idempotents with identical
answers to every possible middle cannot give a finite set for this
base. In contrast, $\varepsilon\le_1 z$ just means
$z\in\overline{x^*}$, by the erased tests and insertion at the unit.

## 6. A sufficient problem with named idempotents

**Theorem 2.** Suppose $\pi:\widehat{A^*}\twoheadrightarrow P$ is a
continuous morphism to a profinite monoid and, for $h^2=h$,
$$
         h\le_1 hzh\quad\Longleftrightarrow\quad Q(\pi(h),\pi(z)).
$$
Suppose the idempotents $E$ of $P$ form a finite named list and we
are given a finite morphism $\delta$ with a table recovering $\pi(h)$
from $\delta(h)$ for idempotent $h$. The following decision problem
suffices uniformly for all input trees.

**Input.** A name $e\in E$ and a finite automaton for a language
$L\subseteq(A\sqcup E)^*$. The new symbols are constants, disjoint
from the letters of $A$.

**Question.** Does some $s\in\overline{\lambda(L)}^{\,P}$ satisfy $Q(e,s)$?
The morphism $\lambda$ evaluates ordinary letters by $\pi$ and a
constant by the indicated idempotent. No language class on a larger
alphabet is assumed. The oracle is for this one fixed interpretation.
The reduction uses the supplied table, names and automata, and never
needs an arbitrary point of $P$ as an input. Every idempotent of $P$
is an image of an idempotent, by powering any lift.

One possible $P$ is the quotient by agreement on $\mathcal V$, with
its induced order and $Q(e,s)$ given by $e\le ese$. Indeed,
quotient closure gives a congruence, and finite syntactic morphisms
of the languages of $\mathcal V$ separate the agreement classes.
This presents $P$ as the inverse limit of their finite joint images.
Use §1 for the sandwich equivalence. With an effective enumeration of
$\mathcal V$, each finite joint image is effective. A decision procedure
at the limit is an additional hypothesis. Finiteness of $E$ entails
existence of a finite distinguishing quotient by compactness and finite
separation of distinct points. The uniform algorithm requires the data,
not a search for an unspecified last refinement.

### Proof

Join $\delta$ to the input morphism once, taking the image monoid.
Retain the finite set of merge outputs separately from diagonal letters.
Each retained output has an actual idempotent root and hence a definite
label in $E$ read from its root coordinate. If it is also a diagonal,
keep both occurrences.

For a computed tree $S$, take an alphabet consisting of $A$ and a
fresh symbol for each retained merge generator. Let $\nu$ evaluate
each symbol by its tuple and $\ell$ relabel the fresh symbols by their
names in $E$, leaving $A$ fixed. For $d\in K_S$ we have
$$
     \pi(P_S(d))=\overline{\lambda(\ell(\nu^{-1}(d)))}^{\,P}.
$$
Every finite product on the right lifts to a product of actual rooted
pairs. Each selected generator has the displayed label at any of its
idempotent lifts. The graph is compact, so all limits lift as well.
Conversely approximate a rooted pair by products of its generators.
The finite tuple is eventually $d$ and the projected root labels
converge to its $\pi$-image. This proves the identity, including the
empty product. The preimage under $\nu$ is regular and its relabelling
is effective.

At level one compute $U(T^+)$ and the data of $S$. For each
$p^2=p\in U(T^+)$ power any root of $p$. Its tuple stays $p$ and the
table gives its label $e$. For each $d$ use the query above with
the displayed regular language. A positive answer supplies an actual
root $z$ of $d$, and the sandwich test at the powered root suffices.
Every genuine merge passes the test, by compatibility. At higher
levels use $S'$ exactly as in §1. In particular the generated tuple
has an actual merge lift at $v^\omega$, which justifies its label.
This proves soundness and completeness inductively. Project away
$\delta$ only on input trees, where attainment is exact.

### Why these recursions stop

Each edge has a remaining count $|K_S|-n$. Allow arbitrary nonnegative
counts, including on fresh edges, since erasure below changes $K_S$.
On a root edge of positive count allow moving to its child $S$,
decrementing the count to form $T^+$, or, for $k>1$, moving to $S'$.
These moves include the extra calls used in §§7–8.

Induct on the maximum allowed level. At zero there is no move.
If an infinite run exists start at a tree with fewest vertices admitting
one, so no proper subtree does. Choose a root edge with a successor
admitting an infinite run. Prefer $T^+$ if it does. Otherwise the only
choice is $S'$, whose only possibly new proper subtree is $T^+$,
already excluded. This keeps the invariant and avoids direct descents.

Erase level-one edges and their descendants, lower all surviving levels
by one and keep their counts. A level-two attachment now becomes a
direct descent along a surviving edge. Higher attachments remain
attachments. Only level-one decrements disappear, and these alone cannot
continue forever. The resulting infinite run contradicts induction.
The actual recursion is finitely branching.

## 7. A case where ordinary separation replaces the constants oracle

**Theorem 3.** Suppose $\mathcal V$ is Boolean and its agreement quotient
$P$ has finitely many idempotents. Given a finite morphism $\delta$
separating their lifts, ordinary $\mathcal W_1$-separation on $A$
suffices uniformly for all input trees. For any fixed base with this
property the existence implication follows by hardwiring such a $\delta$.

Here separating lifts means
$\delta(g)=\delta(h)\Rightarrow\pi(g)=\pi(h)$ for idempotents $g,h$.
More generally it suffices that $x\le_1 y$ imply
$\pi(x)=\pi(y)$ and that $\pi(h)=\pi(hzh)$ imply $h\le_1 hzh$ for
idempotent $h$. This is an alternative reduction for the tree
problem. It makes no claim about arbitrary constants queries.

**Why use regular supersets?** A word in the $\delta$-preimage of
an idempotent need not have the right image in $P$. For example in
the additive profinite group $\widehat{\mathbb Z}$ the unique
idempotent is zero. Take $A=\{a\}$ with $\pi(a)=1$ and let $c$ name
zero. The trivial quotient distinguishes all idempotents. Yet the
expression $ac$ has image $1$ and misses zero, whereas substituting the
whole preimage of the trivial quotient for $c$ gives $aA^*$, whose
image closure contains zero via $a^{n!}$.
We instead preserve products in which a factor can occur on a return
to an idempotent.

Join $\delta$ once to the input. Recursively construct regular
$L_T(t)\subseteq A^*$ with
$$
 P_T(t)\subseteq\overline{L_T(t)} .
$$
Every word of $L_T(t)$ has the root component of $t$ under the joined
morphism. We require the following additional property. For every finite
quotient $\sigma$ of $P$ write $[w]=\sigma\pi(w)$. If
$x\in\overline{L_T(t)}$ and $f^2=f,c,b\in\sigma(P)$ satisfy
$$
                       f c[x]b=f ,
$$
there is a $v\in P_T(t)$ with $f c[v]=f c[x]$.
The root may depend on this finite experiment. No quotient $\sigma$
is needed by the algorithm.

**Computing the generators.** For $k>1$ use §1. At level one try
$p^2=p\in U(T^+)$ and $d\in U(S)$. Keep the merge of $p,d$ precisely
when $L_{T^+}(p)$ is **not** $\mathcal W_1$-separable from $L_S(d)$.
Every actual merge is retained by the containment of root sets.

For soundness this test gives $x\le_1 y$ in the two closures. Thus
$\pi(x)=\pi(y)=a$. Put $e=a^\omega$. At each finite quotient use the
additional property twice with $f=\sigma(e)$, $c=1$ and
$b=\sigma(a^{\omega-1})$. By taking common refinements and compactness
we obtain actual roots $v,z$ of $p,d$ satisfying
$$
                   e\pi(v)=ea=e\pi(z).
$$
The root components give $\delta(v)=\delta(x)$, so $\pi(v)^\omega=e$.
Consequently $\pi(v)^{\omega-1}\pi(z)e=e$. With
$h=v^\omega$, $q=v^{\omega-1}zh$, we have $q=hqh$ and $h\equiv_{\mathcal V}q$.
Hence $h\le_1 q$ (also under the more general hypothesis).
The argument in §1 gives an actual merge at $h$ with the requested
output, possibly using a different middle. This justifies the finite
generator list and $U(T)$.

**Constructing the languages.** In the regular preimage of $t$ under
tuple evaluation, keep each diagonal letter and substitute
$L_{T^+}(p)$ for the generator obtained from each successful premise
$p$ at every level. Keep different successful premises separately.
For this step also compute $T^+$ at higher levels, as allowed by §6.
Every actual rooted merge has its own premise at the very same root,
so this substitution covers the graph by products and limits. It
preserves the root component because a merge leaves that component
unchanged.

**Verifying the property for one substituted generator.** Denote the
output tuple by $g$ and an actual idempotent root for this merge by $h$,
with $p$ available there. Suppose $x\in\overline{L_{T^+}(p)}$ and
$f c[x]b=f$. By induction take a root $v$ of $p$ preserving $f c[x]$.
The projection $L$ of $p$ keeping the left flank satisfies $Lg=g$.
Deletion and products give $g$ at $vh$. It remains to check that
appending $h$ preserves the product.

In the finite quotient put $l=b f c[v]$. Then $l^2=l$ and
$f c[v]l=f c[v]$. Choose a profinite $w$ lifting $b f c$.
Since $\delta(v)=\delta(h)$ is idempotent,
$\delta(wv)=\delta(wvh)$. The two idempotent powers therefore agree
in $P$, giving
$$
             l=[wv]^\omega=[wvh]^\omega=(l[h])^\omega .
$$
Right multiplication by $[h]$ fixes the last term. Thus $l[h]=l$
and $f c[vh]=f c[v]$, as required.

**Products and limits.** For a finite product, replace factors from
left to right, including the remaining suffix in $b$ at each step.
This preserves each running product and the final return to $f$.
Letter factors lift themselves. For a limit, at any fixed finite
quotient the product image is eventually constant. Use the property
on one approximant with that image. This finishes the induction.
All calls use finite automata on $A$ and terminate by §6.

## 8. A problem about the first level alone, without finite idempotents

Assume for this section that $\mathcal V$ is Boolean. The following
problem uses only the class $\mathcal W_1$ and finite syntax. It does
not take a tree, a higher preorder, or a root set as input.

Let $\mathcal B=\mathcal W_1\cap\operatorname{co}\mathcal W_1$ and take
the agreement quotient $\pi$ for $\mathcal B$. We can equally use
any quotienting Boolean algebra between $\mathcal V$ and $\mathcal W_1$.
All comparisons at every level preserve $\pi$, by induction using
Booleanity. Also
$$
 h\le_1 hzh\quad\Longleftrightarrow\quad
                  \pi(h)=\pi(h)\pi(z)\pi(h)\qquad(h^2=h).
$$
The forward implication uses $\mathcal B\subseteq\mathcal W_1$, and
the converse uses $\mathcal V\subseteq\mathcal B$ and §1.

**Finite syntax.** Start with the singletons $\{\pi(a)\}$ and $\{1\}$.
Use these two constructions on compact subsets of $P$.

1. Given a finite automaton over indices $1,\ldots,l$ and earlier
   sets $X_1,\ldots,X_l$, take the closure of the union of products
   $X_{i_1}\cdots X_{i_n}$ over accepted index words. Choices for
   repeated occurrences of one index are independent. The empty word
   contributes the unit.
2. Form
   $$
         F(X,Y)=\{e\in X:e^2=e,\ \exists s\in Y\quad e=ese\}.
   $$
   This set is compact by projection of closed conditions on a compact
   space.

The decision problem is nonemptiness of one finite expression.
For the canonical choice of $\mathcal B$, ordinary $\mathcal W_1$
separation already tests membership in $\mathcal B$ by separating
a regular language and its complement in both directions. This
enumerates the finite quotients recognizing only languages in
$\mathcal B$ by testing all preimages. They are cofinal by quotient
closure. One can evaluate the syntax at every such finite quotient.
Nonemptiness in $P$ is equivalent to nonemptiness at every finite stage.
For justification, the compact sets obtained by pulling back the
finite evaluations decrease under refinement. At the filter step
choose witnesses at the common refinements, then take a cluster point.
At the regular-product step fix an output quotient first. Each argument's
finite image there eventually stabilizes to the image of its intersection
by compactness and finiteness. The resulting finite automaton then gives
exactly the projection of the closed regular product there. This proves
the assertion by structural induction. It provides a semidecision for
emptiness. It provides no computable stopping bound for nonemptiness.

**Theorem 4.** A decision oracle for these expressions suffices for
all input trees. Conversely ordinary first-level separation reduces
to the expression problem by using a single first-level edge.
Theorem 1 proves that the converse reduction from this expression
problem to ordinary separation fails in general.

**Proof.** Construct expressions for all $\pi(P_T(t))$.
For a diagonal letter generator its root image is fixed.
For a specific merge with fixed $p^2=p,d$, compute the set of possible
idempotent root labels as follows. We may use the middle $edf$ in
place of $d$ to realize the output.

* At level one take $F(\pi(P_{T^+}(p)),\pi(P_S(d)))$.
  An idempotent label in the first argument may be lifted by powering
  its root. This preserves $p$ and the label. The condition $e=ese$
  permits the sandwich and gives an actual merge at this root.
* At higher levels take $F(\pi(P_{S'}((d,p))),\{1\})$.
  A label in this expression comes from a comparison $z\le_{k-1}v$.
  The two images agree, so if the image is idempotent it survives
  the passage to $v^\omega$. The output is available there by §1.

Conversely every actual generator appears with its label, by using its
own premise and middle. For each output tuple, the union over its
presentations is therefore exact, including all its possible labels.
Apply the first operation using the automaton for products of these
generators evaluating to $t$ in $K_T$. The same two inclusions as in
§6 prove exactness of the whole compact set. Recursion terminates as
there. Nonemptiness gives precisely $U(T)$. This is an oracle
reduction, not a decision procedure from finite approximations alone.

## 9. Benchmarks and limits of the transfer

**Group languages.** For a quotienting Boolean algebra $\mathcal G$
of group languages take its agreement quotient, a profinite group.
Every idempotent maps to $1$ and $Q(1,s)$ means $s=1$.
Moreover $\varepsilon\le_1 z$ iff $\pi(z)=1$ by §1.
Erase the new symbols of §6. A positive answer is exactly failure of
$\mathcal W_1$-separation of $\{\varepsilon\}$ from the resulting
regular language on $A$. This suffices with no family of oracles on
larger alphabets.

**Finite lattices and their join with groups.** For a finite
quotienting lattice $\mathcal F$ use its ordered finite recognizing
monoid $N$. The test is $e\le ese$ in $N$, evaluated by finite
reachability. For $\mathcal V=\mathcal G\vee\mathcal F$ take the image
in the product of the group quotient and $N$. Idempotent labels
are $(1,e)$, with $e$ any idempotent of the finite image, by powering.
For a fixed such label restrict the regular input to evaluations
satisfying the finite comparison in $N$. Erase its constants for
the group component. Existence is exactly the group neutrality test
on this regular image, since the finite test is clopen and the group
projection is continuous on a compact set. With the group test supplied
this is a uniform procedure. For an additional non-Boolean observation
we do not infer this group test from separation of the singleton by
the joined level.

**An infinite non-group base.** Take all Boolean combinations of
prefix languages $wA^*$ over an alphabet with at least two letters.
This is quotienting. Its agreement monoid consists of finite words and
right-infinite words with the finite-prefix topology. Finite words
are isolated, an infinite left factor absorbs every right factor, and
finite left factors concatenate. This follows directly by recording
prefixes up to each length, distinguishing words that end earlier.
There are infinitely many idempotents, one for every infinite sequence
and also the unit. For example the distinct infinite words
$(a^n b)^\infty$ are the images of $(a^n b)^\omega$.
The sandwich comparison is automatic at every infinite image. At
the unit it requires the middle to be the unit. Thus even the two-element
quotient recording nonemptiness suffices for Theorem 2. This illustrates
why one can discard distinctions between idempotents when all their
uses in products and tests factor through a smaller quotient.
In general equality of rows $Q(e,-)$ alone would not justify
substitution of constants in arbitrary contexts.

For this example one can even decide the §8 syntax on the original
prefix monoid, taking $\mathcal B=\mathcal V$. Represent a compact set
by two regular languages, its finite members and the finite prefixes
of all its members. For a regular product the finite members are
obtained by ordinary regular substitution, since finite points are
isolated. Discard empty indices from the automaton, meaning remove
transitions using them. For each remaining transition take the
finite outputs along paths to its source, followed by any prefix of
its argument, provided its target can reach acceptance. Add the empty
prefix if the product is nonempty. This gives all prefixes, since
prefix cylinders are clopen. The prefixes of the infinite members
are exactly those admitting arbitrarily long continuations in the
prefix language, by compactness. These are regular by a cycle test.
For nonempty $Y$, $F(X,Y)$ retains all infinite members of $X$ and
also the unit if it lies in both sets. For empty $Y$ it is empty.

**The extra comparison in III, §5.** This is a different recurrence,
$\mathcal W_0=\mathcal G$,
$\mathcal W_k=\operatorname{Pol}(\mathcal C\vee\operatorname{co}\mathcal W_{k-1})$,
with $\mathcal C\supseteq\mathcal G$. Assume group neutrality in
closures of regular languages is decidable and a known $\delta$ and
relation $\preceq_\delta$ decide $h\le_{\mathcal C}q$ from the two
images for idempotent $h$ and neutral $q=hqh$.
Join $\delta$ before fixing bounds. In addition to the lower comparison,
use the test
$$
     \delta_p\preceq_\delta \delta_p\delta_d\delta_p
$$
on the two root components. For $k>1$, $q=v^{\omega-1}zv^\omega$
from §1 is neutral since $q\le_{k-1}h$ and the lower level contains
$\mathcal G$. The test gives exactly the missing $\mathcal C$
comparison. For $k=1$ power a root of $p$, take a neutral root of $d$
using the erasure argument, and use $q=hzh$. Conversely an actual
merge passes both tests. The extra test is automatic for $k\ge3$
since $q\le_{k-1}h$ implies $h\le_{k-2}q$, and at $k=2$ if
$\mathcal C$ is Boolean. It need not be automatic at level one.
For trivial $\mathcal G$ and
$\mathcal C=\{\varnothing,\{\varepsilon\},A^*\}$, only the unit can
be inserted at the empty root. Yet at $h=b^\omega$ one has
$h\le_1 hah$. In particular the singleton separation problem alone
can be trivial while comparisons elsewhere still matter.

### Dependency map and scope

* III §2 supplies deletion, generation by actual rooted merges and
  idempotent insertion. Section 1 above records the comparisons needed
  for the proofs.
* III §§3–4 supply attainment. The negative theorem uses it only for the
  **finite** weak base in §3. For the new infinite base, §3 proves
  soundness directly at each weak root. Sections 4–5 use only the
  definitions and elementary comparison arguments.
* Theorems 2–4 use the full tree theorem, including its conclusion
  for a new single edge on an auxiliary tree. The calls and termination
  argument are those of III §3. The variation from III §5 is separate.
* The counterexample has infinitely many idempotent classes already on
  the $t$-free words, distinguished for instance by the regular tests on
  the erased words $(ab^n)^\omega$. It does not meet the hypothesis
  of Theorem 3. By Theorem 1 it cannot admit **effective** data and a
  decidable oracle as in Theorem 2, nor can the canonical expression
  problem of §8 be decidable for this base.

The general separation-only conjecture is therefore false, even with
the fixed Boolean base and the two decidable covering problems of
Theorem 1. What remains open here is a simpler sufficient first-level
condition beyond the classes above, or a characterization of the
bases admitting transfer. No claim of necessity is made for the
particular syntax in §8.


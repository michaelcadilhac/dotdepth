# Simultaneous comparisons at level five and above

Research report. This file leaves the [Paperman note](../clean-13/paperman.tex)
and the [level-four proof](level-four-forest-comparison.md) unchanged.
We use the ordinary hierarchy on $U=\widehat{A^*}$ with trivial base,
$\mathcal W_i=\operatorname{Pol}(\mathrm{co}\,\mathcal W_{i-1})$, and
the corresponding preorders $\le_i$. We write $\mu$ also for the extension
of the input morphism $A^*\to M$.

## 1. What one has to remember

Suppose a common lower word has several upper witnesses. A subsequent
comparison may need the **whole tuple** of images attached to one of
those witnesses. But it need not carry the set of all possible such
tuples as a member of a new power monoid. We can ask for several tuples
at the same lower word and give each tuple its own positions in a product.

**Theorem 1.** Given a finite rooted tree with edges labeled by arbitrary
levels $i\ge2$, one can compute the set of simultaneous image vectors
$$
 \{(\mu(u_v))_v:\quad u_p\le_i u_v
                \text{ for each edge }p\xrightarrow{i}v\}.
$$
Every table computed has entries in a finite power $M^n$, with a content
observation. The arity is allowed to vary. Apart from the tree and the
number of requested copies of its branches, we use one integer per edge.
There is no search for a stopping cutoff. In particular a star of
level-$j$ edges computes $\mathcal T_j$ for every $j\ge2$. One may also
decide each $(s,F)$ by asking for one child per member of $F$.

**Theorem 2.** Let $j\ge5$. Let $X$ be the full level-$j$ family on
$\mu$ and $Y$ the full level-$(j-1)$ family on $X$, in the sense of
[the previous report](level-four-forest-comparison.md#1-families-and-simultaneous-comparisons).
For $t^2=t$ we can decide the exact comparison
$$
 \exists z,h\qquad m\in X(z),\quad z\le_{j-2}h,\quad h^2=h,
                   \quad t\in Y(h).                       \tag{J}
$$
At $j=5$ this is the missing $\le_3$ comparison. Here the original labels
of $X,Y$ are kept literally. Tables use products of the two fixed label
monoids $M\times 2^M$ and $M\times 2^{M\times 2^M}$, and content.
The algorithm does not iterate the power operation on those labels.

There are two qualifications. First, these bounds concern the **monoids
of table entries**. Neither the number of entries nor the number of
vertices in a comparison is bounded in terms of the level alone. We do
not obtain an elementary running-time bound at level five. Second, during
the computation an auxiliary table can contain more than one particular
rule-restricted family generates. We prove equality for the stated
questions, including literal $X,Y$ in (J).

## 2. The finite calculation for Theorem 1

A vertex carries its image in $M$. On an edge to a subtree $S$ write
$(k,n,b)$ with level $k\ge2$, number of copies $n\ge1$ and budget $b\ge0$.
This asks for $n$ independent assignments of $S$ above the **same** parent
at level $k$. Each copy must keep its own descendant witnesses together.
For a tree $T$ with branches indexed by $i$, the label monoid is
$$
               K_T=M\times\prod_i K_{S_i}^{n_i}.
$$
In particular it is a direct power of $M$. The budget of a fresh edge
to $S$ is $2^{|K_S|}$. The input tree uses fresh edges with one copy
each. A copy count at the parent does not affect $K_S$.

Store the content of the root along with the vector, with union as
multiplication. This is also the content of every vertex in a realization,
since $u\le_k v$ implies $u\equiv_1 v$ for $k\ge2$. It is separate from
the label monoid. For a tree $T$ compute a table $O(T)$ as follows.

* Include the unit and the letter vectors, with the same literal at every
  vertex. Include the additional vectors described below. Take the
  submonoid they generate.
* Choose a root edge to $S$ of level $k$ and positive budget. Write $s$
  for the proposed root image and require $s^2=s$. Choose $m\in K_S$.
  On the chosen edge write each requested output either as a retained
  entry $x$ or as $x m y$ in $K_S$, with the **same** $m$ in every
  changed entry. All other edges have retained entries only. Include
  the case in which every entry is retained.
* For every retained entry and every flank $x,y$ just used, guess
  $l,e,q$ in its branch monoid with
  $$
                       x=l e q,\qquad e^2=e                 \tag{1}
  $$
  (and likewise for $y$). Form $T^-$ by decreasing the chosen budget
  by one and replacing the requested entries on **all** root edges by
  their lists of triples. Thus a retained entry costs three readings,
  a changed entry six. The root is still $s$. Let $p$ denote this
  requested vector in $K_{T^-}$. No child description has changed.
* For $k=2$, require $p\in O(T^-)$ and $m\in O(S)$ with the content for
  $m$ contained in that for $p$. Use the content for $p$ in the result.
  For $k>2$, take a separate copy of $S$ and add to its root a fresh
  edge of level $k-1$ to $T^-$, with one copy. The original $S$
  inside $T^-$ stays in place. Require the joint entry $(m,p)$ in the table
  of this extended tree, and take its content. Include the proposed
  output whenever the required entries are present.

The quantifiers in the last step are crucial. At $k=3$ the word for $m$
must be $\le_2$ the common word for $p$. The new edge enforces this
directly. No test comparing contents at level 3 has been used.

The algorithm enumerates only finite labels, decompositions and products.
The sets whose possible rules are counted by $b$ enter the proof below.

## 3. Soundness and coverage

### The meaning of a returned entry

Forget the budgets. A vector is realized at $u$ if its first image is
$\mu(u)$ and, for each branch and each of its requested vectors, there
exists a realization of that vector at some $v\ge_k u$. Write $R_T(u)$
for these vectors. Realizations are compact and multiplicative, by taking
products and limits of whole assignments. The upper sets
$\bigcup_{v\ge_k u}R_S(v)$ are also compact in their graph and multiplicative.

If the three entries in (1) are available above $v$ at level $k$, their
product $x$ is available above **both** $v^\omega$ and $v^{\omega-1}$.
Use $l e^{N!-2}q$ and $l e^{N!-3}q$ respectively, for $N$ large, and
take limits. This is why one can power the common witness without losing
a requested entry that is itself nonidempotent.

Consider a successful call at $k>2$. It supplies $m$ at $z$ and the
requested triples above a common $v$ with $z\le_{k-1}v$. Put $u=v^\omega$.
Then
$$
 v^{\omega-1} z u\le_{k-1}u,\qquad
 u\le_k u(v^{\omega-1} z u)u=v^{\omega-1} z u
$$
by polynomial insertion. Thus the two flanks and $m$ realize $x m y$
above $u$. All retained entries also hold above $u$, and $\mu(u)=s$.
For $k=2$, content gives $z\le_1 u$, since an idempotent has every
scattered subword over its content. Use $u z u$ instead. The seeds and
products are sound. This proves soundness by recursion, whose termination
is established in Section 4.

### What suffices for completeness

For the proof only, fix for each edge to $S$ a selection of at most $b$
idempotent subsets of $K_S$. At each vertex generate a family $Q_T$
on the monoid
$$
                        M\times\prod_i 2^{K_{S_i}}.
$$
This has one set per branch, irrespective of its copy count. The source
on that branch is the **projected** family $P_{S_i}$ described next.
Use the least closed submonoid over $U$ containing the canonical unit
and letter pairs, with the selected insertions. At an idempotent word
$h$ and idempotent label, a selected coordinate $E$ at level $k$ may
be replaced by
$$
               E\cup E m E,\qquad m\in P_S(z),\quad z\le_{k-1}h .
$$
All other coordinates stay fixed. A leaf just has $\mu$. The projection
to $P_T$ keeps the scalar and reads $n_i$ members, with repetitions
allowed, out of each $E_i$. The order of the readings is part of the
vector. In particular no hidden set of the child becomes an element of
the parent's source monoid.

For clarity, the structural facts being used are as follows.

1. $Q_T$ splits at every cut and is compact. So is $P_T$. In a split
   hidden label, each reading from $E'E''$ can be split independently
   through the **same two sets**. Conversely multiply the readings
   componentwise. Equivalently the map sending a hidden label to all
   its possible vectors preserves products exactly.
2. Every label of $Q_T$ has $E_i\subseteq D_i(u)$ where
   $D_i(u)=\bigcup_{u\le_{k_i}v}P_{S_i}(v)$. When all rules on that edge
   are present one can replace $E_i$ with $D_i(u)$ at the same $u$,
   leaving every other coordinate fixed. In particular one can add
   a fresh full edge to an existing root, keeping any old label and
   requesting arbitrary readings in $D_i(u)$. First pad the old label
   by the canonical singleton for the new edge, then apply replacement.
   Padding follows by minimality since the canonical value is a continuous
   morphism, idempotent at every idempotent word. Several new edges can
   be filled in succession.
3. Deleting just the rule for $E$ retains its premises at their original
   words. Indeed a strict increase $G=E\cup E m E$ has
   $|G2^K|<|E2^K|$ in the branch monoid $2^K$. Adjoining all labels
   with smaller right-ideal size to the deleted family restores the
   missing rule without adding any premise at $E$.

These are the splitting, attainment and deletion arguments of
[Appendix A](nesting-depth.md#appendix-a-why-the-greatest-set-is-attained).
For their use here one checks the source assumptions inductively up the
tree. The proof of splitting for $Q_T$ uses absorption of each strict output
by its input on both sides. For replacement the source enters through its
compact graph, exact splitting and the unit and letter formulas for
$D_i$. These hold for the projected source by item 1 and by isolation of
the empty word and letters under $\le_k$ for $k\ge2$. The corresponding
families have just their canonical values there, by induction from the
leaves. The proof of replacement by finite approximations works in a
direct product of independent coordinates. Its right-ideal argument
uses only that an insertion changes a single factor. It never requires
a projected source itself to be a least insertion family.

These facts give $P_T(u)\subseteq R_T(u)$ for arbitrary selections.
With full selections everywhere one has equality at each $u$, by
induction on the tree and simultaneous replacement. At the root start
with the canonical label at $u$, which is present by density and closure.

### Every projected entry is returned

We claim $O(T)$ contains all occurrences of $P_T$ for **every** choice
of selections respecting the budgets. The hidden family is the closure
of products of its unit, letters and actual strict outputs. Indeed the
closure of these products satisfies all its rules by inclusion in the
family. Projection preserves products, and any finite label at a limit
is eventually constant along a suitable approximating sequence. Thus it
suffices to cover projections of the strict outputs.

At a strict output over $h$, let the chosen set be $E$ and the middle
$m\in P_S(z)$. Each reading of $E\cup E m E$ is either retained from
$E$ or has the form $x m y$ with $x,y\in E$. Every old set in the
input is idempotent. For any member $x$ of an idempotent set $V$,
(1) holds with $l,e,q\in V$. Write $x$ as a product of arbitrarily
many members of $V$ and color pairs of interior cuts by the intervening
product. A monochromatic triangle gives the idempotent middle.

By deletion the same hidden input occurs at $h$ after removing the
rule. Changing its root reading counts leaves the hidden family
unchanged. All triples are therefore available **together**, so
$p\in P_{T^-}(h)$ with the reduced budget. At $k=2$ the two occurrences
are enough. Otherwise the fresh full edge from $S$ to $T^-$ supplies
$(m,p)$ at $z$ by item 2, using the original $z\le_{k-1}h$.
In both cases recursive coverage gives the required test. This proves
the claim. With full initial selections, soundness and coverage give
Theorem 1.


## 4. Why the recursion stops

Fix the largest level at the start, and consider levels from 2 to
this maximum throughout the argument. The selection argument of the Paperman note applies with a small
distinction. Ignore the reading counts on the **outgoing edges of the
current root only** when testing termination. All counts inside a child
remain part of its description since they determine its label monoid.
A call that changes the root counts may therefore require a different
budget when it later becomes a child.

Here is the argument, including a provision used for Theorem 2. Allow
the base label at a vertex to have a nonnegative integer rank. For
Theorem 1 all these ranks are zero. Call a description bad if some choice
of its root counts admits an infinite branch of recursive calls. A
description is admissible at $i$ if it is not bad and every extension of
it by one edge of level $2\le l<i$ to a child admissible at $l$ is
not bad. This inductive definition permits any finite counts on
the attached child.

If some description is bad, there exists a bad one in which every
immediate child is admissible at the level of its edge. Indeed take
a tree of minimum depth failing admissibility at some level. Its
children are admissible at all levels. Use either this bad tree or
a bad extension witnessing its failure. Count **all** children in this
argument, including those on edges of budget zero.

Among such bad trees minimize lexicographically the root base rank,
then the sums of root budgets by level in descending order, up to the
fixed maximum level. At a level-$k$ step, $T^-$ is admissible at $k$.
Otherwise it or a bad extension below $k$ contradicts minimality, since
only levels below $k$ can gain budget. The source $S$ is admissible at
$k$. Thus neither $S$ nor $T^-$ can be bad. When $k>2$, admissibility
of $S$ also excludes the extension by $T^-$ at $k-1$ from the bad trees.
These are all calls for Theorem 1. Finite branching
and finite submonoid computations prove termination.

For later use, **any** tree of strictly smaller root base rank whose
immediate children are admissible at their edge levels is admissible
at every level. The same minimality argument applies to the tree and
all the extensions in the definition.

For level 1 alone the usual unrestricted insertion on one power
coordinate suffices. The comparison below level 1 is vacuous. The
unrestricted finite table covers all actual generators by attainment,
and powering a realizing word of an idempotent label proves soundness.
This case does not require the literal-isolation assertion for level 1.

## 5. Exact comparisons in the original families

We now prove Theorem 2. The additional issue is that $m$ and $t$ in (J)
are labels in specified least families. Merely realizing every member of
one of their sets would not prove membership of that set in the family.

Allow at each vertex a base family of either kind
$$
 X_I\quad\text{at level }j\text{ with source }\mu,\qquad
 Y_{I,J}\quad\text{at level }j-1\text{ with source }X_I .
$$
Here $I,J$ are actual rule selections. All extra edges have levels
$2,\ldots,j-2$. In $R_T$ the base label must belong to the specified
base family at the vertex word. In $Q_T$ retain the base power
coordinate, with its rules, alongside the auxiliary coordinates of
Section 3. The input to **each** rule must have the entire hidden
label idempotent. Project only the auxiliary coordinates. Projection
onto the base gives a label in the specified family by minimality.
Conversely any base label lifts with the extra canonical singletons
by padding. Thus full auxiliary selections give equality with $R_T$
as before.

Keep the algorithm of Section 2 for auxiliary insertions, asking for
the same **idempotent base label** at the reduced root and in the
output. The proof works because the base label persists at the powered
word. We must also cover insertions on the base coordinate itself.

### A test on the root of an arbitrary tree

For $2\le a\le j-2$ require $z^2\le_a z$ at the root of $T$.
The [rotation lemma](level-four-forest-comparison.md#2-when-can-one-power-an-upper-witness)
says that this is equivalent to $z=L f R$, $f^2=f$, $RL\le_a f$,
and implies $z\le_{a+1}z^\omega$. For a prescribed vector in $P_T(z)$
the middle vector may be chosen idempotent. This uses only splitting
and compactness of $P_T$, so the internal edge levels can be arbitrary.

Add to $T$ a fresh level-$a$ edge to a separate copy of the whole $T$.
From its table take two rows $(b_R,b_1)$ and $(b_L,b_2)$. Require
$$
              d=b_1b_2=d^2,\qquad b_L d b_R=b
$$
for the vector $b$ sought. Use the union of the two contents.
For coverage split $f=f_1 f_2$ along $RL\le_a f$ in the factorization,
split the projected label as well, and use full attachment twice.
For soundness the two assignments give $R\le_a f_1$ and $L\le_a f_2$.
Put $F=f_1 f_2$ and use $L F^\omega R$ as root, multiplying the
whole realizations of $T$. Indeed
$F^\omega RL F^\omega\le_a F^{\omega+1}\equiv_a F^\omega$,
by aperiodicity of the hierarchy languages. The test therefore covers
every guarded $P_T$ occurrence and returns only guarded $R_T$
occurrences. No recursive test at the same tree is presumed. The calls
are to the extended tree, used only in the rank-decreasing situations
below or once at the start.

### Two additional cases

In both cases enumerate an actual selected base rule changing the
idempotent base label $p=(s,E)$ to $r=(s,E\cup E b E)$ strictly.
The auxiliary readings in the proposed result are fixed.

**An $X_I$ insertion.** Remove the selected rule, obtaining $X_{I'}$.
At a new root of type $Y_{I',*}$ ask for $(b,K)$ with $p\in K$.
Keep the original outgoing branches with their readings and restore
their root budgets to full. Require $z^2\le_{j-2}z$ at this new root
by the preceding test.

For coverage the actual middle $z$ satisfies $z\le_{j-1}h$ with
$h^2=h$. Deletion gives $p\in X_{I'}(h)$, and full base attainment
at $z$ supplies $K$. Since $z\equiv_{j-2}h$, the guard holds and all
the old auxiliary readings have their original projected witnesses
above $z$ at their respective levels. Attach them by full replacement.
Conversely a returned base label gives $v\ge_{j-1}z$ with
$p\in X_{I'}(v)$. Rotation gives
$z\le_{j-1} z^\omega\le_{j-1}v^\omega$. Insert at $v^\omega$.
The outgoing readings remain valid since $z\equiv_{j-2}v^\omega$.

**A $Y_{I,J}$ insertion.** Delete its selected rule, obtaining
$Y_{I,J'}$. Ask for $p$ there, replacing every auxiliary reading
by a triple as in (1) and keeping all its budgets. Attach this tree
by a fresh level-$(j-2)$ edge to a root of type $X_I$ with label $b$.
Require $z^2\le_{j-3}z$ at that root.

For coverage the actual $z\le_{j-2}h$ satisfies the guard. Deletion
in the whole hidden family supplies $p$ and the unchanged idempotent
auxiliary sets at $h$. This gives the triples and the full attachment.
Conversely the test gives $z\le_{j-2}v$ with $p$ and the triples at $v$.
Now $z\le_{j-2}v^\omega$, so insert there using the original middle
label $b\in X_I(z)$. The triples restore the auxiliary readings above
$v^\omega$. One cannot simply transfer these readings across the edge
of level $j-2$ if their own level is also $j-2$.

These cases cover every projected strict generator and give actual
base membership at a common word. For termination order base ranks by
$$
 X_k < Y_{k,0}<\cdots < Y_{k,N}< X_{k+1},
$$
where indices in this display count rules and $N$ bounds the second
count. In the first case the replacement root has smaller rank and
retains only admissible children in the minimal bad tree argument.
It is admissible at every level by Section 4, so attaching its copy
for rotation is safe. In the second case the deleted target and the
new $X_I$ root both have smaller ranks. The target is admissible
at every level, then so is the new root with the target attached.
Its rotation call is safe as well. This completes the termination proof.

Finally take the two vertices $X\to Y$ with a full edge of level $j-2$,
and apply the root test at level $j-3$. Necessity in (J) follows
from $z\equiv_{j-3}h$. Conversely if $z\le_{j-2}v$, the test gives
$z\le_{j-2}v^\omega$, and $t^2=t$ gives $t\in Y(v^\omega)$.
This proves (J) exactly. For $j=5$ the two guards used above have
levels 3 and 2 respectively.


## 6. Cost and a smaller budget

The use of products has a genuine cost. For Theorem 1 put
$L(T)=1+\sum_i n_i L(S_i)$, counting the actual scalar positions.
Then $|K_T|=|M|^{L(T)}$. In one call $L(T^-)\le6L(T)$ and the new
tree with root $S$ has at most $7L(T)$ positions. The number of
successive calls is finite by Section 4. This alone does not give a
bound on their number by a fixed tower of exponentials in the input.
In particular, repeatedly reading members of a set can consume the
space saved by avoiding a tower of power monoids.

Here is an optional sharpening which does **not** alter the recursive
test. With $q=|K_S|$ a fresh edge needs only the budget
$$
                  q+1+\binom{q+1}{3} .                        \tag{2}
$$
This reduces the binary length of that integer to $O(1+\log q)$.
It says nothing polynomial about the size of the whole computation.

**Proof.** Represent a set $E\subseteq K_S$ faithfully by the binary
relation $A_E$ on $K_S$ taking $x$ to every $x e$ with $e\in E$.
The identity row recovers $E$ and set multiplication becomes relation
composition in reading order. Work in the full monoid of relations.
Write $B\preceq A$ if $B=P A Q$ for some relations $P,Q$.

For an idempotent relation $A$, restrict to the points $x$ with $x A x$,
then identify mutually related points. The result is a partially ordered
set since $A^2=A$. Write $r(A)$ for its size and $c(A)$ for the number
of strict comparable pairs. Order the ranks $(r(A),-c(A))$
lexicographically. The number of possible pairs is at most
$\sum_{r=0}^q(1+\binom r2)$, which is (2).

If $A,B$ are idempotent and $B\preceq A$, the rank of $B$ is at most
that of $A$, with equality only if $A\preceq B$. Here are the details.
Choose representatives $a_i$ of the classes for $A$. Each edge of $A$
factors through some $a_i$, since it factors through an arbitrarily long
path of $A$-edges, hence through a repeated point. Let $D$ be the
diagonal on the chosen representatives. We have $A=A D A$, so
$A=A(D A D)A$ and the padded order matrix $D A D$ and $A$ divide one
another. This also covers the zero relation.

Write $B=P A Q$. For each representative $b_i$ for $B$, choose
$a_{g(i)}$ on a factorization
$$
                b_i\ (P A)\ a_{g(i)}\ (A Q)\ b_i .
$$
If $a_{g(i)} A a_{g(j)}$ then $b_i B b_j$, by idempotence of $A$.
Thus $g$ is injective. At equal sizes it transports all comparisons
of $A$ into comparisons of $B$. At equal ranks the two orders are
isomorphic. The padded matrices differ by a permutation of points
and therefore divide one another, as claimed.

For a strict update write $A=A_E$ and $B=A_{E\cup E m E}$.
Then $A\subsetneq B$ and $AB=BA=B$. Thus $B\preceq A$ but
$A\not\preceq B$. Indeed the principal right ideal of $B$ is contained
in that of $A$. Reverse divisibility would force their sizes equal
by counting, hence $A=B X$ for some $X$. Right multiplication by $X$
would shift the increasing sequence $A\subsetneq B\subseteq B^2\subseteq
\cdots$ back one place, impossible at eventual equality. Consequently
every idempotent dividing $B$ has strictly smaller rank than $A$.

In the coverage invariant count **distinct selected ranks** at an
auxiliary edge. At a strict insertion from $E$, delete every selected
rule there of rank at most the rank of $A_E$. This preserves the
premise. Indeed in the full relation monoid take the two-sided ideal
generated by the strict outputs of the deleted rules. By the preceding
paragraph it misses $A_E$. Adjoin to the reduced family all tuples
whose relation in that coordinate belongs to the ideal, at every word.
Products stay there when one factor lies there. An update of that
coordinate stays there since its output is absorbed by its input.
The missing rules are restored, so minimality proves preservation of
the premise. The selected ranks left have lost at least one value.
This gives the same recursive decrement by one and proves (2).

**Why arity matters.** Even with (2), exhaustively generating the call
tree of Section 2 can cause nonelementary growth. Here is one branch,
without pruning duplicate readings or already known outputs. Start with
a single level-4 edge to a leaf, and $|M|\ge2$. Always try the unit
labels and retained readings, choosing unit triples.

1. A level-4 step goes to the leaf with a fresh level-3 edge to $T^-$.
2. A step on this new edge returns to $T^-$ with a fresh level-2 edge
   to a tree containing three copies of $T^-$ as readings of its
   level-3 branch. Call the fresh level-2 budget $B$.
3. Follow the reduced-root call at that edge $B$ times. This triples
   the number of readings of the original level-4 edge at every step.

Repeat. The next level-2 source contains at least $3^B$ scalar positions,
so its new budget is at least $|M|^{3^B}$, even with (2). Only one unit
of the original level-4 budget has been spent per cycle. The number of
cycles can therefore grow with $|M|$. This is a warning about the literal
exhaustive implementation, not a lower bound on the problem or on an
implementation that suppresses redundant calls. The level-four algorithm
in the previous report retains its separate elementary bound.

## 7. What was gained

The level-four limit argument needed the intermediate child words
to fit into one common powered word. At level five, testing content
alone there would fail. For instance $v=(ab)^\omega$ and $y=vav$
have the same content but $y\not\le_2 v$ by the factor $aa$.
Here we never choose those intermediate words independently. A fresh
edge asks for the lower comparison together with all the old readings.
The proof of attainment handles limits once, before any such comparison
is computed.

For the common-witness problem alone, Sections 2–4 suffice. Neither
rotation nor a separate factorization forest computation is needed.
The selection argument stays, as does the structural proof of attainment.
For the exact comparison (J), rotation is what permits us to keep the
two original families literal. The lower bounds on the original saturation
and on the height of semantic witness trees are unaffected. No extension
to a nontrivial group base or elementary complexity at all levels is
claimed.


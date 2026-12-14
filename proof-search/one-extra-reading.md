# One extra reading suffices

This report gives a replacement for
[Section 5 of the tuple proof](tuple-attainment.md#5-bounding-the-new-depth-by-paths-on-k)
and the extension to the group bases of the [Paperman note](../clean-13/paperman.tex).
The earlier files are unchanged.

## 1. The depth bound without synchronization

Work in the finite quotient of
[Section 3](tuple-attainment.md#3-work-in-a-finite-quotient-first).
A finite proof uses seeds, products and insertions. An insertion has
idempotent root image and idempotent input tuple. It replaces two entries
$e,f$ of one branch by $d=e m f$, leaving all other entries fixed.
Its test for $m$ depends on the root image and branch, independently
of the retained entries. The depth on a branch counts its insertions
along a proof, taking the maximum at a product. Entries on one branch
can be permuted, repeated and discarded within the same depth bounds.
To repeat a changed entry, use separate copies of the insertion in a
product, retaining $e$ before each change and $f$ after it.

Fix the old depth bounds. The branch we have just added has readings
in a finite monoid $K$ of size $q$. We show that every provable tuple
has a proof of depth at most $q(q-1)$ on this branch.

### Which additional equations are possible?

Write $t$ for a request, including its root image and old depth bounds.
Let $D(t)$ be its *least* new depth. For $x,y\in K$ write
$$
 x\longrightarrow_t y
 \quad\Longleftrightarrow\quad
 \text{one can prove }t\text{ with one extra new entry }a
 \text{ satisfying }x a=y
 \text{ at depth at most }D(t).
$$
The root image, original tuple and old bounds must all be preserved.
Different equations may use different proofs. This is a proof device
only. The algorithm need not know $D(t)$ or decide the extra equations.

Choose a nonempty list of equations $x_i c_i=y_i$, each $c_i$ an
**actual entry** of $t$ on the new branch. For each $i\ne j$ require
that at least one of the two cross equations be impossible, that is,
$$
               x_i\not\longrightarrow_t y_j
               \quad\text{or}\quad x_j\not\longrightarrow_t y_i .
$$
Let $r(t)$ be the largest number of impossible **ordered** crosses
in such a list. The diagonals are possible by duplication. Therefore
all $x_i$ are distinct, and so are all $y_i$. In particular
$0\le r(t)\le q(q-1)$.

**Claim.** $D(t)+r(t)\le q(q-1)$.

Take a proof of minimum new depth. Induct on its size, the case
$D(t)=0$ being immediate. Fix a list attaining $r(t)$.

**Product.** Some factor has the same minimum depth, since otherwise
both factors could be proved more cheaply. Write $c_i=a_i b_i$
according to the product. Put $z_i=x_i a_i$. For the left factor
use the equations $x_i a_i=z_i$, and for the right factor use
$z_i b_i=y_i$. Any possible cross in the chosen
factor would give the output cross by duplicating $b_j$ in the right
factor or $a_i$ in the left. Thus the rank of the chosen factor is
at least $r(t)$, and induction applies.

**Insertion.** Write $p$ for its input, with the appropriate old
bound decreased if the insertion is old. Then $D(p)=D(t)$ for an
old insertion and $D(p)=D(t)-1$ for a new one. A cheaper input would
give a cheaper output.

Two observations explain why a single extra entry suffices.

* At $p$ extra equations compose. Multiply their proofs. The ordinary
  tuple and root image are idempotent, and depths take a maximum.
* A proof at $p$ with an extra entry may be put before a proof at $t$
  with an extra entry. Project the ordinary part of $p$ onto the left
  input of the insertion, keeping $e$ in the changed position.
  This tuple absorbs into $t$ on the left. Thus the extra entries
  multiply while the ordinary output remains $t$.

For each diagonal let $a_i=c_i$ if the entry was retained and $a_i=e$
if it was changed. Put $w_i=x_i a_i$. Then
$$
               w_i a_i=w_i,\qquad w_i c_i=y_i.
$$
Use the diagonals $(w_i,w_i)$ at $p$, witnessed by its entries $a_i$.
If $w_i\longrightarrow_p w_j$, prefix that extra entry by $a_i$
and follow it by a duplicate of $c_j$ at $t$. This gives
$x_i\longrightarrow_t y_j$. Thus every missing cross is preserved.
This suffices at an old insertion.

At a new insertion we need one more missing cross. We have
$$
                         e\not\longrightarrow_p d.
$$
Otherwise the input with an extra $a$ such that $e a=d$ would give
$t$ at depth $D(p)$. Multiply the projection keeping $e$ by the
projection keeping $a$ in the changed position.

Try adjoining either $(e,e)$ or $(d,d)$ to the list at $p$. These
diagonals use actual input entries since $e e=e$ and $d f=d$.
If either can be added, the nonempty list gains at least one missing
cross. Otherwise there are indices $i,j$ with
$$
           e\longleftrightarrow_p w_i,\qquad
           d\longleftrightarrow_p w_j .
$$
They are distinct, and $w_i\not\longrightarrow_p w_j$, since input
equations compose and $e\not\longrightarrow_p d$.

Yet $x_i\longrightarrow_t y_j$. The successive extra entries give
$$
    x_i\xrightarrow{a_i} w_i\longrightarrow_p e
       \xrightarrow{d} d\longrightarrow_p w_j
       \xrightarrow{c_j}y_j .
$$
For the central step apply the insertion to duplicate copies of
$e,f$ in extra positions, retaining the original input. This costs
depth $D(t)$. In every factor before the last, keep $e$ in the
ordinary changed position. End with the actual output with $c_j$
duplicated. Thus the ordinary changed position ends at $d$, and
the two uses of the insertion are in a product, not nested.

This is a missing input cross in addition to all the missing output
crosses. Hence $r(p)\ge r(t)+1$, completing the induction.

### What the argument uses

There is no common repetition length, proof annotation, path grammar
or quotient by mutual reachability. In particular the extra equations
need only be separately provable. They are composed only where the
ordinary tuple permits it. The one place requiring the two directions
of a comparison is the failed attempt to adjoin the last two diagonals.
Counting ordered crosses matters because an insertion may eliminate
just one direction of failure.

The numerical bound and the finite algorithm of
[Section 6](tuple-attainment.md#6-consequences-for-the-finite-algorithm)
are unchanged. The induction gives a depth bound, not a bound on
the width of all the product monoids in that algorithm.


## 2. Tuple attainment for arbitrary quotienting lattices

For a branch $i$ let $\mathcal V_i$ be a quotienting lattice of regular languages and
$\mathcal W_i=\operatorname{Pol}(\mathcal V_i)$. No inclusion between
different branches is needed here. A tuple reading on branch $i$
above $u$ is an element of $S_i(v)$ for some $u\le_{\mathcal W_i}v$.

The assertion of [tuple attainment](tuple-attainment.md#1-the-statement)
holds with the same budget, for the following sources. As there, assume
compactness, products and exact splitting at every cut. For the empty
word and a letter $a$ require only
$$
  1\in S_i(\varepsilon),\qquad
  \beta_i(a)\in S_i(a),\qquad
  x\in S_i(a)\ \Longrightarrow\
  x=l\beta_i(a)r\quad(l,r\in S_i(\varepsilon)).
$$
The canonical seeds use $1$ and $\beta_i(a)$. The generated tuple
families themselves meet these conditions. Products tending to $a$
eventually have one letter generator and otherwise only factors over
$\varepsilon$, because insertion words are idempotent. Take limits
of the two outside labels. The earlier claim that the two literal
values must be singletons is no longer required.

Here are all changes to [Sections 2–4 of that proof](tuple-attainment.md#2-tuple-families).

* Use $h\le_{\mathcal V_i}z$ in an actual event and
  $\gamma(h')=c,\ h'\le_{\mathcal V_i}z$ in a finite proof.
  The comparison is closed, so the descent from refinements still
  gives a genuine event. Polynomial insertion, splitting at ordinary
  and marked cuts, and compatibility hold for these polynomial
  closures. For splitting, concatenate the finitely many tests at
  the specified cut and apply compactness.
* At the unit seed any desired new reading $x\in S_i(v)$ with
  $\varepsilon\le_{\mathcal W_i}v$ can be put in its position by
  one event with both flanks $1$, since
  $\mathcal V_i\subseteq\mathcal W_i$. Use units elsewhere and multiply
  the separate outputs. For $q=1$ the unit already suffices.
* For a reading above a letter, split an upper witness at the marked
  letter in $\varepsilon a\varepsilon$. Both outside factors are above
  $\varepsilon$. Split its source label accordingly, and use the
  displayed property at $a$. Multiply the two extra labels from
  $S_i(\varepsilon)$ into the adjacent outside labels, which keeps
  their witness words unchanged. Thus each reading is $l\beta_i(a)r$ with $l,r$
  available above $\varepsilon$. Use the preceding unit construction
  on either side of the letter seed.
* In the unbounded-arity argument the intermediate product $w$ with
  $\gamma(w)=c$ has an upper witness $z$ for each required middle.
  The implication $w\le_{\mathcal W_i}z\Rightarrow
  w\le_{\mathcal V_i}z$ is exactly the finite event test.

The argument in Section 1 uses only finite proofs and their arities.
In particular it never assumes that an idempotent quotient image
forces a profinite representative to be neutral.

## 3. Computing the hierarchy over a group base

Use the hypotheses of the last section of the Paperman note.
Let $\mathcal G$ be a quotienting Boolean algebra of group languages,
and call $u$ neutral when $u\equiv_{\mathcal G}\varepsilon$.
Assume one can decide whether $\{\varepsilon\}$ is
$\mathcal G$-separable from an input regular language $L$.
Equivalently one can test whether $\overline L$ contains a neutral
point. In fact if there is none, compactness gives finitely many
$\mathcal G$ tests distinguishing $\varepsilon$ from every point of
$\overline L$, and their conjunction gives a separator.

Let $\mathcal C\supseteq\mathcal G$ be a quotienting lattice with
a known finite morphism $\delta$ and table $\preceq$ such that for
neutral $h,z$,
$$
 h\le_{\mathcal C}z\quad\Longleftrightarrow\quad
 \delta(h)\preceq\delta(z).
$$
Start with the trivial $\mathcal W_0$ and use
$\mathcal V_k=\mathcal C\vee\mathrm{co}\,\mathcal W_{k-1}$,
$\mathcal W_k=\operatorname{Pol}(\mathcal V_k)$. Join $\delta$ to
$\mu$, and write $\delta_p$ for the $\delta$-component of the root
of a tuple $p$. For $\mathcal C=\mathcal G$ the table is trivial.

Every idempotent word is neutral. In addition, two words agreeing
on $\mathcal G$ have the same value in the syntactic group of
each language in $\mathcal G$, since all two-sided quotients of the
language belong to $\mathcal G$. Thus the group equalities below
hold even when there is no single finite group recognizing the base.

### The finite rule

Use the [recursive tuple calculation](tuple-attainment.md#6-consequences-for-the-finite-algorithm),
now down to level 1. Drop the content observation. As before $p$ is
the idempotent input with one extra reading, in the tree $T^-$ with
a decreased budget, and $m$ is the proposed middle from the child $S$.
At **every** level require
$$
                       \delta_p\preceq\delta_p\delta_m\delta_p .
                                                        \tag{4}
$$

* For $k=1$ require an ordinary occurrence of $p$ in $T^-$ and a
  neutral occurrence of $m$ in $S$, in the finite sense defined below.
* For $k>1$ require an ordinary joint occurrence of $(m,p)$ in $S$
  extended by a fresh level-$(k-1)$ edge to $T^-$. There is no
  neutrality test in this step.

For each tree introduce a formal symbol for every successful event
output, including an output already obtainable as an ordinary product.
Let $\eta$ be the morphism evaluating letters by their canonical tuples
and event symbols by those outputs. Let $\pi$ erase the event symbols
and retain the letters of $A$. For a tuple $t$ construct the regular
language
$$
                         L_t=\pi(\eta^{-1}(t)).
$$
Ordinary occurrence means $L_t\ne\varnothing$. Neutral occurrence
means $\overline{L_t}$ contains a neutral point, decidable by the
assumption on $\mathcal G$. Erasure is important because a successful
event supplies a realization with neutral root even if the same
finite label was previously realized only by nonneutral words.
All event tests use prior recursive calls. The termination proof
in [the flat report](flat-comparisons.md#4-why-the-recursion-stops)
applies with levels starting at 1.

### Proof of the rule

Let $P_T(u)$ be the tuple family with the specified budgets and
$R_T(u)$ the actual simultaneous realizations, ignoring budgets.
For every tree prove the following two implications by recursion.

1. If $t\in P_T(u)$, then some $w\in\overline{L_t}$ satisfies
   $w\equiv_{\mathcal G}u$.
2. For any $w\in\overline{L_t}$, there exists $u\equiv_{\mathcal G}w$
   with $t\in R_T(u)$.

For the second implication it suffices to realize each successful
event at a neutral root. Then multiply with the literal realizations
and pass to limits by compactness.

At level 1 let $v$ realize $p$, and let neutral $z$ realize $m$.
Put $u=v^\omega$ and $w=u z u$. Both $u,w$ are neutral and
$\delta(w)=\delta_p\delta_m\delta_p$. By (4) $u\le_{\mathcal C}w$.
Thus $u\le_{\mathcal W_1}u w u=w$ by polynomial insertion.
The two flanks realize the required entries since $p^2=p$.

At $k>1$ take the joint realization supplied by recursion,
$z\le_{\mathcal W_{k-1}}v$, with $m$ at $z$ and $p$ at $v$.
Put
$$
                 u=v^\omega,\qquad w=v^{\omega-1} z u .
$$
The comparison forces agreement on $\mathcal G$ because
$\mathcal W_{k-1}$ contains the Boolean base. Thus $w$ is neutral
even if $v,z$ are not. Since $\delta_p$ is idempotent, (4) gives
$u\le_{\mathcal C}w$. Also $w\le_{\mathcal W_{k-1}}u$ by multiplication.
Consequently $u\le_{\mathcal V_k}w$ and polynomial insertion gives
$u\le_{\mathcal W_k}u w u=w$. The two powers of $v$ realize $p$
by products and limits. This realizes the merged reading and retains
the others at the neutral root $u$.

For the first implication consider an actual event at $h^2=h$
with middle at $z$. Then $h\le_{\mathcal C}z$, so both are neutral,
and $h=h^3\le_{\mathcal C}hzh$ proves (4). When $k=1$, recursive
coverage supplies $p$ and a neutral occurrence of $m$. When $k>1$,
$z\le_{\mathcal W_{k-1}}h$, so tuple attainment at $z$ gives the
whole input $p$ attached to $m$ by the fresh edge. Coverage gives
the joint occurrence. Thus every actual event has a symbol which
erases to $\varepsilon$, agreeing with its root on $\mathcal G$.
Products and limits prove the implication.

With full budgets $P_T=R_T$ by Section 2. Ordinary occurrence therefore
gives exactly the desired simultaneous image vectors. Project away
$\delta$ at the end. This proves the extension for the positive levels
under the same oracle hypothesis.

In particular, taking both base classes trivial gives an alternative
uniform treatment of the ordinary hierarchy. In that case (4) is
vacuous and every occurrence is neutral. At level 1 the two tests
are independent ordinary occurrences. At every higher level one
uses the joint test. Thus the content shortcut at level 2 can be
kept as an optimization or omitted entirely.

### Two cautions

For the base recording parity of the number of $a$'s, the level-1
neutral middle test cannot just be discarded. With $\mu$ recording
that parity, the unit input and an odd middle would otherwise yield
an odd upper word over an even root, contrary to agreement on the base.

Even for neutral words content no longer decides the comparison needed
at level 2. Over the same base take $h=(aab)^\omega$ and $z=aba$.
Both are neutral and have the same content. The level-1 language
$\mathrm{Odd}_a\,b\,A^*$ contains $z$ and misses $h$. Thus
$z\not\le_{\mathcal W_1}h$. Keeping the joint edge down to level 1
retains exactly the comparison lost by a content-only test.


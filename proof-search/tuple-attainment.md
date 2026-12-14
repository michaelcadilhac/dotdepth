# Attainment for simultaneous tuples

This is a separate proof-search report. The question comes from
[the flat comparison algorithm](flat-comparisons.md). We work over the
ordinary hierarchy, with edges of level at least 2. We keep the notation
of [the Paperman note](../clean-13/paperman.tex).

## 1. The statement

Suppose a tuple at $u$ is already available. We add a new branch of
level $k$ with source $S$ in a finite monoid $K$. What we want, for
each $n$, is to attach any $n$ specified readings
$$
        x_i\in S(v_i),\qquad u\le_k v_i\quad (1\le i\le n)
$$
to that very tuple at that very $u$. The $v_i$ are independent given
$u$. Only the readings appear in the tuple. No entry records the set of
readings that could have been chosen instead.

**Tuple attainment.** In the construction below, a new branch with
budget $q(q-1)$, $q=|K|$, permits exactly these attachments,
simultaneously for every finite arity $n\ge1$. The budgets of the
existing branches do not change. The proof gives the following rule
for all branches.

> An insertion changes one reading to $e m f$ from two simultaneous
> idempotent readings $e,f$. Every other reading is kept and must be
> idempotent at this step.

The elementary event therefore needs only **one additional position**
in its input. Products take care of nonidempotent readings. Compared
with [the previous proof](flat-comparisons.md#3-soundness-and-coverage)
there is no family with hidden power coordinates, no selected list of
rules, no deletion lemma and no rank on ideals of power monoids.
The two new arguments concern pairs of conflicting requests at limits
and the number of missing connections among states of $K$.

This proves the common-witness result of that report. It does not
redefine its separate question (J), whose specified input labels are
themselves elements of power monoids.

## 2. Tuple families

Write $U=\widehat{A^*}$ and $\mu:A^*\to M$ for the root morphism, also
used on $U$. Use $\le_i$ for preservation of languages of
$\mathcal W_i=\operatorname{Pol}(\mathrm{co}\,\mathcal W_{i-1})$,
starting at the trivial lattice. We use three standard facts also proved
in [the nesting study](nesting-depth.md).

* The preorders are closed and compatible with multiplication, and
  $u\le_i v$ implies $u\equiv_{i-1}v$.
* If $u_1u_2\le_i v$, split $v=v_1v_2$ with $u_j\le_i v_j$.
  Concatenate finitely many tests of the $u_j$ and use compactness.
* For $h^2=h$ and $z\le_{i-1}h$, polynomial insertion gives
  $h\le_i hzh$.

Each branch has level $k_i\ge2$, a nonnegative integer budget $b_i$
and a source $S_i$ of labels in a finite monoid $K_i$. A source has
compact graph, admits products, and each label at $uv$ splits into
a product of labels at $u,v$. Its values on the empty word and letters
are the canonical singletons, with unit at the empty word. These
conditions hold for a finite morphism and are preserved below.
A reading $x$ is available above $u$ on this branch if
$x\in S_i(v)$ for some $v\ge_{k_i}u$. This property has closed graph,
and readings above $uv$ split at the cut by the two splitting properties.

For each vector of positive arities $(n_i)$ generate tuples in
$$
                      M\times\prod_i K_i^{n_i}
$$
over $U$, simultaneously for all arities. Write $P_b(u)$ for the
result at the indicated arity. Use induction on the sum of the budgets.
Take the closure of products of the unit, letters with canonical readings,
and the following events.

At $h^2=h$ select branch $i$ with $b_i>0$ and one output position there.
Use an **entirely idempotent** input at $h$ with budget $b_i-1$ on
that branch, all other budgets unchanged, and one extra reading there.
Replace the two input positions $e,f$ by
$$
           e m f,\qquad m\in S_i(z),\qquad z\le_{k_i-1}h.
                                                        \tag{1}
$$
Retain all other entries. Positions may be permuted. In particular the
scalar is unchanged. Events at fixed arities form a compact set,
by the induction hypothesis and compact projection.

**Basic properties.**

* Budgets can increase by induction on the definition. Positions can
  be discarded, permuted or repeated within a branch. For a discarded
  event position use the input projected to the retained entries.
  For several copies of the changed position, use one event per copy
  in order. In the other copies retain $e$ before their change and $f$
  thereafter. Multiplying at $h$ gives $e m f$ in every copy.
  This proves the assertions by induction, including passage through
  products and limits. Use only projections leaving positive final
  arities, or forget a whole branch and its budget.
* A tuple at $uv$ splits at the cut. For an event output $r$ let $p,l$
  be the two projections of the input which keep $e$ and $f$ respectively.
  Then $p r=r=r l$. Compare the cut of $h$ with that of $hh$.
  If $h=u x$ and $v=xh$, split $p$ at $u,x$ by induction and append
  $r$ to the second part. If the cut is in the second copy, use $l$
  symmetrically. Products split by comparing cuts. Splitting survives
  limits since multiplication of profinite words is open and tuple
  labels are finite. Openness follows from regularity of concatenation.
  Comparability of cuts follows by approximating both cuts on ordinary
  words and passing to a subsequence.
* At the empty word and at letters the readings are canonical.
  At the empty word every middle satisfying (1) must be the empty
  word. An idempotent cannot be a letter. Products tending to an
  isolated letter eventually have just one letter and otherwise empty
  factors.
* Every reading is available above the root word. This follows by
  induction, using $h\le_{k_i}hzh$ in (1). Forgetting a new branch
  preserves the old tuple, since an event on the forgotten branch
  leaves the old entries unchanged.

Thus one direction of attainment is immediate. In the other direction
we must generate all the specified readings together.

## 3. Work in a finite quotient first

Fix a continuous finite quotient $\gamma$ of $U$ refining $\mu$.
A finite proof takes the images of the seeds, products, and events (1),
using a finite idempotent root image $c$. In place of the profinite
comparison at the event require witnesses
$$
        \gamma(h')=c,\qquad z\le_{k_i-1}h',\qquad m\in S_i(z).
                                                        \tag{2}
$$
Here $h'$ need not be idempotent. The input tuple is still idempotent.
A budget bounds the number of events on its branch on each path of
a proof, since products use the maximum, not the sum, of the two depths.
Finite proofs admit the same reindexings and duplication as above.
At fixed budgets and arities, actual tuples project to finite proofs,
by finiteness and induction. Refinement projects proofs to coarser proofs.

Two facts will be proved below.

1. At the given quotient we can attach the desired readings to the
   old tuple, respecting all **old** budgets, if the new branch is
   initially allowed arbitrarily many events.
2. At that quotient we can always reduce the depth on the new branch
   to $q(q-1)$ without increasing the old budgets.

**Why this suffices.** With all budgets fixed, a tuple which has a
finite proof at the image of $u$ in every refinement belongs to $P_b(u)$.
Prove this by induction on the sum of budgets. Otherwise some finite
quotient $\alpha$ separates $(u,t)$ from the compact actual family at
that arity. Along a cofinal increasing sequence of refinements of
$\alpha$, write the finite proofs as products of seeds and events.
At least one factor projects outside $\alpha P_b$, since the latter
is closed under products. It must be an event. Pass to a subsequence
fixing its branch, input and output labels and middle label, with
$h',z$ in (2) converging to $h,z_0$. Idempotence in the refining
quotients gives $h^2=h$. The input occurs at $h$ in every finite
approximation with the smaller budget, by refinement. Induction gives
the actual input there. Closedness gives (1) with $z_0$, contradicting
the rejection of the factor in $\alpha$. With zero budgets only seeds
and products occur, which already gives the base case.

## 4. Attaching a tuple in the finite quotient

Fix $\gamma$ and use induction on the old budgets, for all arities.
At the unit and letters only the canonical readings can be requested,
as $\le_k$ preserves equality of scattered subwords.

At an old event at $h$, split each desired new reading as
$l d r$ above $h$, with $d^2=d$ and all three entries available
above $h$. Indeed split simultaneously along $h=h^N$. Color pairs of
interior cuts by the intervening product **vector**. A monochromatic
triangle gives an idempotent central vector, leaving both ends nonempty.
By induction attach all triples at once to the old event input, using
its smaller old budget. Apply the old event with the central entries
retained. Multiply on the left and right by the corresponding projections
of the input carrying the two outside vectors. The old output is preserved
by the two absorption equalities in Section 2.

For a limit of products of old generators apply Simon's factorization
forest theorem to the finite images $(\gamma(u),t)$, with $t$ the
**old** tuple only. Induct on height for all arities of the new branch.
Leaves use compactness of the generators and the preceding argument.
Bounded arity uses subsequences and splitting the desired vector at
the limiting cuts. At unbounded arity the children share a fixed
idempotent image $(c,t)$, after extraction.

### Only two tuples have to fit together

Fix $n$ new readings. Group the children into blocks of length $N$
and a short tail. Choose $N$ large enough for the preceding interior
Ramsey argument on **two** vectors in $K^n$. Let $B$ be the compact
space of such blocks whose positions lie in the closure of the
lower-height child products of image $(c,t)$. For $a\in K^n$ let
$H_a$ be the closed set of blocks whose product admits $a$ above it.
This refers to actual upper witnesses, independently at the $n$ positions.

Choose a finite quotient $\xi$ separating every disjoint pair $H_a,H_b$
by the images of the $N$ words, coordinate by coordinate. This is
possible by compactness, the profinite topology and finiteness of the
pairs. This auxiliary quotient serves only to choose blocks in the
proof. Say $a$ fits a block provisionally if another block with the same
$\xi$-images belongs to $H_a$.

Two blocks conflict if some $a,b$ fitting them respectively satisfy
$H_a\cap H_b=\varnothing$. A sequence of pairwise conflicting blocks
has bounded length. Color each ordered pair of indices $i<j$ by one
witnessing pair $(a,b)$. A monochromatic triangle would put both $a$
and $b$ provisionally at its middle block, contrary to the choice of
$\xi$.

Take the first block and the last block not conflicting with it,
possibly itself. Repeat on the remaining suffix. The first blocks of
the successive portions are pairwise conflicting, so we obtain only
boundedly many portions. Pass to subsequences fixing their number and
the cases of one or two endpoint blocks and empty or nonempty interior.
Take limits position by position in endpoint blocks and the short tail,
and a limit of each nonempty intervening product. Split the desired
vector at these cuts. Single blocks and adjacent blocks are handled
by the lower height. For two separated endpoints write the three vectors
as $a,m,b$. Since $a,b$ fit the respective limits, they fit provisionally
along the subsequence eventually. Thus $H_a\cap H_b\ne\varnothing$.

Choose **one** block in the intersection. Split both vectors through
its $N$ positions. Ramsey on their paired products gives one common
interior interval with idempotent vectors $e,f$, so that
$$
                     a=l e p,\qquad b=q' f r .
$$
The outside parts are nonempty. The lower-height induction applied
with $2n$ readings, followed by products, supplies the joint entry
$(c,t,e,f)$ over that interval and the outside entries with $l,r$.
The height bound did not depend on the number of new readings.

Take the suffix supporting $p$, the actual intervening limit supporting
$m$, and the prefix supporting $q'$ in that order. Their product $w$
has image $c$, and $x=p m q'$ is available above $w$. Thus each $x_i$
is a legal middle in (2), using $h'=w$ and a witness $z_i\ge_k w$,
since $z_i\equiv_{k-1}w$. For $i=1,\ldots,n$ apply an event to the
same joint entry, using $e_i x_i f_i$ at position $i$, retaining
$f_j$ for $j<i$ and $e_j$ for $j>i$. The product has vector
$e x f$, and the old tuple stays $t$. Multiply by the two outside
entries. The result is exactly $a m b$, as required. This finishes
the height induction without a color that multiplies sets of readings.


## 5. Bounding the new depth by paths on $K$

Only the new branch needs a depth bound. Keep the old tuple of each
finite proof node fixed, including the positions consumed by old events.
We will equip a proof with choices of paths for reading its new entries.
The invariant is stronger than individual availability.

> Every finite list of permitted paths at a node can be read together
> in a proof there with the fixed old tuple and the same depth bounds.

The word “together” matters even at a finite quotient. For example, a
single reading of order two can give different values on odd and even
repetitions. One cannot treat those repetitions as one common input.

### A common repetition length

A path of value $a$ takes state $x\in K$ to $x a$. For a given proof
with permitted readings, consider walks using one such path per step.
Fix $N$ so that in every directed graph on $q$ states the same pairs
are joined by walks of lengths $N$ and $2N$. Indeed along sufficiently
large multiples of $q!$ reachability at that length can only increase.
A walk of length at least $q$ visits a simple cycle of length at most
$q$, which can be repeated to add $q!$ steps. Finitely many pairs and
graphs give a common point of stabilization.

Call a path through $N$ copies a block path. Concatenations of any
positive number of block paths can be compressed to a single block
path with the same value, and conversely any block path can be expanded
to any positive number. Use the equality at lengths $N,2N$ starting at
$1_K$ and iterate. In particular every block value is $l d r$ for block
values $l,d,r$ with $d^2=d$, by the interior triangle argument. All
required readings of a block can be made at one common length $N$ by
the invariant and coordinatewise multiplication.

### Padding a finite proof

Work up the original proof. Keep all its requested new readings
available. Seeds offer their literal reading. Products concatenate
any left and right paths independently. At an event take $N$ copies
of its already treated input. The finite root image and the old input
tuple are idempotent, so both persist. Every original idempotent new
reading also persists by choosing it in each copy.

* At an event on an old branch, apply that event retaining arbitrary
  idempotent block readings on the new branch. Pad on either side by
  another block of the input. On the old tuple use the left and
  right projections which absorb the old output. A permitted new path
  reads an arbitrary block, an idempotent block value, then another
  arbitrary block. This retains every block value by the preceding
  factorization.
* At an event on the new branch, keep its prescribed $d=e m f$.
  If $d$ is already a block value, replace the event by the input
  block alone. Otherwise allow the same three-part paths as above,
  with the additional option $d$ in the middle. Call this event
  **strict**. Its output permits $d$ itself by using $e,f$ on its
  sides. The old tuple is idempotent and unchanged.

All paths here are descriptions of individual scalar computations.
For a list of them, first ask together for the input paths required
for all the positions in each copy. At the central event one can
retain any finite list of idempotents and use as many identical
copies of $d$ as needed by the duplication argument of Section 2.
The alternative of retaining everything needs no event on the new
branch. This proves the invariant, without increasing any old depth.
The new depth is at most the maximum number of strict new events
on a path of this padded proof. Repeated copies occur in a product
and do not add their depths.

### Why every strict event costs a missing connection

At the input of a strict new event write $x\to y$ when some block
path takes $x$ to $y$. This is transitive by compression. Keep the
recurrent states $x\to x$ and identify mutually reachable ones.
The result is a partial order. The rank is the number of **ordered**
pairs of its classes for which the first does not reach the second.
It is at most $q(q-1)$.

Every block path passes, after expansion, through a recurrent state,
with at least one block on either side. Indeed expand to more than
$q+1$ blocks and use a repeated interior state. Between recurrent
classes consider also the connections possible through the output
of this event. These connections are independent of the representatives
chosen, since extra input blocks at either end of an output path can
be absorbed into its free outside blocks. All old connections persist.
There is at least one new connection. The states $e$ and $d=e m f$
are recurrent, via $e$ and $f$ respectively. There is an output path
from $e$ to $d$ by $d$ itself. Any input block path from $e$ to $d$
would, preceded by a block of value $e$ from $1_K$, give $d$ as a
block value, contrary to strictness.

Compare this inner event with the next strict new event above it on a
proof path. In a block of the outer input choose an occurrence of
the inner event through product factors and the free outside blocks
of intervening old events. This choice is possible even if the
original occurrence was inside a central test, since the same input
proof was copied on either side. Keep the occurrence fixed. At that
position the path of a single new reading can be spliced freely.
At a product the two choices are independent, and at an intervening
old event the splice leaves the central requirement intact.

For each recurrent class of the outer input take a representative $x$
and an outer block loop at $x$. Within the chosen occurrence of the
inner event, split its left outside block at an inner recurrent class
$i_x$, and its right one at an inner recurrent class $j_x$. The intervening
part is still an inner output path, by block compression. Thus
$$
 i_x\ \text{connects to }j_y\text{ through the inner output}
       \quad\Longrightarrow\quad x\to y
       \text{ at the outer input}.                         \tag{3}
$$
Indeed use the prefix of the loop of $x$, the indicated connection,
and the suffix of the loop of $y$. At the splice compress the extra
input blocks into the two outside blocks of the inner output. This
gives one valid outer block path.

Both $x\mapsto i_x$ and $x\mapsto j_x$ are injective on the chosen
representatives. For instance $i_x=i_y$, together with the two loop
connections $i_x$ to $j_x$ and $i_y$ to $j_y$, would give mutual
reachability by (3). The same argument applies to $j_x=j_y$.
Consequently each missing ordered pair at the outer input gives a
distinct pair $(i_x,j_y)$ missing even after the inner event. There
are strictly fewer such pairs than the inner input rank. The ranks
therefore strictly decrease from inner to outer strict events. And
each strict event starts with positive rank, because it adds a
connection. This proves the bound $q(q-1)$.

The argument does not assign a set of labels as a monoid entry or
compare right ideals of sets. It does exploit the fact that different
readings can follow different paths in the **same** proof. The
outgoing paths at the identity of $K$ reveal all its permitted values.
If one chooses to tabulate those values as sets, concatenating path
choices gives setwise multiplication again. The information about
simultaneous choices has not vanished. The proof uses it locally in
a finite derivation, without a second set-valued family at profinite
words.

## 6. Consequences for the finite algorithm

Sections 3–5 prove tuple attainment. In particular, start with a leaf
and attach branches successively. With full budgets the tuple family
at every word is exactly the simultaneous realization relation, by
induction from the leaves. The source for a branch is the fixed-arity
tuple relation of its child, with the child's own budgets. Section 2
verified the needed hypotheses for these sources.

There is also a smaller finite rule for the tree computation in
[the flat algorithm](flat-comparisons.md#2-the-finite-calculation-for-theorem-1).
Keep its seeds, products, finite content observation and recursion.
For an event on a root branch of level $k$ to a subtree $S$, use the
following test when its budget is positive.

1. Take an idempotent input tuple $p$ with one extra position on that
   branch, and let $e,f$ be the two positions to merge. Lower the
   branch budget by one in the input tree $T^-$. Leave every other
   count and budget unchanged.
2. For $k=2$, require $p$ in the table of $T^-$ and $m$ in the table
   of $S$ with content contained in that of $p$. For $k>2$, require
   $(m,p)$ in the table of a copy of $S$ with one fresh level-$(k-1)$
   edge to $T^-$, requesting one copy. Use the fresh budget
   $|K_{T^-}|(|K_{T^-}|-1)$.
3. Replace the two positions by $e m f$ and retain every other entry.
   Take the content of the input.

Soundness follows by powering the common witness $v$ for $p$. At
$k>2$ we have $z\le_{k-1}v$ for the middle witness. With $u=v^\omega$
we get $u\le_k v^{\omega-1}zu$ by polynomial insertion. The
idempotent readings survive on both powers of $v$, so the merged
reading is valid. At $k=2$ content gives $z\le_1 u$ and the same
conclusion using $uzu$. Products preserve simultaneous realizability.

Coverage follows directly from (1) and tuple attainment. An actual
event supplies the input at its original idempotent word. The new
edge attaches that whole input at the middle word while preserving
$m$, including when the old budgets at the root of $S$ are restricted.
Products and limits of actual generators suffice by finiteness of
the recorded labels. Termination is unchanged from
[Section 4 of the flat algorithm](flat-comparisons.md#4-why-the-recursion-stops).
The selection argument ignores counts only at the current root. It
allows any finite budget for the fresh edge below the level being
decremented.

The improvement in arity is concrete. A reduced-root call formerly
asked for three or six readings per old position. It now adds one
position on one branch. The child of that branch may itself have a
large product monoid, and the fresh recursive call still needs a
copy of a whole tree. This is no elementary complexity bound.

## 7. Assessment

The statement and the finite rule simplify together. One attachment
theorem expresses exactly which extra readings can share a given
word. There is no need to pass through greatest sets, deletion by
right ideals, or a second proof that arbitrary selections of their
members can be projected out. The main price is the synchronization
and splicing proof in Section 5. A naive rule allowing all repetition
lengths independently would fail even for the group of order two.

The scope of the attachment theorem is the ordinary hierarchy at levels
at least 2. The extension to nontrivial group bases is not claimed.

For completeness, scalar level 1 has a separate short test. Let $D_f$
be the scattered subwords of words of image $f$, a regular language
obtained by making letter transitions optional. Then $(s,F)$ belongs
to $\mathcal T_1$ exactly when
$$
                 \mu^{-1}(s)\cap\bigcap_{f\in F}D_f
                 \ne\varnothing .
$$
A word in the intersection gives witnesses directly. Conversely
the complement of each $D_f$ is a regular upward language in the
scattered subword order. Its minimal words have bounded length,
since a repeated state on an accepting run permits deletion of a
nonempty factor. Thus the complement is a finite union of level-1
tests for scattered subwords. A common profinite lower witness must
therefore lie in the closure of every $D_f$, as its chosen upper
witness of image $f$ lies there. By regularity and density the finite
intersection with the required image contains an ordinary word.


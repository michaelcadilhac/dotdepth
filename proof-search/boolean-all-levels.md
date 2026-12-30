# Boolean levels by simultaneous witnesses and smaller trees

Research proof relative to [Paperman VI](../clean-13/paperman-vi.tex).
It uses the edge form of attainment justified in
[the first two Boolean levels, §2](boolean-levels.md).
The special three-level construction in [Preservation](boolean-preservation.md)
is not needed.

**Claim.** Fix a finite alphabet and a quotienting Boolean algebra
$\mathcal B$ of regular languages. Put
$$
 \mathcal V_1=\operatorname{Pol}(\mathcal B),\qquad
 \mathcal V_{i+1}=\operatorname{Pol}(\operatorname{co}\mathcal V_i).
$$
Under the hypotheses of Paperman VI (finite idempotent index and
decidable separation for $\mathcal B$ or $\mathcal V_1$), one can decide
separation and covering for $\operatorname{Bool}(\mathcal V_k)$,
uniformly in $k\ge1$. For varying bases give the same separation
procedure and idempotent-distinguishing morphism as in Paperman VI.

Write $\le_i$ for implication on $\mathcal V_i$, and $\equiv_i$ for
mutual implication. Recall $x\le_j y$ implies $x\equiv_i y$ for $i<j$.
Let $\pi$ be agreement on the base. As in Paperman VI, augment a common
recognizer $\mu$ by the finite coordinate distinguishing idempotents,
and call its image $M$. Thus
$$
 \mu(x)=\mu(y)\quad\Longrightarrow\quad
 \pi(x^\omega)=\pi(y^\omega).                                      \tag{1}
$$

We compute all lists $a\in K=M^r$ of images of profinite words in
one $\equiv_k$ class, for any $r\ge1$. For regular languages
$X_1,\ldots,X_r$ recognized by $\mu$, a list in their respective accepting
sets means that a single class meets all their closures. This excludes
a finite Boolean-level cover of $X_1$ each member of which misses some
$X_i$, $i>1$. Conversely, without such a list finitely many languages of
$\mathcal V_k$ already distinguish every tuple from the $X_i$. Otherwise
take simultaneous limits for increasing finite lists of languages.
The Boolean atoms meeting $X_1$ give a cover. For $r=2$ this decides
separation.

One search rejects $a$ as soon as a finite ascending $\le_k$ path
with the prescribed cyclic list of images fails to exist. Each length
is decidable by the common-witness theorem of Paperman VI. If all
lengths exist, one
out of $s+1$ consecutive disjoint full cycles is constant on the first
$s$ languages of $\mathcal V_k$. Each membership bit can rise only once.
Take simultaneous limits. Conversely any equivalent list can be repeated.
So it remains to certify all lengths at once.

At $k=3$ a level-two merge leads to a comparison $z\le_1 v$.
The premise at $v$ has one more level-two position, so it allows one
fewer merge. A subsequent level-three merge at $z$ can repack those
positions into one and lose that progress. We keep the joint label at
$v$ and permit a larger remaining allowance only when the description
gets strictly smaller. The size ignores exactly the multiplicity being
increased, so increasing it still counts as progress.

## 1. Which tuples are meant

A label includes its type, hence specifies an element of a particular
finite monoid. We first define all possible types, without imposing
a global size bound. Each type has a relational morphism $D$ at a
prescribed root. Its label $t$ occurs at $u$ if $t\in D(u)$.

At level $k$ take one edge with monoid $K$, multiplicity
$1\le n\le N=|K|$, and possible entries
$$
 R(u)=\{(\mu(x_1),\ldots,\mu(x_r)):u\le_k x_1\equiv_k\cdots\equiv_k x_r\}.
$$
The type is $M\times K^n$, with $M$ recording the root.
These are the level-$k$ labels.

For $i<k$ a level-$i$ label consists of a level-$(i+1)$ label $a$
called the active label, and optionally an edge of level $i$. Its
shape $T$ is a finite rooted
tree, each vertex bearing a nonempty finite list of occurrences of
level-$(i+1)$ types. A position is a labelling of these occurrences
by values of their types. Its monoid $J_T$ is the product of their
monoids. The edge has $1\le l\le |J_T|$ positions of the same shape.
Thus the new monoid is the old one times $J_T^l$. The assignment
$m\in J_T$ belongs to $E_T(u)$ if each occurrence has a representative
where its label occurs, with the following constraints.

* Representatives at one vertex agree at level $i$.
* Representatives at a parent are $\le_i$ those at a child.
* Representatives at the root are above $u$ at level $i$.

Edges added in the successive steps of the definition are all incident
to the **same root**. Inside a position, each occurrence has its own
representative. In particular, for a fixed type the relation $D$ uses
the joint construction on all its root edges.

Use the generators of Paperman VI. Take products and limits of diagonal
letters and merges, including the empty product. A merge on edge $j$
starts with a tuple $p^2=p$ occurring at $h^2=h$ with one extra position
on that edge, within its cap. Replace two consecutive entries $e,f$
by $emf$, leaving everything else unchanged, with $m\in E_T(h)$ or
$m\in R(h)$ at the top. The recursion first defines the types inside
positions and then uses induction on the sum of the remaining increases
at the root. Diagonals repeat $\mu$ everywhere.

The following are precisely the edge properties used in the proof.

1. Every position belongs to its prescribed set. Deleting positions
   preserves occurrence, removing an edge if no position remains.
   For this property and attainment we also allow auxiliary relations
   with the top edge absent. With no root edges the relation at $u$
   consists just of $\mu(u)$.
2. The sets of entries and the joint relations respect products and
   limits, and split at $xcy$ into their values at $x$, the diagonal
   of $c$, and their values at $y$, for $c\in A\cup\{\varepsilon\}$.
3. **Attainment.** Appending a new edge with one position gives exactly
   the product of the old relation and the set of possible entries at
   the same root.

For clarity, the verification in [the two-level proof, §§2–3](boolean-levels.md)
applies inductively. For $R$, propagate a cut up a long cycle of
equivalent profinite words, using the lifting of cuts along $\le_k$.
Retain a cycle constant on finitely many languages on both sides
of the cut and pass to limits. For $E_T$, cycle through the occurrences
at each vertex and start each child cycle after the last parent term.
Split each occurrence label by induction. Retain a stable cycle at each
vertex and take simultaneous limits. Products give the opposite inclusions.
The proof of attainment in Paperman VI, §4, now applies unchanged as
explained in the two-level proof. It uses the diagonal, splitting and
preservation under limits of the edge sets. In particular it does not
assume that the positions of an old edge can be chosen independently.

## 2. When one label can replace another

At the top allow only identical labels. At level $i<k$ define
$S_i$ to be the length of the type of the active label $a$ at level
$i+1$ plus the size of **one** copy of the edge shape $T$, zero for
the second summand when absent. Use any fixed finite-string encoding
of abstract types with canonical names for vertices. Include all
multiplicities within $a$'s type and within the occurrence types of
$T$. Omit the current multiplicity $l$ from $S_i$. Write $b_i=|J_T|-l$
or zero if absent. For bounded $S_i$ there are only finitely many
labels, since the omitted multiplicity is bounded by the shape.

Say that $t'$ **dominates** $t$ at level $i$ if

* its active label dominates that of $t$,
* every position of $t$ maps to some position of $t'$, children going
  to weak descendants, each occurrence going to an occurrence at the
  image vertex with a dominating label,
* $(S_i(t'),b_i(t'))\le_{\rm lex}(S_i(t),b_i(t))$.

Here a weak descendant includes the vertex itself. A root can go
anywhere. Vertices, occurrences and positions may be
reused. If the source edge is absent the second requirement is empty.
This relation is reflexive, transitive and decidable. We make no claim
that the two labels occur at the same profinite word.

**Finiteness lemma.** A finite set of occurring level-one labels
dominates every occurring level-one label.

Here are the details. Write $Q_i$ for the classes of $\equiv_i$ ordered
by $\le_i$, and let $Q_0$ be a singleton. Convergence in $Q_i$ means
eventual agreement on each language of $\mathcal V_i$. A neighborhood
specifies agreement with a point on finitely many such languages.
Every sequence admits a convergent subsequence by choosing representatives.
Comparisons pass to limits. A fixed occurrence predicate at a class
(some representative supports this fixed label) passes to limits by
extracting the representatives. The map $Q_i\to Q_{i-1}$ respects
limits and is constant on comparable pairs.

We prove by descending induction that at each $q\in Q_{i-1}$ there
are finitely many level-$i$ labels occurring in $q$ which dominate
all such labels occurring throughout some neighborhood of $q$.
At $i=k$ simply keep all labels there. Each of the finitely many
missing labels remains absent nearby. At $i=1$ this is the desired
conclusion.

Fix $i<k$ and $q\in Q_{i-1}$. At each $x\in Q_i$ above $q$
(meaning that its image is $q$) decorate $x$ by the finite list of
level-$(i+1)$ labels supplied by induction. We first show that finitely
many finite ordered trees of these decorated classes receive all finite
ordered trees of classes in $Q_i$ rooted sufficiently near the preimage
of $q$. Here ordered means increasing along each branch. Siblings need
not be comparable. Source vertices may carry arbitrary finite nonempty lists of
level-$(i+1)$ labels occurring there. We require the same maps of
vertices and occurrences as above. Each target vertex is an actual
class, with actual labels, and each edge respects $\le_i$.

Call $x$ in the preimage good if one such target tree rooted at $x$
receives every source tree rooted sufficiently near $x$, including
roots outside the preimage. If any point is bad there is a maximal
bad one. Starting at a bad point, consider successively all languages
of $\mathcal V_i$. Move to a bad point above the current one satisfying
the next language if possible. The increasing sequence converges by
monotonicity and subsequence extraction. Its limit is bad, since a good
tree there would work for any late term after adjoining that term as
a new root. A strictly greater bad point would have supplied a missing
language when it was considered.

At a maximal bad $x$ let $U$ be the neighborhood where its finite
decoration suffices. Every successor outside $U$ is good and still
maps to $q$. Finitely many of their good neighborhoods cover these
successors. Indeed, enumerate the distinct neighborhoods and otherwise
take a limit of points escaping successive finite lists. For every
root sufficiently near $x$, all its successors lie in $U$ or in
this finite union, by the same argument using preservation of the
order under limits. Attach the corresponding good trees below $x$.
Map the initial part staying in $U$ to $x$, and at each first exit
use the appropriate good tree for the entire subtree. This contradicts
badness. Finitely many good neighborhoods now cover the preimage of
$q$. They contain the preimage of some neighborhood of $q$, since
otherwise a subsequential limit of escaping points would map to $q$.
This proves the assertion about trees.

For each occurrence in those finitely many target trees take its label
as active label and the entire subtree at its vertex as a single
position on the new edge. This level-$i$ label occurs inside $q$.
Indeed, choose a representative of the occurrence. The subtree lies
above this very representative, so attainment applies. Let $B$ bound
$S_i$ for the finitely many labels just obtained.

Take a source label occurring near $q$. In its realization put its
active label at the root and attach all its positions as child trees.
This is an ordered tree of classes by deletion. Map it into a target.
The label made at the image of the active occurrence meets the first
two conditions of domination. If the source size exceeds $B$ it meets
the third as well, whatever the new multiplicity. For sizes at most $B$,
keep **all** such labels occurring inside $q$, and shrink the neighborhood
to exclude each missing label. This is possible by finiteness and
preservation under limits. Small labels are now retained identically.
This proves the induction and the finiteness lemma.

## 3. The finite checks

Guess finitely many level-one types, including the pure top edge of
multiplicity one. Include all root multiplicity increases within their
caps. If a level-one edge below the top is present, include also, for
each occurrence in its shape, the type with that occurrence's type
active and one position of the whole subtree at its vertex. Close
under the same requirements. This is finite from finite starting data.
The bottom shapes used this way are rooted subtrees of the original
ones. The active types come from the original active types or the
finitely many occurrences, followed only by bounded root increases.

Guess any subset of the potential merges for these types, recording
the edge, position, idempotent enlarged premise $p$ and middle $m$.
For each label $t$ of each chosen type construct $L_t$ as in Paperman VI.
In all sequences with product $t$ substitute for each symbol $g$ the
union of its diagonal letters and the languages
$L_p\cap\mu^{-1}(p_0)$ for all chosen merges yielding $g$, with
$p_0$ the root image. Include the empty product. This is effective
regular substitution by induction on remaining increases.

For a chosen merge at level $j$, let $p_i$ be the level-$i$ part of
$p$, retaining all root fields at levels $\ge i$. Form the following
level-$j$ labels $z_j$.

* For $j=k$ form just $(m_1,\sigma m)$, with $\sigma$ rotating left.
* For $j<k$ take each occurrence of $m$ in turn. Use its label as active
  label and the restriction of $m$ to the whole subtree at that vertex
  as one position of level $j$.

Check every such choice.

**At $j=1$** require $L_p$ inseparable from $L_{z_1}$ by the given
procedure.

**At $j>1$** form one temporary level-one label as follows.

1. At level $j-1$ keep $z_j$ active. Append one position consisting of
   a root bearing $p_j$ and, as its children, all the level-$(j-1)$
   positions of $p$, each with its own labelling. Even when there are
   no such positions the root bearing $p_j$ is needed. Call this $z_{j-1}$.
2. For $i=j-2,\ldots,1$, keep $z_{i+1}$ active. If there are level-$i$
   positions in $p$, append one position with root bearing $z_{i+1}$
   and these old positions as its child trees. Otherwise append no
   edge. Call the result $z_i$.

Require some label $t$ of a guessed type dominating $z_1$ with
$L_t\ne\varnothing$. The temporary type itself need not be guessed.
All these checks are finite. Finally require $L_{(a_1,a)}\ne\varnothing$
at the pure top type to certify the proposed list $a$.

**Existence for a true list.** Start with the types of the finite family
in §2 and the specified initial type. Close as above. Choose every merge
actually occurring at an idempotent. Then $t\in D(u)$ implies
$u\in\overline{L_t}$ by induction on remaining increases, approximating
the factors of each product in any prescribed finite quotient.

At a true merge with root $h$, each $z_j$ occurs at a profinite word
$z$ above $h$ at level $j$. At the top take the first witness of $m$.
Otherwise take the occurrence's representative. In both cases use
attainment. This proves the base check when $j=1$. For $j>1$,
$z\equiv_{j-1}h$. The label $p_j$ occurs at $h$ by deletion and the
old positions are separately available there. Thus the first new tree
is available above $z$. At every lower level we still have
$z\equiv_i h$, so we may attach the old positions directly below the
new root at $z$. Single-position attainment at each step proves that
$z_1$ occurs at $z$. The finite family supplies a dominating label
with nonempty language. A true list $a$ gives the final test by
attainment at its first witness.

## 4. A decreasing measure for finite requests

Soundness does not assume that the guessed types have any of the
semantic witnesses used in §2.

At the top a request specifies $d\ge0$. It asks at the root for the
given root image and for each position an independent $\le_k$ chain
of $d$ terms above the root, repeating the colours in that position.

At level $i<k$ request the active label at the same root, with its own
level-$(i+1)$ request. On each position choose any finite forest, possibly
empty. Each node names an occurrence in that position and has its own
level-$(i+1)$ request for the label there. Children must name occurrences
at weak descendants of their parent's vertex. A forest root can name
any occurrence. Repetitions are allowed. In a realization forest roots
are above the active root at level $i$ and forest edges mean $\le_i$.
Each occurrence request is realized at its corresponding node.

For fixed request data the values multiply coordinatewise and pass to
limits by simultaneous extraction. This includes retaining the same data
on both flanks of a merge, using the two different flank labellings.

Use an integer rank $r_i$. Put $r_k=Nd+N-n$. At $i<k$, attach all
the requested forests to the active root. Give every vertex, including
the active root, weight $3^{r_{i+1}}$ for its own inner request.
Put $B_i$ equal to the maximum sum of weights on a branch starting
at the active root. With no forest nodes count just the active root.
Rank lexicographically by
$$
                       (B_i,S_i,b_i).
$$
To encode this as an integer, fix $C$ greater than all sizes and remaining
increases among the guessed types, the temporary comparison types and
all their active and nested types. Use $r_i=C^2 B_i+C S_i+b_i$.
Only $B_i$ is unbounded for the fixed certificate.

**Transfer.** For the types covered by this choice of $C$, if $t'$
dominates $t$, every request on $t$ can be
made on $t'$ with nonincreasing rank, and a realization gives one
of the original request at the same root. Follow the maps, copying
the request nodes individually. When several positions go to the same
position, use disjoint union of their forests. Leave unused positions
empty. By induction the inner ranks do not increase, no branch has
lengthened, and the final two coordinates satisfy the required inequality.
At the top the labels are identical. This proves transfer without
asserting inclusion of the exact joint relations.

**Decrease for the premise.** For a merge on edge $j$ used to make a
requested label, copy the request on the merged position onto both
flanks in $p$, keeping everything else. At the top an increased
multiplicity decreases $r_k$. Below the top, at $j$ the branch
maximum is unchanged since the duplicates are on separate branches.
The size ignores this multiplicity and $b_j$ drops by one. At every
$i<j$ the active term strictly decreases on every branch, so the
possible change in $S_i$ does not matter.

**Decrease for the comparison.** At the top, when $d>0$, ask for
depth $d-1$ at the rotated label $z_k$. Below the top, for each root
of the requested forest on the merged position take its occurrence
as in §3. Request its inner data at $z_j$ and its children with all
their descendants on the singleton position there. This drops the old
active term from every retained branch. In either case the request on
$z_j$ has strictly smaller $r_j$ than the original. If $j=1$ we are done.

For $j>1$ request one node at the root occurrence $p_j$ of the new
position, with the doubled premise request just described at level $j$.
Under that node put all old level-$(j-1)$ forests in their respective
child trees. On every branch of the new request at $j-1$ one power
of three is replaced by **two strictly smaller powers**. Their sum
is smaller, including when the old branch had no children.
At $i<j-1$ put the old forests directly into their child trees,
**skipping the extra root occurrence**. This is allowed since forest
roots can name any occurrence. The active weight strictly decreases
on every branch. Thus $r_1$ strictly decreases even after transfer to
the guessed dominating label.

## 5. Soundness, including the shared root

We prove by induction on $r_1$ that for each guessed type, each label
$t$, each $w\in\overline{L_t}$ and each finite request there is a
realization at some $x$ with
$$
       \mu(x)=t_0,\qquad \pi(x)^{\omega+1}=\pi(w)^{\omega+1}.       \tag{2}
$$
It suffices at each rank to prove this for words, then pass to limits
of realizations. Factor a word of $L_t$ according to its substitution.
Give each factor the same request data, with its own values. A diagonal
letter realizes everything at that letter.

At a merge contribution $w'\in L_p\cap\mu^{-1}(p_0)$ use the premise
decrease to obtain $v'$ realizing the doubled request and matching
the power of $w'$ in (2). If the merged position requests nothing
($d=0$ at the top or an empty forest below), discard one flank and
take $(v')^{\omega+1}$. All requested images are unchanged by
idempotence. Otherwise we construct a realization of the output $g$
at $H$ with
$$
              \mu(H)=p_0,\qquad \pi(H)=\pi((v')^\omega).
                                                                    \tag{3}
$$

For each comparison needed in §4 we obtain a realization of $z_j$
at $z$ and one of the **whole** doubled request on $p$ at $v$, with
$$
   \pi(v)^{\omega+1}=\pi(z)^{\omega+1}\quad(j=1),
   \qquad z\le_{j-1}v\quad(j>1).
$$
For $j=1$ take the two profinite words in the respective closures given
by inseparability. They agree on the Boolean base even when the oracle
uses $\mathcal V_1$. Apply induction separately to both. For $j>1$
apply induction at any word in the nonempty language of the dominating
label and use transfer. The active root is $z$ and the requested
$p_j$ node gives $v$ with the old level-$(j-1)$ forests above it.
For $i<j-1$ the skipped-root forests start above $z$ at level $i$.
Since $z\equiv_i v$, they also start above $v$. This restores all of
$p$ at one root. No equality between $v$ and $v'$ is needed.

Put $h=v^\omega$, $b=v^{\omega-1}$ and $q=bzh$. As in Paperman VI, §3,
$$
                              h\le_j q.
$$
Indeed for $j=1$ equality of the powers gives $\pi(q)=\pi(h)$.
For $j>1$ replace $v$ in $h=bvh$ by $z$ using the reversed comparison
on complements of $\mathcal V_{j-1}$. In either case $hqh=q$ and the
unmarked-copy argument applies. The entire doubled request is available
at $b$ and $h$ by products and limits, since $p$ is idempotent.

At $j=k$ take $H=h$. Use $z$ followed by the rotated chain of length
$d-1$ as the middle chain of length $d$. Multiply termwise between
the left chain at $b$ and the right chain at $h$. This starts above
$h$ by the displayed comparison and gives the required colours $emf$.
Unchanged positions use the premise at $h$.

At $j<k$ use a separate comparison for each root of the requested
forest of the merged position. Number these roots $1,\ldots,s$.
For root $a$ write $h_a,b_a,z_a$ for the profinite words just obtained.
On its entire tree, including all inner requests, multiply the left
flank realization at $b_a$, the middle realization starting at $z_a$
and the right flank realization at $h_a$ node by node. The first
comparison follows from $h_a\le_j b_a z_a h_a$, and the remaining
ones by compatibility. This gives $emf$ on that tree. To realize
all trees at once put $H=h_1\cdots h_s$. For tree $a$ use the left
flank in earlier factors and the right flank in later factors, giving
$$
                      e^{a-1}(emf)f^{s-a}=emf.
$$
Each premise supplied the entire forest on both flanks. Use the premise
on the unchanged positions in every factor. This also explains why
one comparison per first occurrence suffices even for repeated uses.

Every $h$ used here has image $p_0$ and the same base image
$\pi((v')^\omega)$ by (1). Thus (3) holds. At $v'$ delete the right
flank to get a projection $L$ with $Lg=g$. Appending $H$ gives a
realization at $v'H$ with base image exactly $\pi((w')^{\omega+1})$.
This also holds for the empty-request construction above.

Finally multiply the factor realizations. The product calculation
of [the two-level proof, §8](boolean-levels.md) gives (2).
Explicitly, for each changed factor $w'$ in $w=yw'z'$, its image
under $\mu$ is idempotent. Hence
$$
 w^\omega y w'= y w'(z'y w')^\omega,\qquad
 \pi((z'y w')^\omega)=\pi((z'y w'(w')^\omega)^\omega).
$$
The latter absorbs $\pi((w')^\omega)$ on the right. By (1) the
whole product realization $x$ has $\pi(x^\omega)=\pi(w^\omega)$.
In $\pi(w^\omega x)$ restore the original factors from left to right
using that absorption. This gives (2). The empty product realizes all
requests at the unit.

The final nonemptiness test therefore yields paths of every length.
Enumerate finite certificates in parallel with the rejection search.
Exactly one succeeds for each list. Project away the extra coordinate.
This proves the claim, with no effective bound on the sizes of the
guessed types required.

## The first possible loss of progress, revisited

Take $k=3$. A level-two merge puts the enlarged premise at $v$ in
a new comparison $z\le_1 v$. At $v$ the shape is unchanged and the
multiplicity has gone from $l$ to $l+1$. The remaining allowance
$|J_T|-l$ has therefore dropped by one.

A level-three comparison at $z$ may now change the tree containing
$v$. The old proof attempt in [Iteration](boolean-iteration.md)
would unpack the positions at $v$ and later replace them by one.
Instead, $v$ is an occurrence carrying its **joint level-two label**.
Taking a factor in a substitution can change its values but preserves
its type, which determines $S_2$ and $b_2$. Each comparison map acts
on the whole label with its current values as in §2. If its inner
branch sum stays fixed, a new allowance larger than
$|J_T|-l-1$ requires a strictly smaller $S_2$. Returning to the
original request at its original size and allowance is impossible.
The same alternative applies inside every deeper occurrence.

No class was prescribed in advance in this replacement. The finite
trees of §2 may move witnesses to a different class while preserving
the required order among them. This is why the argument is consistent
with the [unbounded lengths inside prescribed classes](boolean-local-classes.md).

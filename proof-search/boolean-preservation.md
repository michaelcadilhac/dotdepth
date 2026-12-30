# Keeping the old comparisons at the third Boolean level

We use the hypotheses and notation of
[the first two Boolean levels](boolean-levels.md). Put
$\mathcal V_3=\operatorname{Pol}(\operatorname{co}\mathcal V_2)$.
We show how to compute, for a given morphism $\mu$ into a finite monoid
and $r\ge1$, all tuples
$$
 (\mu(x_1),\ldots,\mu(x_r))\qquad
 \text{with }x_1\equiv_3\cdots\equiv_3 x_r.
$$
This gives separation and covering for $\operatorname{Bool}(\mathcal V_3)$.
We use the [finite domination lemma](boolean-domination.md) in §3 below.

The difficulty is that a comparison at level two can require a new comparison
at level one, say $z\le_1 v$. At $v$ several positions have already been
generated together. If a subsequent step replaces $z$, we still need the
whole tuple at $v$ with the same bound on further merges. We keep that
tuple as a single label while choosing new witnesses for the comparison
at $z$.

Roots and witnesses are profinite words throughout. As before, augment
$\mu$ by $\delta$, write $M$ for its image and put
$K=M^r$, $N=|K|$. Thus $\mu(v)=\mu(w)$ implies
$\pi(v^\omega)=\pi(w^\omega)$. Use §1 of the earlier note with $k=3$.
A tuple $a\in K$ is an answer if and only if there are $\le_3$-chains
of every finite length with colours cycling through $a$. The algorithm
of [Paperman VI](../clean-13/paperman-vi.tex) detects a missing length
if there is one. We give the other search.

## 1. How many merges remain?

For a position use a finite monoid $J$, a diagonal morphism $\Delta$
and sets $E(u)\subseteq J$ as in §2 of the earlier note. They contain
$\Delta(u)$, membership passes to limits, and
$$
 E(xcy)=E(x)\Delta(c)E(y)\qquad(c\in A\cup\{\varepsilon\}).
$$
An edge has a finite list of positions, possibly with different such
triples, and an integer $b\ge0$. We allow at most $b$ further merges
along this edge on a branch of the construction. Several edges at
the same root have their own bounds.

The tuple monoid consists of $M$ and one factor $J$ per position.
Define $D(u)$ for this choice of edges and bounds by taking products
and their limits of the diagonal letters and the following generators,
including the root in the product. The empty product is allowed.
On an edge with $b>0$ replace one position by two consecutive copies
and decrease $b$ by one. Denote the resulting relation by $D^+$.
For $h^2=h$ and $p^2=p\in D^+(h)$, replace the two entries $e,f$
by $emf$ with any $m\in E(h)$, leaving every other coordinate unchanged.
Use the result as a generator at $h$. This defines $D$ by induction on
the sum of the bounds. The root coordinate is always $\mu(u)$.

The graph contains its limits by the diagonal choice of approximating
products in Paperman VI, §2. Increasing any bounds enlarges the relation
by induction on the original sum. Each entry lies in its $E(u)$, since
at a merge $E(h)^3\subseteq E(h)$. We will need three more properties.

**Changing the positions.** On each edge choose a new list by taking
positions from the old list in any order, omitting or repeating them
at will. We can also replace a chosen type by another one using a monoid
morphism $\varphi:J\to J'$ with
$$
  \varphi\Delta=\Delta',\qquad \varphi(E(u))\subseteq E'(u)
   \quad\text{for every }u.
$$
Apply the corresponding maps to the entries. This gives a tuple in
the new relation at the same $u$ with the same bounds. Empty edges
may be omitted.

Indeed, use induction on the sum of the bounds. Products, limits and
letters respect these changes. If a merged entry is omitted, omit both
copies in the premise and restore the bound. If it is used several times,
we have to merge it in all the chosen positions. For each of those
positions in turn, make one generator at $h$ as follows. In the premise
keep both copies there, the right copy at each earlier use and the left
copy at each later use. Apply the specified morphisms. This is allowed
by induction at the decreased bound. Insert the image of $m$ at the
current position. Multiply these generators in order. At use $j$ out
of $s$ we obtain the appropriate image of
$$
              e^{j-1}(emf)f^{s-j}=emf.
$$
Idempotence preserves every other coordinate. The same calculation
permits simultaneous merges of disjoint pairs on one edge in an
idempotent premise at the cost of one decrease, even with different
middles.

**Splitting.** If $\Delta_{\rm all}$ denotes the full diagonal, then
$$
 D(xcy)=D(x)\Delta_{\rm all}(c)D(y).
 \tag{1}
$$
Use the proof of splitting in Paperman VI, §2. In detail, at a merge
write $g$ for the output, $L,R$ for the projections of $p$ keeping the
left and right copies respectively. Then $Lg=g=gR$. Compare
$h=xcy$ with $h=hh$. In the case $h=xct$, $y=th$, split the premise
at $xct$ by induction, project to the left copy and append $g$ at $h$.
The other case uses $h=tcy$, $x=ht$ and $gR=g$. At a product the cut
is in one factor. The cut comparison and passage of cuts to a subsequence
at limits are exactly those of Paperman VI, §2. Products give the reverse
inclusion.

**Adding an edge.** For a fresh edge with one position of type $J$
and bound $b\ge |J|-1$,
$$
              D_{\rm new}(u)=D_{\rm old}(u)\times E(u).
 \tag{2}
$$
To see this, on the new edge use $n$ positions with remaining bound
$|J|-n$. This is precisely the construction of §2 of the earlier note
on that edge. The proof of attainment in Paperman VI, §4, works with
the old bounds fixed in each application. Its induction parameter is
the sum of the old bounds plus $|J|-n$. A merge on an old edge decreases
this sum. To perform it after adjoining new positions one may have
a nonidempotent premise $p\in D^+(h)$. By (1),
$D^+(h)^2=D^+(h)$, so $p=LIV$ in that set with $I^2=I$, by taking
a long product and repeating a prefix product. For the two copied
positions $l,r$, merge $I$ around $V_l m L_r\in E(h)$, multiplying
on the left by $L$ retaining $l$ and on the right by $V$ retaining
$r$. The result keeps all new positions and has $p_l m p_r$ in the
merged position. The equation expansion, products and finite quotient
arguments of §4 use (1), the limit properties and the unchanged new
edge bound. In particular the generator set contains its limits by
fixing the choice of merge and all finite entries on a subsequence.
This proves (2) at $|J|-1$. Monotonicity and projection give the other
bounds.

For finitely many prescribed new positions we can use (2) once with
$J=\prod_i J_i$ and $E(u)=\prod_i E_i(u)$, then take the coordinate
projections on the new edge. This costs $|\prod_i J_i|-1$ regardless
of subsequent repetitions. In all these assertions the old positions
and their bounds stay fixed.

## 2. Three kinds of edges

On the upper edge use $J=K$ and
$$
 R(u)=\{(\mu(x_i))_{i=1}^r:u\le_3 x_1,\ x_1\equiv_3\cdots\equiv_3 x_r\}.
$$
The cut argument of §2 of the earlier note applies at level three.
Use $n$ positions and bound $N-n$ for $1\le n\le N$. Write
$U_n=M\times K^n$ and $D_n(u)\subseteq U_n$ for this edge alone.
By (2), $D_1(u)=\{\mu(u)\}\times R(u)$. For $a\in K$ put
$\alpha(a)=(a_1,\sigma a)\in U_1$, where $\sigma$ rotates left.
When $a\in R(h)$, taking $z=x_1$ gives
$$
              h\le_3 z,\qquad \alpha(a)\in D_1(z).
 \tag{3}
$$

An **inner tree** $T$ is a finite rooted tree carrying a nonempty list
of upper labels at each vertex. A label of type $n$ is an element of
$U_n$. The shape retains the types and omits the values. A decoration
assigns all the values. For an occurrence $i$ of type $n_i$ at a vertex
$v$, we require a word $w_i$ with the assigned label in $D_{n_i}(w_i)$.
Words at a vertex must be equivalent at level two. Words at a parent
must be $\le_2$ words at a child. Write $J_T=\prod_{i\in T}U_{n_i}$
for the monoid of decorations. Use $E_T(u)\subseteq J_T$ for those
realizable with the words at the root above $u$ at level two.
A middle edge has a list $T_1,\ldots,T_l$ of such positions and bound $b$.

A **joint label** consists of its type $(n,T_1,\ldots,T_l,b)$ and a value
in
$$
            U_n\times\prod_{j=1}^l J_{T_j}.
$$
Its predicate at $u$ is membership in the $D(u)$ of the upper and middle
edges together. With the middle edge absent use just $U_n$ and put
$b=0$. An **outer tree** $W$ and its monoid $J_W$ are defined in the
same way as $T,J_T$, using joint labels, their predicates and level one.
Use $E_W(u)$ for decorations realizable above $u$ at level one.
An outer edge has positions of these types. It is added to the two
previous edges by §1.

Both kinds of tree give legitimate position types. Diagonals use the
same word throughout and limits use simultaneous subsequences.
For splitting at level $j$ ($j=2$ or $1$), cycle through all the words
of each vertex, attaching the cycles of its children to its last term.
Starting with the given cut of $u$, propagate it along this finite tree
of $\le_j$ comparisons as in §2 of the earlier note. Use (1) on the
label at each term. For the first $q$ languages of $\mathcal V_j$ use
$2q+1$ cycles at each vertex. On some cycle membership in their closures
is constant on each side of the cut, since each membership can increase
only once on each side. Extract simultaneous limits of the retained
cycles as $q$ grows, fixing the finite tuple factors on a subsequence.
The two decorations obtained realize the required factors. Multiplication
gives the converse.

We order decorated trees as in §4 of the earlier note. A map sends each
child to a descendant of the image of its parent, possibly that image
itself. The root may map anywhere. Each label occurrence is sent to an
occurrence with the same type and value at the image vertex. Occurrences
can be reused. On shapes such a choice induces a monoid morphism on
decorations in the reverse direction. It preserves diagonals and carries
$E(u)$ into the corresponding $E'(u)$ by restriction of witnesses and
transitivity. Thus §1 applies also to maps of whole lists of inner trees.
The maps we use on outer trees preserve every joint label **exactly**,
including $b$ and every decorated middle position.

## 3. Finitely many shapes

For an $\equiv_1$-class $q$, let $F_b(q)$ consist of the upper label and
the entire list of decorated middle positions jointly attainable at
some word in $q$ with bound $b$. Here arbitrary lists and arbitrary
inner shapes are allowed. The empty list imposes only the upper condition.
The change of positions in §1 gives downward closure under maps of lists
of inner trees at fixed $b$. For each fixed label, membership passes
to limits of classes by extracting a convergent subsequence of the
witnessing words.

We use the following conclusion of the [domination lemma](boolean-domination.md).
There is a finite list of finite rooted trees of actual $\equiv_1$-classes
ordered by $\le_1$ along edges. Every finite such tree maps into some
listed tree, with the descendant convention above, so that for each
vertex sent from $q$ to $q'$,
$$
               F_b(q)\subseteq F_b(q')\quad\text{for every }b.
 \tag{4}
$$
This choice is made before restricting the inner shapes.

For each of the finitely many classes $q'$ in the list take a finite
cofinal family of decorated inner trees realizable in $q'$. Here
cofinal means that every inner tree realizable in that class maps into
one of the family. This is the finite-list argument of §4 of the earlier
note inside one fixed class. In the subsequence argument all witnesses
stay in the class, since membership in each language of $\mathcal V_1$
is fixed there. Include all rooted subtrees. Write $T_v$ for the
subtree at $v$ and put
$$
                    B_T=|J_T|-1.
$$
This choice also explains the local bound used in the domination lemma.
If a word in $q'$ has an upper label and a list of independently available
inner positions, put that upper label at a new root and attach the list
as children. The whole tree lies in $q'$ since $\le_2$ implies $\equiv_1$.
Map it into the cofinal family. At the image vertex $v$ choose the word
carrying the upper label. The entire decorated $T_v$ is available above
it. By (2) a single position $T_v$ with bound $B_{T_v}$ suffices. The
change of positions in §1 gives the original list at that bound, now
at this word in $q'$. This argument works separately in any fixed class.

For the algorithm restrict the middle edge to one shape $T$ repeated
$l$ times, with
$$
          1\le l\le |J_T|,\qquad b=|J_T|-l.
 \tag{5}
$$
The middle edge may also be absent. Use all the resulting joint types.
At every vertex of each listed tree of classes put one occurrence of
every supported joint label of these types. This gives finitely many
decorated outer trees. Each is realizable, since the occurrences have
separate words in the indicated class. Include the rooted subtrees.
By (4) any finite tree of classes carrying supported labels of the
restricted types maps into this list with every such label unchanged.
In particular, (4) still applies to the types in (5) even though we
chose their shapes after the list of classes.

## 4. A finite certificate

Guess finite nonempty lists of inner shapes and decorated outer trees,
closed under rooted subtrees, with the types just described. The classes
in §3 are used only in the existence proof. On an outer edge use $s$
copies of one listed shape $W$ with remaining bound $c=|J_W|-s$ for
$1\le s\le |J_W|$. This edge too may be absent, with $c=0$. Allow
every combination of these choices and all values in the tuple monoids,
independently of the decorations in the lists.

For a decorated tree $P$ of either kind and an occurrence $i$ at a
vertex $v$, write $A_i(P)$ for its label together with **one** new
position, the decorated subtree $P_v$ at its full bound $|J_{P_v}|-1$.
For an inner tree this gives a joint label. For an outer tree it gives
a full tuple, keeping the joint label at $i$ with all its positions.
In a realization of $P$, the word at $i$ admits $A_i(P)$ by (2), since
the words at $v$ are equivalent.

Guess a subset of the possible single merges in each monoid. Specify the
edge, position, idempotent premise $p$ and middle $m$ as in §1, checking
the types and bounds. Only an edge of positive remaining bound may be
chosen. Write $p_0$ for the root component. As in §5 of the earlier
note form the regular language $L_t$ for every typed tuple $t$. In all
sequences of tuples with product $t$, including the empty sequence for
the unit, substitute for each tuple $g$ any letter with that diagonal
or any word in $L_p\cap\mu^{-1}(p_0)$ from a guessed merge giving $g$.
The sum of the remaining bounds decreases in every substitution call.
Thus all these languages are effective and $L_t\subseteq\mu^{-1}(t_0)$.

Apply checks 2–4 to every guessed merge of the indicated kind.
In a premise write $p^{\rm up}$ for the
upper part, $p^{\rm joint}$ for the upper and middle parts, and view
each middle or outer entry as a decorated copy of its shape.

1. For each listed decorated outer tree $W$ and each occurrence $i$
   require $L_{A_i(W)}\ne\varnothing$.
2. For an upper merge with middle $a\in K$, form an inner tree $G$
   with $\alpha(a)$ and $p^{\rm up}$ at its root and all the middle
   entries of $p$ as child trees. Choose a listed outer tree $W$, a
   vertex $u$ and an occurrence there with upper part $\alpha(a)$ and
   just one middle position, say the decorated $T$, at bound $B_T$.
   Require a map $G\to T$ and a map of each outer entry of $p$ into
   $W_u$. All these choices are made together.
3. For a middle merge, view its middle as a decorated inner tree $P$.
   For every occurrence $i$ of $P$, form an outer tree with root
   labels $A_i(P)$ and $p^{\rm joint}$. Give it the outer entries of
   $p$ as child trees. Require a map into a listed outer tree.
4. For an outer merge with middle the decorated outer tree $P$, require
   for every occurrence $i$ of $P$ that $L_p$ be inseparable from
   $L_{A_i(P)}$ by the given procedure ($\mathcal B$ or $\mathcal V_1$).
5. For the proposed answer $a$, require $L_{(a_1,a)}\ne\varnothing$
   on the upper edge alone with $n=1$.

In check 2 only the active part is expanded into $G$.
For example, suppose an outer entry of $p$ contains a label with
$l+1$ middle positions of type $S$. Its image in $W_u$ must have the
same $l+1$ positions with the very same values and bound $|J_S|-l-1$.
This is the comparison that could be lost by expanding every joint label
into an inner tree.

### Existence of a certificate

Use the lists from §3. Choose every merge occurring in the definition
of $D$ at some idempotent root. Then
$$
                t\in D(u)\quad\Longrightarrow\quad
                u\in\overline{L_t}.
 \tag{6}
$$
Indeed, at a merge at $h$ the enlarged premise admits approximating
words in $L_p$ by induction on the sum of the remaining bounds.
Eventually their $\mu$-image is $p_0$. This gives approximations for
each generator. Match each factor of a product in any given finite
quotient, then take limits of products. This proves (6).

Check 1 follows from the realizations of the listed outer trees and (2).
For check 2 take $h$ at the merge and $z$ from (3). Since $h\equiv_2 z$,
projection of $p$ gives a realization of $G$ above $z$. Let $q$ be the
$\equiv_1$-class of $h$. In the unrestricted construction, (2) puts
$\alpha(a)$ and the one position $G$ together at $z$ with bound
$|J_G|-1$. This is a member of $F_{|J_G|-1}(q)$.

Make a tree of classes rooted at $q$, with the class trees of the
realized outer entries of $p$ as children. Use (4) and call the image
of $q$ the vertex $u$ with class $q'$. All old outer labels occur
unchanged at their images. Moreover $F_{|J_G|-1}(q')$ contains the
member just obtained. Projecting gives a realization of $G$ in $q'$,
since a $\le_2$ comparison stays in one $\equiv_1$-class. Map $G$ into
the cofinal inner family for $q'$. At the image of its root, take
the occurrence of $\alpha(a)$ and use (2) on the subtree there.
This supplies a supported joint label of the restricted type in
check 2, at that same $u$.

For check 3 the middle $P$ is realized above $h$ at level two. Every
occurrence is in the $\equiv_1$-class of $h$, and its word admits
$A_i(P)$. Projection gives $p^{\rm joint}$ at $h$, including the
decreased middle bound. The required outer tree is therefore realizable.
Apply (4) to its class tree. For check 4 the word at $i$ is above $h$
at level one and admits $A_i(P)$. Together with (6) this gives both
forms of inseparability. A true answer supplies check 5 at $x_1$ by
(2) and (6).

## 5. Requests of finite length

We prove that a successful certificate gives a true answer. In this
direction we use only the checks. In particular the guessed trees need
not be assumed realizable.

At an upper label in $U_n$ request depth $d\ge0$. At a word $x$ this
asks that $\mu(x)$ be the root coordinate and, independently for
each entry, that there be a $\le_3$-chain
of length $d$ above $x$ with the indicated cyclic colours. At a joint
label also give a finite forest for each middle position $T$. Each node
names an occurrence of $T$ and has an upper request of its own, with
the label given by that entry. A child names an occurrence at a
descendant of its parent's vertex, possibly the same vertex. The roots
of this forest must be above $x$ at level two and its edges mean
$\le_2$. For a full tuple give in addition a finite forest for each
outer position $W$, using the same convention at level one. Each node
now has its own joint request, including all its middle forests.
Forests may be empty. Occurrences can be used repeatedly and the
requests at different uses are independent.

For fixed requests the witnesses multiply coordinatewise and pass to
limits by simultaneous extraction. At an idempotent tuple, witnesses
at $v$ therefore supply witnesses at $v^\omega$ and $v^{\omega-1}$
by limits of positive powers.

**Induction claim.** For every finite request on $t$ and $w\in L_t$
there is a realization at $x$ with
$$
         \mu(x)=t_0,\qquad \pi(x)^{\omega+1}=\pi(w)^{\omega+1}.
 \tag{7}
$$
For each request the claim extends to $w\in\overline{L_t}$ by
extracting convergent subsequences of all its witnesses.

Give an upper request weight
$$
               H(n,d)=3^{Nd+N-n}.
$$
For a joint request attach all its middle forests to the active upper
request. Let $S$ be the maximum sum of upper weights on one branch
starting at the active root, counting the root. Fix $B$ equal to
the largest $B_T$ on the finite list. The rank of the joint request is
$$
                 P=(B+1)S+b.
$$
For a full request attach all outer forests to the active joint request.
Take the maximum sum of $3^P$ over one branch starting there, with $P$
computed separately at each node. Break ties by $c$, the remaining
bound on the outer edge. In either maximum the branch may consist of
the active root alone.

For a merge used in the substitution let $w'\in L_p$ be the substituted
word. Give its premise the old requests, duplicating the request on the
merged position on both flanks. An upper merge decreases $H$ at the
active root. A middle merge preserves $S$ and decreases $b$ by one.
An outer merge preserves the outer maximum and decreases $c$ by one.
Thus the premise always has smaller rank. Induction gives a realization
at $v'$ satisfying (7) for $w'$.

If the merged upper entry asks for depth zero, or the merged forest
is empty, use $(v')^{\omega+1}$ and discard one flank. The changed
entry has no requirement and idempotence keeps the others.
Otherwise we construct a realization of the merge output $g$ at $H_0$
such that
$$
           \mu(H_0)=p_0,\qquad \pi(H_0)=\pi((v')^\omega).
 \tag{8}
$$
Then $v'H_0$ realizes $g$, since retaining the left flank at $v'$
gives a tuple $L$ with $Lg=g$. Its $\pi$-image is
$\pi(w')^{\omega+1}$. In proving (8) we may choose other realizations
of the premise.

## 6. The comparison at a merge

For the level $j$ of the merge, write $h=v^\omega$,
$r_v=v^{\omega-1}$. We use
$$
 h\le_j r_v z h
 \quad\text{if}\quad
 \begin{cases}
  z\le_{j-1}v & (j=2,3),\\
  \pi(z)^{\omega+1}=\pi(v)^{\omega+1} & (j=1).
 \end{cases}
 \tag{9}
$$
This is the unmarked-copy calculation in Paperman VI, §3.
We must get the premise at this $v$ and the middle at this $z$.

### Upper merge

Take the outer occurrence chosen in check 2 and apply check 1 there.
At this occurrence request depth $d-1$. In its one middle position
ask for one node bearing the mapped $p^{\rm up}$ of depth $d$.
Below that node put all the old middle forests using the maps of the
corresponding children of $G$. In the one outer position put all the
old outer forests using the maps into $W_u$ of check 2. Each old
outer node keeps its entire joint request, including its middle
forests and bound.

In the active inner tree each old branch replaces $H(n,d)$ by
$$
           H(1,d-1)=3^{Nd-1},\qquad
           H(n+1,d)=3^{Nd+N-n-1}.
$$
Their sum is strictly smaller than $H(n,d)$, since each is at most a
third of it. Hence $S$ decreases, and so does $P$ even with the fresh
middle bound. All other outer nodes keep their ranks. Induction on a
word from check 1 supplies a root $z$ and a word $v$ at the requested
middle node with $z\le_2 v$. All old outer forests start above $z$
at level one. Since $z\equiv_1 v$, they start above that same $v$ too.
Thus $v$ realizes the full doubled premise.

Use $H_0=h$ in (8). By (9) the chain starting at $z$ followed by its
$d-1$ terms, multiplied between the two flank chains at $r_v$ and $h$,
starts above $h$ at level three. Its colours are $eaf$ as required.
Take all unchanged requests at $h$. Equation (8) follows from
$\mu(v)=p_0=\mu(v')$ and the choice of $\delta$.

### Middle merge

Consider one root of the merged forest naming occurrence $i$ of the
decorated middle $P_0$. Use the map in check 3. Apply check 1 at the
image of $A_i(P_0)$. Use the upper depth of this root, and in its
single middle position put the forest of its children, with all their
descendants. This is legal on the subtree at the occurrence $i$.
In the single outer position ask for one node bearing the image of
$p^{\rm joint}$. Give it the active joint request of the doubled
premise, with the **whole** merged forest copied onto each flank.
Below that node put all old outer forests, mapping their occurrences
by check 3.

The joint request at the new active root uses a subtree of the
old inner request. Each branch drops at least the former active
upper weight, so its $S$ is strictly smaller. At the node bearing
$p^{\rm joint}$, $S$ is unchanged and $b$ decreases by one.
Both joint ranks are therefore strictly smaller than the old active
rank $P$. The sum of the two new powers of three is less than $3^P$.
All old outer descendants keep their exact joint labels and requests.
Thus we may use induction. It gives $z\le_1 v$ with the middle request
for this branch tree at $z$ and the complete doubled premise at $v$.

### Outer merge

For one root of the merged forest naming $i$ in the decorated middle
$P_0$, check 4 gives words in $\overline{L_p}$ and
$\overline{L_{A_i(P_0)}}$ agreeing on $\mathcal B$, by the pairs
criterion of Paperman VI, §1. For the first use the doubled premise
request, including the entire forest on each flank. For the second
take the joint request at the chosen root and put the forest of its
children in the one outer position. Every branch of the latter drops
the old active term $3^P$, so its rank too is smaller. Induction
gives $v,z$ with the power equality in (9).

### One word for all the roots of the forest

For either forest merge number the roots from $1$ to $t$. The
preceding construction gives $v_j,z_j$ separately for root $j$.
Write $h_j=v_j^\omega$. At $h_j$ multiply the left flank realization
at $v_j^{\omega-1}$, the middle at $z_j$ and the right flank at $h_j$
on the entire tree starting at root $j$. The first comparison holds
by (9), every subsequent comparison by multiplication. This includes
all upper chains and, at an outer merge, every attached middle forest.
We have obtained the required values $emf$ for this tree. We also
have the whole idempotent premise at $h_j$.

Take $H_0=h_1\cdots h_t$. For the tree starting at root $j$ use the
left flank in each earlier factor, the merged tree in factor $j$
and the right flank in each later factor. This gives
$e^{j-1}(emf)f^{t-j}=emf$. For unchanged positions multiply the
premise realizations in all factors. Each $h_j$ has image $p_0$
and $\pi(h_j)=\pi((v')^\omega)$, so their product satisfies (8).

## 7. Products and termination

We have the hypotheses of the products calculation in §8 of the
earlier note. Each letter uses its own diagonal. Each substituted
factor $w'$ gives a realization with the same idempotent $\mu$-image
and $\pi$-image $\pi(w')^{\omega+1}$. Multiplying these realizations
gives the requested tuple at $x$. For completeness, in
$\pi(w^\omega x)$ replace the factors from left to right. At
$w=yw'z$ put $f=(w')^\omega$. We have
$$
  w^\omega yw'=yw'(zyw')^\omega,\qquad
  \pi((zyw')^\omega)=\pi((zyw'f)^\omega).
$$
The second equality follows from the idempotence of $\mu(w')$
and the choice of $\delta$. The last power absorbs $\pi(f)$ on
the right, which justifies the replacement. Since
$\pi(x^\omega)=\pi(w^\omega)$ this gives (7). The empty product
uses the unit throughout. This finishes the induction.

By check 5 and (7) there are chains of every length with the proposed
colours. Conversely every true answer has a finite certificate by §4.
Enumerate the certificates in parallel with the search for a missing
length, for every tuple in the finite monoid. Project away $\delta$
at the end. The separation and covering conclusions follow as in §8
of [the earlier note](boolean-levels.md).

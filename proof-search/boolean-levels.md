# Simultaneous witnesses at the first two Boolean levels

Fix a finite alphabet $A$ and a quotienting Boolean algebra $\mathcal B$ of
regular languages. Write
$$
\mathcal V_1=\operatorname{Pol}(\mathcal B),\qquad
\mathcal V_2=\operatorname{Pol}(\operatorname{co}\mathcal V_1).
$$
Let $\pi$ be the quotient of the free profinite monoid by agreement on
$\mathcal B$. Assume that its image has finitely many idempotents and that
separation is decidable for $\mathcal B$ or for $\mathcal V_1$.

**Claim.** Given $k\in\{1,2\}$, $r\geq 1$ and a morphism $\mu$ into a finite
monoid, one can compute all
$$
(\mu(x_1),\ldots,\mu(x_r))\qquad
\text{with }x_1\equiv_k\cdots\equiv_k x_r.
$$
Here $x\leq_j y$ means that membership of $x$ in the closure of a language
of $\mathcal V_j$ implies membership of $y$, and $\equiv_j$ is the associated
equivalence. This is agreement on $\operatorname{Bool}(\mathcal V_j)$.
In particular the claim decides separation and covering at these two
Boolean levels. [Iteration](boolean-iteration.md) gives a third level
for Straubing–Thérien and explains where the general argument stops.

We use [Paperman VI](../clean-13/paperman-vi.tex), in particular the
attainment theorem in Sections 2–4. The new issue is that the length of a
chain witnessing agreement has no given bound. We give a finite certificate
for the existence of chains of all lengths. At the second level we have to
keep several comparisons at the first level while extending the chain.
The finite list in Section 4 below is what makes the certificate possible.

## 1. The two searches

Use the profinite words and limits of Paperman VI. We repeatedly take a
simultaneous convergent subsequence of finitely many sequences, by stabilizing
their images successively under an enumeration of the finite morphisms.
All comparisons above pass to limits and respect multiplication.

As in Paperman VI, enlarge $\mu$ by the finite morphism $\delta$ distinguishing
the idempotents of the image of $\pi$, and restrict to the image $M$. In
particular
$$
\mu(v)=\mu(w)\quad\Longrightarrow\quad
\pi(v^\omega)=\pi(w^\omega).
\tag{1}
$$
For a fixed base we use the same fixed $\delta$ as in that paper. For varying
bases the procedure takes $\delta$ and the separation procedure as data.
Project away the extra coordinates at the end.

Put $K=M^r$, $N=|K|$. For $a=(a_1,\ldots,a_r)\in K$ write
$\sigma a=(a_2,\ldots,a_r,a_1)$. A chain of length $d$ with colours $a$
above $u$ consists of
$$
u\leq_k y_1\leq_k\cdots\leq_k y_d,\qquad
\mu(y_i)=a_{1+((i-1)\bmod r)}.
$$
Length zero asks nothing. Write $a\in R(u)$ if some $x_1,\ldots,x_r$ of
these images are all equivalent at level $k$ and above $u$.

This is equivalent to the existence of chains of every length above $u$.
One direction repeats the witnesses. For the other, exhaust $\mathcal V_k$
by finite lists of tests. Given $q$ tests, take $q+1$ consecutive disjoint
blocks of $r$ terms in a chain. Each test can change from false to true at
most once, so one block agrees throughout on all $q$ tests. Extract a
simultaneous limit of the selected blocks as the lists increase. The argument
also works with a varying initial word if we want just an equivalent tuple.

For a proposed output $a$, test successively the paths of length $d$ with the
prescribed cyclic images, using the common-witness algorithm of Paperman VI.
If some test fails, reject $a$. In parallel search for the positive
certificate described below. We will show that one of the searches succeeds.

## 2. An application of attainment

We specify the version of attainment used twice in the proof. Each kind of
edge comes with a finite monoid $J$, a diagonal morphism $\Delta$ into $J$
and sets $E(u)\subseteq J$ of possible entries. We use the following
properties.

* $\Delta(u)\in E(u)$ and membership in $E(u)$ passes to limits of $u$.
* For $b\in A\cup\{\varepsilon\}$ one has
  $E(xby)=E(x)\Delta(b)E(y)$.

For finitely many root edges of multiplicities $1\leq n\leq |J|$, define
$D(u)$ as in Section 2 of Paperman VI. The root coordinate is $\mu(u)$.
Take products and their limits of the diagonal letters and the following
generators at idempotents $h$. Increase the multiplicity of one edge by
one, within the bound, and take an idempotent tuple $p$ in the resulting
$D^+(h)$. Replace two consecutive entries $e,f$ of $p$ on this edge by
$emf$ for any $m\in E(h)$, leaving the other coordinates unchanged.
Call this operation a merge. Define the relation at larger multiplicities first,
inducting on the sum of the remaining increases. With no edges $D(u)=\{\mu(u)\}$.

The conclusions we use are

1. deleting positions, including a whole edge, preserves membership in the
   corresponding $D(u)$, and each position lies in $E(u)$,
2. $D(xby)=D(x)\Delta_{\rm all}(b)D(y)$ with the full diagonal,
3. adding a new edge of multiplicity one gives $D_{\rm new}(u)=D(u)\times E(u)$.

Here is why the proof in Paperman VI applies. In deletion a retained merged
position lies in $E(h)^3\subseteq E(h)$. In splitting, deleting the right
or left flank of $p$ gives tuples $L,P$ with $Lg=g=gP$ for the merge
output $g$, and one compares the given cut with $h=hh$ exactly as in
Section 2. The generator sets contain limits, by fixing the finite data of
a merge on a subsequence. In the proof of attainment the possible entries
on the new edge are denoted by $R(u)$ there. Its use of polynomial closure
is to prove the cut equality above. The rest of Section 4 uses only that
equality, preservation under limits, the diagonal and the indicated merge
rule. In particular $D^+(h)^2=D^+(h)$, the expansion of equations uses the
same bound $|J|$, and the two finite-quotient arguments apply to these
finite sets. This gives the three conclusions also for the edges here.
The third conclusion concerns a **new** edge. We will use no assertion of
independence for several positions on the same edge.

For the first kind of edge take $J=K$, $E=R$ and the diagonal with equal entries
$(\mu(u),\ldots,\mu(u))$. We call this the upper edge. Limit preservation
follows by extracting the $r$ witnesses. To prove the cut equality, use
the following fact from the products argument in Section 4 of Paperman VI.
If $xby\leq_j z$ then $z=x'by'$ with $x\leq_j x'$ and $y\leq_j y'$.
Indeed, intersect finitely many tests containing each factor, use closure
under marked and unmarked products, and pass to simultaneous limits over
increasing lists of tests.

Starting at $xby$, propagate the cut along a chain repeating the $r$
witnesses. With $q$ tests one of $2q+1$ blocks of length $r$ is constant
on the tests on both sides of the cut. Pass to limits to obtain a tuple
in $R(x)$ and one in $R(y)$ with the required product. The reverse
inclusion follows by multiplication.

Write
$$
U_n=M\times K^n,\qquad D_n(u)\subseteq U_n
\qquad(1\leq n\leq N)
$$
for the tuple monoid and the construction with just this edge.
In particular
$$
D_1(u)=\{\mu(u)\}\times R(u).
\tag{2}
$$
For a middle $a\in R(h)$ we may therefore choose $z$ with
$$
h\leq_k z,\qquad (a_1,\sigma a)\in D_1(z).
\tag{3}
$$
Take $z=x_1$ among the equivalent witnesses. The rotation in (3) will
let us shorten the chain by one.

## 3. The lower edge for \(k=2\)

The constructions in Sections 3 and 4 are needed only for $k=2$.
Here $x\leq_2 y$ implies $x\equiv_1 y$, since $\mathcal V_2$ contains
$\mathcal V_1$ and its complements.

A **template** is a finite rooted tree. At each vertex put a nonempty
finite list of labels from the disjoint union of the $U_n$. For a label
occurrence $i$ of type $n_i$ write $\lambda_i\in U_{n_i}$ for its value.
The template is feasible if one can assign a profinite word $w_i$ to every
occurrence so that

* $\lambda_i\in D_{n_i}(w_i)$,
* words at one vertex are equivalent at level one,
* words at a parent are $\leq_1$ words at its child.

Repetitions of a label at one vertex can be dropped for feasibility.
The words at distinct occurrences can be different even at one vertex.

The **shape** $T$ retains the vertices, occurrences and types, omitting
the values. Write $T_v$ for the subtree at $v$, including $v$, and put
$$
J_T=\prod_{i\in T}U_{n_i}.
$$
Let $E_T(u)\subseteq J_T$ consist of the feasible assignments of values
for which the words at the root vertex can all be chosen above $u$ at
level one. This is our lower edge. Its diagonal is the full diagonal and
it preserves limits by simultaneous extraction.

To check splitting at $xby$, fix a realization above $xby$. At each vertex
form a long chain cycling through all its assigned words. Attach the chains
of its children after the last term, independently. Starting at $xby$,
propagate the cut along this finite tree of comparisons at level one.
At each occurrence split the $D_{n_i}$ tuple by conclusion 2 of Section 2.
For the first $q$ tests use $2q+1$ cycles at each vertex and retain a cycle
constant on those tests on both sides of the cut. The retained cycles still
respect all parent-child comparisons by transitivity. Extract simultaneous
limits, fixing the finitely many retained tuple factors on a subsequence.
This gives $E_T(xby)\subseteq E_T(x)\Delta_T(b)E_T(y)$. Multiplication
gives the reverse inclusion.

Use one upper edge of multiplicity $n$ and one lower edge of shape $T$ and
multiplicity $\ell$, allowing $\ell=0$ to omit it. Denote the result by
$$
D^T_{n,\ell}(u)\subseteq U_n\times J_T^\ell,
\qquad 1\leq n\leq N,\quad 0\leq\ell\leq |J_T|.
$$
We identify $D^T_{n,0}$ with $D_n$. By attainment
$$
D^T_{n,1}(u)=D_n(u)\times E_T(u).
\tag{4}
$$
For example, if a template with values $\lambda$ is realized and $i$
occurs at $v$, then
$$
(\lambda_i,\lambda|_{T_v})\in D^{T_v}_{n_i,1}(w_i).
\tag{5}
$$
All words at $v$ are equivalent, so the entire subtree is available
above this particular $w_i$.

## 4. A finite list of feasible templates

Write $S\preceq T$ if there is a map of vertices of $S$ into $T$ taking
each child to a descendant of the image of its parent, possibly that
image itself. At every vertex all labels must occur at the image. The root
can map anywhere. The map can identify vertices and reuse occurrences.
Feasibility passes from $T$ to $S$.

**Finite list.** There exist finitely many feasible templates such that
every feasible template maps into one of them.

First identify the labels at a vertex with a nonempty subset of the finite
alphabet $\bigsqcup_n U_n$. By Kruskal's tree theorem this order is a
well-quasi-order. Indeed a label-preserving homeomorphic embedding gives
one of our maps. Consequently the infeasible templates have a finite
obstruction list $\mathcal F$. Otherwise one could keep choosing an
infeasible template above none of the previous choices.

Every infeasible template on that finite list fails already for finitely
many languages of $\mathcal V_1$. Otherwise take one representative per
occurrence for increasing finite lists of languages, retaining the exact
$D_n$ conditions and requiring only the selected implications and agreements.
Simultaneous limits give a realization. Combine these finite lists. A
template passing the resulting tests is feasible, since the test conditions
pass to every template mapping into it, so it avoids every forbidden tree.

Record the membership profile on these languages of each profinite word.
At each profile put every label attainable there, discarding profiles
with no labels. Starting at each remaining profile, unfold all strict
inclusions of profiles into a finite tree. This tree passes the finite
tests by choosing a representative separately for each occurrence.
Thus it is feasible. Every feasible template maps to one of these trees
by following the profiles in a realization, staying at the same vertex on
equality. We need neither the forbidden trees nor the languages effectively.

## 5. A finite positive certificate

At $k=1$ use just the tuple monoids $U_n$. At $k=2$ guess a nonempty
finite list of decorated templates, including their rooted subtrees.
Use $U_n$ and all $U_n\times J_T^\ell$ for their shapes within the
bounds above. For these shapes allow **all** values of the appropriate
types in the tuple monoids, irrespective of the decoration in the list.

For every monoid guess a subset of the possible merges. A merge specifies
the edge, position, idempotent tuple $p$ in the monoid with one extra
position, and middle $m$ of the edge monoid. Its output $g$ replaces
the two consecutive flanks $e,f$ by $emf$. Write $p_0$ for its root
coordinate. Only the finite monoid conditions have been imposed so far.

For each tuple $t$ construct a regular language $L_t$, with the monoid
understood as part of the index. We also write $L_n(t)$ and
$L^T_{n,\ell}(t)$ to make that index explicit. Take all sequences of
tuples with product $t$, including the empty sequence for the unit.
Substitute for each symbol $g$ the union of

* each single letter whose full diagonal is $g$,
* $L_p\cap\mu^{-1}(p_0)$ for each chosen merge with output $g$.

This is regular substitution in a language recognized by multiplication.
The definition only calls the language of the enlarged premise. Construct
the languages first at the largest multiplicities, using pure $U_n$ at
$\ell=0$ with only the upper edge. Every word of $L_t$ has image $t_0$.

Check all the following conditions.

1. At $k=1$, for each chosen upper merge with middle $a\in K$, require
   $L_p$ inseparable from $L_1((a_1,\sigma a))$ by the given procedure.
2. At $k=2$, for every listed decorated template $(T,\lambda)$, every
   vertex $v$ and every occurrence $i$ at $v$, require
   $L^{T_v}_{n_i,1}((\lambda_i,\lambda|_{T_v}))\ne\varnothing$.
3. At $k=2$, for every chosen upper merge with middle $a$, write
   $p=(p_{\rm up},p_1,\ldots,p_\ell)$ with $p_{\rm up}\in U_{n+1}$.
   Form a template with two labels at the root,
   $p_{\rm up}$ and $(a_1,\sigma a)\in U_1$. Give it $\ell$ child
   trees, copies of $T$ decorated respectively by $p_1,\ldots,p_\ell$.
   For a pure upper merge there are no children. Require a map
   $\preceq$ into some listed template.
4. At $k=2$, for each chosen lower merge with middle $m\in J_T$, and
   for every occurrence $i$ at every vertex $v$ of $T$, require $L_p$
   inseparable from
   $L^{T_v}_{n_i,1}((m_i,m|_{T_v}))$ by the given procedure.
5. To certify the proposed output $a$, require
   $L_1((a_1,a))\ne\varnothing$ in the pure upper monoid.

Every test is finite. In particular the two languages in an inseparability
test have already been computed. Enumerate the finite lists and choices
of merges and accept if one passes.

**Completeness.** At $k=2$ take the list of Section 4 and close it under
rooted subtrees. In every monoid choose all merges that occur in the
definition of $D$ at some idempotent root. For these choices
$$
t\in D(u)\quad\Longrightarrow\quad u\in\overline{L_t}.
\tag{6}
$$
Indeed an actual merge at $h$ has $p\in D^+(h)$ and $\mu(h)=p_0$.
By induction on the remaining increases $h$ is a limit of its substituted
words. Approximate a product of generators factor by factor in each finite
quotient, then take limits, as in Section 3 of Paperman VI.

For test 1 use (3) and (6). A comparison $h\leq_1z$ witnesses
inseparability for either permitted procedure. Test 2 follows from (5).
For test 3 take $h$ at the actual merge and $z$ from (3). We have
$h\equiv_1z$. Deletion gives $p_{\rm up}\in D_{n+1}(h)$ and
$p_j\in E_T(h)$ for every old lower position. Thus the required template
is feasible. For test 4 an actual middle has witnesses above $h$ at
level one. Apply (5) at each occurrence and use (6). Finally, if $a$
is a true output, (2) at $x_1$ gives test 5.

## 6. What a successful certificate guarantees

The chosen merges may refer to one another in the checks. We prove
soundness by induction on finite requests, without assuming the guessed
templates feasible.

At a tuple of type $U_n$ a request of depth $d\geq0$ at $x$ asks for its
root image $\mu(x)$ and for each of its $n$ entries a chain of length $d$
of the indicated colours above $x$. The $n$ chains are independent.
Call this the active request.

For a tuple of type $U_n\times J_T^\ell$ also choose a finite forest for
each lower position. A forest may be empty. Each node names a label
occurrence $i$ of $T$ and has its own depth $d_i\geq0$. Its children
must name occurrences at descendants, possibly the same vertex, of
the vertex of $i$. All repetitions and branching are allowed. In a
realization the roots of the forest are above $x$ at level one, and the
forest edges mean $\leq_1$. At a node naming $i$ we ask for the request
of type $U_{n_i}$ and depth $d_i$ given by coordinate $i$ of that lower
position. Different uses of the same occurrence may have different depths.

For fixed requests, realizations multiply coordinatewise and pass to
limits by simultaneous extraction. In particular at an idempotent tuple,
a realization at $u$ supplies the same requests at $u^\omega$ and
$u^{\omega-1}$ by taking limits of positive powers.

**Induction claim.** Given a word $w\in L_t$ and any such finite request,
there is a realization at $x$ with
$$
\mu(x)=t_0,\qquad \pi(x)^{\omega+1}=\pi(w)^{\omega+1}.
\tag{7}
$$
Once this is proved for words at a given request, it holds for
$w\in\overline{L_t}$ by extracting the realizations.

Give a request of type $U_n$ and depth $d$ weight $3^{Nd+N-n}$.
Attach the forests to the active root. Take the maximum sum of weights
along a root-to-leaf branch, including the active root. If there is no
forest node take just the active weight. Break ties by $|J_T|-\ell$
for a lower edge, using zero when absent. Replacing one weight on a
branch by two strictly smaller powers of three decreases the sum.

For a chosen merge used in a substitution, let $w'\in L_p$ be the
substituted word. Ask at the enlarged premise for the same requests,
copying the merged request onto both flanks. In an upper merge the active
weight decreases. In a lower merge the branch maximum is unchanged and
the remaining lower multiplicity decreases. Thus induction supplies a
realization at $v'$ matching the power of $w'$ as in (7).

If an upper merge has $d=0$, or the merged lower forest is empty, drop
one flank and use $(v')^{\omega+1}$. The idempotent premise preserves all
requested coordinates and the changed coordinate asks nothing. The
resulting root has $\pi$-image exactly $\pi(w')^{\omega+1}$.

In the other cases we construct a root $H$ realizing the output $g$
with the given requests and satisfying
$$
\mu(H)=p_0,\qquad\pi(H)=\pi((v')^\omega).
\tag{8}
$$
Deleting the right flank at $v'$ gives $L$ with $Lg=g$. Hence $v'H$
realizes $g$ and has $\pi$-image $\pi(w')^{\omega+1}$. The realization at
$v'$ used for this last step is the one for the prescribed substitution
word. The comparisons below may use other words of $L_p$.

## 7. Constructing the merge roots

We recall the calculation from Section 3 of Paperman VI. Put
$h=v^\omega$, $b=v^{\omega-1}$ and $q=bzh$. Then
$$
\begin{aligned}
\pi(v)^{\omega+1}=\pi(z)^{\omega+1}&\quad\Longrightarrow\quad h\leq_1q,\\
z\leq_1v&\quad\Longrightarrow\quad h\leq_2q.
\end{aligned}
\tag{9}
$$
For the first line $\pi(q)=\pi(h)$ by the power identities. For the
second, replacing $v$ by $z$ in $h=bvh$ preserves membership in the
complements of $\mathcal V_1$. In either case a marked product with $s$
markers accepting $h$ can be factored on approximations of $h^{s+3}$
with an unmarked interior copy. Fix that copy and its containing language
factor on a subsequence and pass to limits. Replacing the copy by $q$
preserves membership in that factor, and $hqh=q$.

### An upper merge with \(d>0\)

We need a realization of the doubled premise at $v$, with all the old
lower forests when present, and a realization of $(a_1,\sigma a)$ at
$z$ of depth $d-1$. We need the hypothesis of line $k$ in (9).

At $k=1$ use test 1. Inseparability yields two profinite words in the
respective language closures with the same $\pi$-image, since the base
is Boolean and contained in $\mathcal V_1$. Apply (7) at the smaller
requests. The premise decreases $N-n$ and the fresh request decreases
$d$. This gives $v,z$ with equal $(\omega+1)$-powers under $\pi$.

At $k=2$ use the map from test 3. Let its root image be $u$ in the
listed template $W$, and let $i$ there carry $(a_1,\sigma a)$. Take a
word given by test 2 for $i$ and $W_u$. Ask for active depth $d-1$.
In its single lower position ask for **one** node carrying the mapped
label $p_{\rm up}$ at $u$, of depth $d$. Attach to that node the whole
disjoint union of the old lower forests, sending their occurrences through
the maps of the corresponding copies of $T$. Keep all their original
depths. Even if parts of different copies map to the same vertex, the
requests can branch there independently. On each old branch the active
weight $3^{Nd+N-n}$ has been replaced by
$$
3^{Nd-1},\qquad 3^{Nd+N-n-1},
$$
whose sum is strictly smaller. This also covers the case of no old forests.
By induction we obtain $z\leq_1v$, with the fresh request at $z$ and
the upper premise at $v$. All lower forests start above this same $v$.
This one comparison is sufficient in (9).

Take $H=h=v^\omega$. The doubled premise persists at $b$ and $h$.
The middle chain starts with $z$ and continues with its depth $d-1$
chain, giving precisely $d$ terms of colours $a$. Multiply it termwise
between the left flank chain at $b$ and the right flank chain at $h$.
The result starts above $h$ by (9) and has colours $eaf$. At every
unchanged position use the premise at $h$. This proves (8) by (1).

### A lower merge with a nonempty forest

Number the roots of the merged forest $1,\ldots,s$. For root $j$ naming
$i$ at vertex $u$ of $T$, use the inseparability in test 4. As at level
one above, obtain two words in the language closures with equal $\pi$-image.
Apply the induction claim to obtain

* a realization at $v_j$ of the doubled premise, with the entire merged
  forest copied onto **both** flanks and all other requests unchanged,
* a realization at $z_j$ of $(m_i,m|_{T_u})$, using the depth of root
  $j$ as active depth and its forest of children as the single lower request.

The latter is a legal request on the subtree $T_u$. Every one of its
branches drops the former active weight, so its rank is smaller even if that
weight was $1$. The former request decreases the remaining lower
multiplicity. We have
$\pi(v_j)^{\omega+1}=\pi(z_j)^{\omega+1}$.

Put $h_j=v_j^\omega$ and $b_j=v_j^{\omega-1}$. At $h_j$ we can realize
the merged entry on the entire branch tree rooted at $j$. Take its left
flank realization at $b_j$, the middle realization starting at $z_j$
and its right flank realization at $h_j$. Multiply them node by node,
including their upper chains. The first comparison follows from
$h_j\leq_1 b_j z_j h_j$ by (9). All subsequent comparisons follow by
multiplication. The resulting values are those of $emf$ on this branch
tree. We also have the original doubled premise at $h_j$.

We need one root for the whole forest. Take
$$
H=h_1\cdots h_s.
$$
For the branch tree rooted at $j$ use the left flank in every earlier
factor, the merged realization in factor $j$, and the right flank in
every later factor. The values agree with the prescribed tuple since
$$
e^{j-1}(emf)f^{s-j}=emf.
$$
This is why the doubled premise asked for the entire forest on both
flanks. At unchanged positions multiply the premise realizations over
all $s$ factors. Idempotence preserves every such value. All $h_j$ have
image $p_0$, and by (1) all have the same $\pi$-image $\pi((v')^\omega)$.
This proves (8) for their product.

## 8. Products and the output

For clarity we give the last power calculation. Write
$w=w_1\cdots w_l$ according to a substitution for a tuple product giving
$t$. Use letters themselves for diagonal letters. For a merge contribution
the preceding construction gives a realization at $x_j$ with
$$
\mu(x_j)=\mu(w_j),\qquad
\pi(x_j)=\pi(w_j^{\omega+1}),\qquad
\mu(w_j)^2=\mu(w_j).
$$
The product $x=x_1\cdots x_l$ realizes the request and (1) gives
$\pi(x^\omega)=\pi(w^\omega)$. In $\pi(w^\omega x)$ replace $x_j$ by
$w_j$ from left to right. At a merge put $w=yw_j z$ and $f=w_j^\omega$.
Then
$$
w^\omega y w_j=yw_j(zyw_j)^\omega,\qquad
\pi((zyw_j)^\omega)=\pi((zyw_j f)^\omega)
$$
by (1) and the idempotence of $\mu(w_j)$. The last power absorbs
$\pi(f)$ on the right. Hence
$\pi(w^\omega y x_j)=\pi(w^\omega y w_j f)=\pi(w^\omega y w_j)$.
This proves (7), including the empty product, for which all requests
can be realized with the unit. The induction is complete.

Test 5 and (7), for every $d$, now supply chains of arbitrary length
with the proposed colours. Section 1 gives a tuple of equivalent words.
Conversely every true tuple passes some finite certificate by completeness.
Run both searches for each member of the finite set $M^r$ and project
the accepted tuples to the original monoid.

For two regular languages recognized by the original morphism with
accepting sets $F,G$, test whether the computed binary relation meets
$F\times G$. An intersection witnesses inseparability. If there is no
intersection, some finite list of tests from $\mathcal V_k$ already
distinguishes every pair of words in the two languages. Otherwise take
simultaneous limits of pairs agreeing on increasing finite lists. The
union of the Boolean atoms of such a finite list meeting the first
language is a separator.

More generally, given regular $X_1,\ldots,X_r$ with $r\ge2$, a tuple
of equivalent witnesses in their respective closures prevents a finite
Boolean-level cover of $X_1$ each member of which misses at least one
of $X_2,\ldots,X_r$. Conversely, if there is no tuple, some finite
list of tests distinguishes all such tuples by the same limit argument.
The atoms meeting $X_1$ give the required cover. Thus we also obtain
covering at both levels.

The argument here uses only one level below the upper edge. For $k=2$
the lower merges are checked directly by the given separation procedure.
The proof gives no termination argument for an additional intermediate
level.

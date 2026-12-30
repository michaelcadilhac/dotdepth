# One finite cover for generation and stable expansion

The same finite list construction works internally with fully decorated
atoms and externally with padded literals. The only forest bound is
Simon's finite factorization forest bound on the current labels together
with the finest observation. We use it on sequences where **no** gap
can enlarge a label. A greedy choice of the next strict gap reduces the
general case to these sequences by induction on ideal depth.

## Data and assertion

Work on $K=\widehat{A^*}$ with regular languages identified with their
clopen extensions. Let $V$ be a quotienting lattice of regular languages
containing the two constants and $W=\mathrm{Pol}(V)$. Write $x\le_V y$
for preservation of positive tests. We use that $W$ is a quotienting
lattice closed under marked and ordinary concatenation, and polynomial
insertion
$$
 h\le_V z\quad\Longrightarrow\quad
 h^{\omega+1}\le_W h^\omega z h^\omega .
$$
Ordinary concatenation follows by splitting off the first letter of the
right factor and using quotients, with a separate empty case.

Let $B\subseteq K\times L$ be compact atoms on a finite ordered monoid
$L$, including $(\varepsilon,1)$. Write $[B]$ for the closed product
hull with weakening in $L$. Let $R\subseteq K\times M$ contain the unit and be closed,
downward in its finite ordered labels, closed under products and admitting
cuts. Thus $(xy,m)\in R$ implies $(x,m_1),(y,m_2)\in R$ for some
$m\le m_1m_2$. Use the downset monoid $\mathcal D(M)$ with downward
setwise product and put
$$
 D(x)=\{m:\exists(z,m)\in R,\ x\le_W z\},\qquad
 \gamma(U)=\{m:\exists(z,m)\in R,\ z\in U\}.
$$
Both preserve binary products. For $\gamma$ use that the product of
clopen extensions equals the extension of the regular concatenation by
compactness and density. For $D$ transfer a cut of the lower word by
testing concatenations of positive neighbourhoods of its factors and
using compactness of the cuts of the upper word. In both cases cut in
$R$ for one inclusion and multiply for the other. Each condition
$m\in D(x)$ is closed by compact projection. Several targets work
componentwise, using a product of downset monoids and individual slots
$(a,m)$ throughout. This convention imposes no common upper word across
the targets.

Set $T=L\times\mathcal D(M)$. A record $t=(l,F)$ at $H$ is sound if
$(H,l)\in[B]$ and $F\subseteq D(H)$. Start with a sound closed,
product-closed, downward relation $Q_0\subseteq K\times T$. At each
round, for $H^2=H$, $t^2=t$, $(H,t)\in Q_n$, add at $H$ the record
$$
 t[J]=(l,F\cup FJF),\qquad
 J=\{m:\exists(z,m)\in R,\ H\le_V z\},
$$
and take the closed product hull with weakening together with $Q_n$ to
get $Q_{n+1}$. Assume the unit record is present, as in both applications.
Insertion at $H$ followed by substitution of actual $W$-uppers for
both flanks proves soundness, preserved by products and closure. Write
$g_m(t)=t[\downarrow m]$. Separate additions give the same hull since
each dominates $t$ and absorbs it on both sides, so their product
dominates each and weakening gives the union.

Let $d(t)$ be the maximum number of strict descents of principal
two-sided ideals ending at $TtT$, and $b=\max d$. Products have depth at
least that of either factor. If $G>t=t^2$ and $tG=Gt=G$, then
$d(G)>d(t)$. Otherwise $t=uGv$, so $|tT|\le |GT|$ and $GT\subseteq tT$,
giving equality. Dually $TG=Tt$. Thus $G$ is a unit in $tTt$, whereas
$G^2\ge Gt=G>t$ prevents any positive power from equalling $t$.

Start with any finite test morphism $\eta_0$ of $V$ and use the
refinements $\eta_1,\ldots,\eta_b$ below. Test morphisms include all
two-sided quotients of the selected tests and are ordered by inclusion
of true tests. For an atom or product $(x,l)$ we seek a language $U\in W$
and a certificate
$$
 x\in U,\qquad (H,t)\in Q_{d(t)},\qquad
 t=(l,F),\quad \gamma(U)\subseteq F,\qquad
 \eta_{b-d(t)}H=\eta_{b-d(t)}x.                         \tag{1}
$$

**Finite cover lemma.** Suppose the atoms have certificates (1) from
a finite list of languages. Then a finite list suffices for all nonempty
finite products of atoms, retaining their exact product label. With
$h=3|T||\operatorname{im}\eta_b|$, take all expressions of height at most
$(b+1)(h+3)$ above the atom list using the two constructors
$$
 (U,U')\mapsto UU',\qquad (U,U')\mapsto U U_p U',\qquad
 U_p=\{z:p\le\eta_b z\},\quad p^2=p .
$$
Each $U_p$ is a finite intersection of $V$-tests. For every
$(x,l)\in[B]$ some list member $U$ contains $x$ and there is
$(H,(l,F))\in Q_b$ with $\eta_0 H=\eta_0 x$ and
$D(x)\subseteq\gamma(U)\subseteq F$.

## Refinements and the gap

At stage $k<b$ use the idempotents $t$ with $d(t)=b-k-1$, idempotent
$\eta_k$-values $c$ and slots $m$ with $g_m(t)>t$. Take the compact set
$$
 X=\{H:H^2=H,\ (H,t)\in Q_{d(t)},\ \eta_k H=c\}.
$$
If some $H\in X$ satisfies $H\le_V z$ with $(z,m)\in R$, the next row
has $g_m(t)$ at a source in cell $c$. Otherwise include in $\eta_{k+1}$
a $V$-test containing $X$ and disjoint from the $m$-row of $R$. For
each $H$ intersect finitely many positive tests excluding the compact
row, then take a finite union covering $X$. Join all selected tests
and their quotients to $\eta_k$. The proof also permits any alternative
giving either that next-row witness or such a separator.

Certificates concatenate by multiplying witnesses and records, since
both rows can be raised to the product depth and both equalities
project to its coarser observation. For the gap suppose a certified
piece has idempotent record $t=(l,F)$ and fine image $p=p^2$.
There is a witness as in (1) for the enlarged record
$$
 G=t[\gamma(U_p)]
$$
at any segment of base label $l$ and fine image $p$, provided its
chosen language contains that segment and has rating within the new
coordinate. Indeed if $G=t$ retain the old witness. Otherwise put
$i=b-d(t)\ge1$. Power the old witness to $H^\omega$, retaining $t$
and its $\eta_i$-image, the projection of $p$. At $k=i-1$ this belongs
to $X$ for the projected cell. For every strict slot $m\in\gamma(U_p)$
a negative separator would hold at $H^\omega$, hence at the proposed
middle of label $m$ by the $\eta_i$ order, a contradiction. Multiply
the resulting next-row witnesses in their common idempotent $\eta_k$
cell. Their product dominates $G$, so weaken to $G$ itself. Since
$d(G)\ge d(t)+1$, the row and precision suffice. In particular for
two certified flanks with the same $(t,p)$ and an intervening segment
of label $l$ and image $p$, the language $U U_p U'$ works by
multiplicativity of $\gamma$.

## One forest bound

Consider a sequence of already certified pieces. Take ordinary products
of their pairs $(t,\eta_b x)$ in $T\times\operatorname{im}\eta_b$.
Mark an interval if it splits into three consecutive nonempty blocks
with the same idempotent product $(t,p)$ and $t[\gamma(U_p)]>t$.

On a sequence containing no marked interval, Simon's finite forest
theorem gives a tree of height at most $h$ with binary nodes and nodes
of arity at least three whose children have identical idempotent product.
Its ordinary products remain valid certificate records all the way up.
At a binary node concatenate. At a higher node take the first and last
child around $U_p$. The intervening children have product $(t,p)$,
and an enlargement would mark this interval. Thus the gap preserves
the record exactly.

Now assume all pieces have depth at least $r$. If a marked interval
exists, take one ending earliest, breaking ties by shortest length.
The prefix preceding it and both outside blocks contain no marked
interval, by the two choices. Certify these nonempty parts exactly as
above, apply the gap to the outside blocks, and prepend the preceding
prefix if present. This gives **one** piece of depth at least $r+1$
at cost at most $h+2$ in expression height. Continue on the untouched
suffix. The result is a sequence of deeper pieces and possibly a final
unmarked tail, which costs at most $h$. Apply induction to the deeper
sequence and append the tail if needed. At $r=b$ there is no strict gap.
Omitting empty parts, the total additional height is at most
$h+(b-r)(h+3)$, allowing one level after recursion for the tail.
We always restart with the new records. Propagating an enlarged record
up its old forest could destroy equality of sibling records.

Finally, for $(x,l)\in[B]$ approximate by products of atoms with labels
dominating $l$. Pass to a subsequence with fixed product label, fine
image, language and certificate record. A single witness then suffices
since its required cell is fixed. The clopen language contains the
limit, and every $W$-upper of $x$ belongs to it. Raise to $Q_b$, project
to $\eta_0$, then weaken the base to $l$. This proves the lemma.

## Internal use and exact projection

Take $Q_0$ to be the closed weakened product hull of
$(x,(l,D(x)))$ on $(x,l)\in B$. At an atom choose a $W$-neighbourhood
$U$ with $\gamma(U)=D(x)$ by intersecting finitely many positive tests
excluding each compact row whose label is missing. Take a finite subcover
at each fixed base label and fine image by compactness. The centre of
each chosen neighbourhood witnesses (1) throughout that cell, even if
the full ratings vary elsewhere in the neighbourhood. These covers
and the intermediate refinements are only needed existentially.

For fixed $(x,l)\in[B]$, the same compact $Q_b$, independent of
$\eta_0$, therefore contains $(H,(l,D(x)))$ with $\eta_0 H=\eta_0 x$
for every initial observation. Joint refinement and compactness give
one such $H$ agreeing with $x$ on **all** $V$-tests. Thus any remaining
requests invariant under agreement on $V$, and any continuous projection
determined by those tests, persist simultaneously. Arbitrary finite
observers required exactly are included in $L$ beforehand with equality
order. Soundness gives the converse inclusion for the projected demands.
In general this does not assert $H=x$.

In the notation of [the group construction](direct-groups.md),
$V_i=\mathrm{Lat}(\mathrm{co}P_{i-1}\cup C)$ for $i>1$ retains the
lower tests by complements and the group projection $\pi$ by the
Boolean group tests. At $i=1$ take $V_1=C$ and there are no lower
requests. Hence querying $Q_b$ on the remaining requests gives exact
projected domains, including the whole group image of each domain.
For pure order the same argument uses $V=\Pi_{j-1}$. Generation of
$Q_0$ and the successive rows uses the previous order with the
simultaneous additions of [exact-burst](exact-burst.md) or their
[regular trace version](direct-groups.md). The cover makes no new
algorithmic calls in this application.

## Literal use and effectiveness

Take $B$ to be the literals $w\in A\cup\{\varepsilon\}$ labelled by
$\mu w$ for a finite surjection $\mu:A^*\to M$, with equality order.
Take $R$ its full graph on $K$ and $Q_0$ the weakened diagonal
$(x,(\mu x,\{\mu x\}))$. Apply the gap argument to the unit record at
$\varepsilon$ and $p=1$. Its enlarged coordinate contains
$\gamma(U_1)=\mu(U_1)$, so $U_1$ certifies the empty atom. For $a\in A$
multiply its witness on both sides of the diagonal letter witness.
This certifies $U_1 a U_1$ by marked concatenation and the graph rating.
No singleton letter test is required. The same height bound applies
above these initial languages.

For effectivity one can replace $X$ by any compact larger domain of
sources carrying $t$ in the stated row and cell for which the comparison
is decidable and separators searchable. Indeed a positive comparison
$h\le_V z$ there suffices even for nonidempotent $h$. At $H=h^\omega$
the decomposition $H=h^{\omega-1}h h^\omega$ has both flanks carrying
$t$ by closed products. Substitute their actual $W$-uppers of labels
in $F$ and $z$ in the middle, obtaining $V$-uppers of $H$ with labels
covering $F\{m\}F$. Since $F^2=F$, the addition at $H$ dominates
$g_m(t)$ in precisely the requested cell. A negative separator on the
larger domain covers $X$.

In particular use the domain with $\pi h=1$ in the group and mixed
case, under the effective enumeration, identity-separation and finite
identity-fibre comparison hypotheses (I) of
[direct-groups](direct-groups.md). It contains every required idempotent.
The Boolean group tests force $\pi z=1$. The strict lower query (S)
there with no extra requests decides the comparison, and negative
separators are found by enumerating $V$-tests. Disjointness from the
middle fibre is regular. For containment in a candidate test refine the
cell observer by its recognizer and check absence of identity in the
traces for the finitely many excluded cells at $t$. Compact separation
ensures termination. For pure order use the corresponding lower query
of [exact-burst](exact-burst.md), with trivial group. At the first
pure-order predecessor the content test there is for the existential
comparison in an idempotent cell, where powering is allowed. Only rows
of index $d(t)<b$ are queried. No top-level generation on the graph is
needed to compute the output. Start with trivial $\eta_0$ and enumerate
the entire bounded list without checking any certificate.

Join the list and all two-sided quotients as an ordered $W$-test
morphism $q$. Set $\lambda=(\mu,q)$ onto its image $N$, write $p,d_q$
for the projections, and take
$$
 S_n=\{p(y):d_q(n)\le d_q(y)\}.
$$
These supports contain the anchors and multiply by compatibility. For
a representative of $n$, a single good list member contains every
representative of every such $y$. Its certificate gives common-source
soundness. For a directed $V$-pair $(e,y)$ for $\lambda$ with $e^2=e$,
insertion gives $d_q(e)\le d_q(e)d_q(y)d_q(e)$, hence
$S_e\{p(y)\}S_e\subseteq S_e$. For varieties with the required inverse
morphism closure this also applies to evaluation on $N$, by substituting
fixed representatives and conversely replacing each letter by its image.
For a fixed-alphabet lattice the pair is for $\lambda$.

This completes the finite construction. Completeness for this quotient
follows directly since $u\le_W v$ implies $q(u)\le q(v)$, so
$\mu v\in S_{\lambda u}$ for every arm of the same $u$. Alternatively
the general stability implication of [the original draft](../src/main-flawed.tex),
section “Stable implies complete”, uses the profinite forest of $u$
for $\lambda$. Transfer binary cuts and multiply, transfer a letter's
marked cut and use the unit triangle on its empty sides, and use that
same triangle for an empty source. At an idempotent node transfer both
cuts, apply induction to the two flanks and use the $V$-pair on the
middle in the triangle. This argument applies pointwise on the fixed
alphabet as well.

# Paperman XII · Changes to the expert note

For the author and proof reviewer.  Baseline **`paperman-xii.tex`, revision `ba2e75dd`**.  Section numbers below locate material in that revision.  This is a list of replacements and checks.  Keep the current length and density.  Reuse the existing proofs, combine repeated definitions, and leave examples and motivation for the full paper.

**Scope.** Section 4 replaces the proof in §3 of revision `7b426272` with the three inductions below.  Keep one witness per list.  The other sections retain the earlier baseline.

## 1. Conventions and normalization (§§1–2)

- Use **admissibility of the attachment rule** for the content of the attainment theorem.  State the rule and its multiplicity hypothesis once.  In subsequent proofs use “by attachment” and “by detachment”.  Use **admits attachment** for a property of a generated pair.
- Write generated pairs **labelling first**, $(s,u)$, everywhere, including the limit rule, projections, generators and finite coordinates.  Keep $[u]_i$ for the $\equiv_i$-class and $[u]_\eta$ for the preimage of $\eta(u)$ under a continuous morphism into a finite monoid.
- Use “is a factor of” throughout, including in the equal ends lemma and the proof by decomposition depth.  Prefer explicit factorizations when the elements are named.  Write $u_0=\ell p r$ for words and $x=agb$ with $a,b\in H$ for a generator $g$ in $H$.  For generated pairs, $(t,u)=(s_L,\ell)(s,v)(s_R,r)$ in $H$ entails both $t=s_L s s_R$ and $u=\ell v r$.  The word equality alone does not suffice.
- Use **a copy of $S$**.  Identify unlabelled trees up to rooted isomorphism preserving levels, edge kinds and child order.  Count copies regardless of labelling.  When permuting root children, transport their labellings.  Deleting duplicates in the reduction requires equal labellings as well.
- Preserve both normalization guarantees.  Every realization of the original tree extends by copying words to new parents, and restriction recovers a realization.  Then fix a candidate labelling in the augmented image, copy the prescribed labels, and delete identically labelled siblings bottom-up.  The candidate is realizable iff its restriction is realizable.  Restore the deleted copies in reverse order and project back to the original image.
- For each $S$ separately, $K_S=M^{V(S)}$ uses the augmented image, $N=|K_S|$ bounds reduced multiplicity and $C=N2^N$ bounds generation and the algorithm, including premises.  Other shapes may be at their bounds when attaching $S$.
- Retain the distinction between target level $k$ and lifting level $j$.  Preserve $\pi(v^{\omega+1})=\pi(z^{\omega+1})$ at $j=1$ and $z\le_{j-1}v$ at $j>1$.  The choice of separation oracle is independent of this case split.

## 2. One family of judgements (§2)

**Multiplicity and generation.** In §2 and throughout §§3–6, replace “$i$-branch” by “tree $S$ with root at level $i$”.  Within a larger tree, say “the subtree attached by an ordinary $i$-edge”.  This keeps the edge kind explicit and avoids suggesting a path.  Attach or detach a copy of $S$.

Let $D_T:\widehat{A^*}\to\mathcal P(K_T)$ be defined simultaneously for all normalized trees within the bounds, with $D_T(X)=\bigcup_{v\in X}D_T(v)$.  A detached tree keeps its root level $i$.  Use root level zero as the convention for a whole tree in the algorithm.  For generation on a singleton root block the root may equivalently be reset to zero.  Retain the explicit level convention in tree maps and ranks.

For $m\in K_S$ and $u\in\widehat{A^*}$, say that $m$ is **generated at $u$** if $m\in D_S(u)$.  When the root of $S$ has level $i\ge1$, replace “permitted at $u$” throughout by **generated above $u$** for $m\in D_S(\uparrow_i u)$, equivalently $m\in D_S(v)$ for some $v$ with $u\le_i v$.  The root of $S$ determines $i$, so omit “at level $i$” in prose and retain the index in $\uparrow_i u$.

Take the least family closed under the applicable rules.  On singleton root blocks keep the unit and diagonal letters, products, limits and merge.  For a nonsingleton root block $B$ of level $i$ with root $r$, cut its bidirected edges to obtain the $T_b$.  Use **block assembly** as the sole concluding rule in that case, identifying $K_T=\prod_{b\in B}K_{T_b}$.

$$
\frac{\forall b\in B,\quad t_b\in D_{T_b}(w_b),\quad w_b\equiv_i w_r}
     {(t_b)_{b\in B}\in D_T(w_r)}.
$$

Equivalently $D_T(v)=D_{T_r}(v)\times\prod_{b\ne r}D_{T_b}([v]_i)$.  The root uses $v$ itself.  Taking the union over $v\ge_i u$ gives exactly the existing top-block formula.  This equivalence is the check on the change of presentation.  One display suffices in the note.

In $T+nS$, assume $T$ has a singleton root block and $S$ has root level $i\ge1$ compatible with normalization.  Add $n$ distinguished copies by ordinary $i$-edges.  Use $K_{T+nS}=K_T\times K_S^n$.  Keep the primitive merge at $h^2=h$ with **idempotent** joint premise $p=(t,a,e)\in D_{T+2S}(h)$, middle $\delta\in D_S(\uparrow_i h)$ and conclusion $(t,a\delta e)\in D_{T+S}(h)$.  The product is pointwise over all vertices of $S$.

## 3. Derived rules and completeness (end of §2 and start of §3)

Use $x,y,u,w\in\widehat{A^*}$ and $c\in A\cup\{\varepsilon\}$.  State these as admissible rules.  The existing arguments should be redistributed under the statements.

**Detachment** gives both conclusions.

$$
\frac{(t,m)\in D_{T+S}(u)}
     {t\in D_T(u)\qquad m\in D_S(\uparrow_i u)}.
$$

Prove simultaneous deletion of any subtrees attached to the root by ordinary edges.  If the merged copy of $S$ is deleted, project away both flanks.  The flanks and middle are generated above $w$, so their product is generated above $w^3=w$.  Otherwise project the premise and repeat the merge.  Extract all representatives together at limits.

**Two cut-lifting lemmas.** State these consecutively before applying them to trees.  Under $xcy\le_i z$, $i\ge1$, each conclusion holds for suitable $p,q$.

$$
\begin{aligned}
\text{Ordinary cut lifting}\quad&
x\le_i p,\quad y\le_i q,\quad z=pcq.\\
\text{Cut lifting for classes}\quad&
x\le_i p,\quad y\le_i q,\quad [z]_i=[p]_i\,c\,[q]_i.
\end{aligned}
$$

Credit Almeida for ordinary lifting and retain the manuscript's reference to Almeida, Klíma and Kunc.  In the second proof maximize the total memberships in the first $n$ languages of $W_i$ over $x\le_i a$, $y\le_i b$, $acb\equiv_i z$.  Take limiting $p,q$ first.  For each $z'\equiv_i z$ lift the maximizing cuts to $z'$.  Neither side loses a membership, hence neither gains one among the first $n$.  Only the further subsequence may depend on $z'$.  Compatibility gives the other inclusion.

**Splitting.** Use $T,t$ in both statements.  The first assumes a singleton root block.  The second assumes root level $i\ge1$, with any root block.

$$
\frac{t\in D_T(xcy)}
     {t\in D_T(x)\operatorname{diag}_T(c)D_T(y)}
\qquad
\frac{t\in D_T(\uparrow_i(xcy))}
     {t\in D_T(\uparrow_i x)\operatorname{diag}_T(c)D_T(\uparrow_i y)}.
$$

For fixed-root splitting keep the induction simultaneous over deletions.  At a merge compare the cut to $w=ww$ and split only a projection of the joint premise.  For $g=(t,a\delta e)$ use $(t,a)g=g=g(t,e)$.  Nontrivial assembly cannot conclude on a singleton root block.  For lower-bound splitting lift an ordinary cut on a singleton root block or lift the common class once, split the $T_b$ and reassemble.  Multiplication gives both converse inclusions.

**Merge at an idempotent.** Keep the original factorization proof with $p=\ell f r$, $f^2=f$, and middle $r_1\delta\ell_2$.  Only the word must be idempotent in the derived rule.

$$
\frac{w^2=w\qquad (t,a,e)\in D_{T+2S}(w)\qquad\delta\in D_S(\uparrow_i w)}
     {(t,a\delta e)\in D_{T+S}(w)}.
$$

**Attachment and conditional completeness.** When $T$ has strictly fewer than $|K_S|$ copies of $S$ at the root, the remaining assertion is

$$
\frac{t\in D_T(u)\qquad m\in D_S(\uparrow_i u)}
     {(t,m)\in D_{T+S}(u)}.
$$

If admissible, this gives $\mu\circ\xi\in D_T(\xi(r))$ for every realization $\xi$ with reduced projected labelling and root $r$.  Generate the components bottom-up at the given words, assemble each root block and attach the resulting tree.  The strict threshold concerns attachment alone.  Keep this implication separate from the proof of admissibility.

## 4. Admissibility of the attachment rule (§3, revision 7b426272)

### Proof architecture

Replace the single profinite factorization lemma and the separate proof of doubling by the toolbox below and three lemmas about attachment.  Give each induction its own proof.  Lemma 1 uses decomposition depth to reduce passage to limits to idempotent insertion.  Lemma 2 uses rank to discharge insertion for a fixed tree.  Lemma 3 uses unused multiplicities to discharge the generator cases.  Invoke finite separation directly wherever needed.

### Profinite toolbox

Let $H$ be a profinite monoid.  All morphisms to finite monoids below are continuous.  Write $x=_\theta y$ for $\theta(x)=\theta(y)$.  A morphism $\theta$ refines $\eta$ if $x=_\theta y$ implies $x=_\eta y$.  Products give common refinements.

**Finite separation.** For disjoint closed subsets $X,Y$ of $H$ there is a morphism $\theta$ to a finite monoid with $\theta(X)\cap\theta(Y)=\varnothing$.  Separate each pair in $X\times Y$ by a finite coordinate and use compactness to take a finite product.

**Profinite factorization forest theorem (Simon).** Let $G\subseteq H$ be closed, $1_H\in G$, $H=\overline{G^*}$, and let $\mu:H\to M$ be a morphism to a finite monoid.  There is a decomposition depth $d:H\to\{0,\ldots,3|M|\}$ with closed sets $\{x:d(x)\le k\}$.  Depth zero implies $x\in G$.  At positive depth there are $x_1,x_2$ of strictly smaller depth with one of the following decompositions.

- **Binary.** $x=x_1x_2$.
- **Idempotent.** $x=x_1 y x_2$, where $\mu(x_1)=\mu(y)=\mu(x_2)=\mu(x)=e=e^2$ and

  $$
  y\in\overline{X^+},\qquad X=\{v\in H:d(v)<d(x),\ \mu(v)=e\}.
  $$

For each $k$ take the closure of the products of generators admitting a Simon tree of height at most $k$, and use the least such $k$ for $d$.  Apply the finite theorem over $\mu(G)$, retaining the generators at the leaves.  Compactness preserves the binary decomposition or the first child, nonempty interior and last child of an idempotent node.  The interior belongs to $\overline{X^+}$ because each of its children has smaller depth and image $e$.

**Equal ends lemma.** Let $X,F\subseteq H$ be disjoint closed sets and $y\in\overline{X^+}$.  Suppose that in every factorization $y=y_1\cdots y_k$ with $k\ge1$ and $y_j\in H$, some $y_j$ belongs to $F$.  Then

$$
y=\ell pzp r,\qquad p\in X,\quad z\in\overline{X^+},\quad pzp\in F.
$$

For a morphism $\alpha$ to a finite monoid, partition any product from $X^+$ into as few blocks as possible with equal $\alpha$-images at their ends, allowing singletons.  Repeated end images allow joining blocks, so their number is bounded by $|\alpha(H)|$.  Split blocks of length two into singletons.  By compactness the resulting bounded factorizations extend to $y$, with factors in $X$ or of the form $pzq$ with $p,q\in X$, $p=_\alpha q$ and $z\in\overline{X^+}$.  Some such $pzq$ belongs to $F$.  The choices of $(\ell,p,z,q,r)$ satisfying these conditions and $y=\ell pzq r$ form a closed set.  Common refinements and compactness give one choice for all $\alpha$, hence $p=q$.

### Setting and numerical bound

Here and below words are profinite.  Fix a tree $S$ with root at level $i\ge1$ and put $N=|K_S|$, $C=N2^N$.  Call a normalized tree $U$ eligible if its root block is a singleton, a copy of $S$ can be attached there and none is present there.  For every $1\le n\le C$ and every continuous morphism $\eta$ from $\widehat{A^*}$ into a finite monoid put

$$
D_U^\eta(u)=\{t\in D_U(u)\mid
\{t\}\times D_S(\uparrow_i u)^n\subseteq D_{U+nS}([u]_\eta)\}.
$$

Suppress $S,n$ only while fixed.  The power $D_S(\uparrow_i u)^n$ is Cartesian and entries may repeat.  Each list has one witness word common to all its entries.  The word may depend on the list.  Define $D_U^\eta$ on all words.  We always have $D_U^\eta\subseteq D_U$.

**Exact attachment.** For fixed $U,n,u$ the following are equivalent.

$$
\bigl(\forall\eta,\ D_U^\eta(u)=D_U(u)\bigr)
\quad\Longleftrightarrow\quad
D_U(u)\times D_S(\uparrow_i u)^n\subseteq D_{U+nS}(u).
$$

For the forward implication separate $u$ from the closed set of words generating any one missing joint labelling on $U+nS$.  The resulting $\eta$ contradicts the equality.  Conversely use $u$ itself.

For nonempty $F\subseteq K_S$ let $\rho(F)=\max_{F=XZY}|Z|$, with nonempty subsets of $K_S$ and setwise multiplication.  In all three lemmas the bound on $u,n$ is

$$
n\ge1,\qquad n\,2^{\rho(D_S(\uparrow_i u))}\le C. \tag{1}
$$

As $1\le\rho(F)\le N$, (1) includes every $n\le N$ and implies $2n\le C$.  It passes to factors of $u$ by splitting and $\rho(LFR)\ge\rho(F)$ for nonempty $L,R$, absorbing $L,R$ into the outside sets of a maximizing factorization.

### Lemma 1 — Reduction to idempotent insertion

Fix an eligible $U$, a word $u$ and integer $n$ satisfying (1), and a continuous morphism $\eta$ into a finite monoid.  Generators of $D_U$ are the unit, diagonal letters and actual merge outputs, each with its source word.  Assume the following.

1. **Generators.** For every $u=\ell v r$ and every generator $(s,v)$ of $D_U$, we have $s\in D_U^\eta(v)$.
2. **Products.** For all words $x,y$, $D_U^\eta(x)D_U^\eta(y)\subseteq D_U^\eta(xy)$.
3. **Idempotent insertion.** There exists a continuous morphism $\theta$ into a finite monoid refining $\eta$ such that for every $u=\ell pzp r$ with $p=_\theta z=_\theta p^2$ and every $s\in K_U$,

   $$
   \frac{s\in D_U^\eta(p)\qquad s\in D_U(pzp)}
        {s\in D_U^\eta(pzp)}.
   $$

Then $D_U^\eta(u)=D_U(u)$.

**Proof by decomposition depth.** Apply the profinite factorization forest theorem in the closed monoid $\operatorname{graph}(D_U)$ to $(s,v)\mapsto(s,\theta(v))$.  The generators form a closed set by fixing the finite merge data and taking limits of witnesses.  They generate the graph as a closed monoid by leastness, since block assembly cannot conclude on $U$.

Consider the set of failures on factors of $u$,

$$
F=\{(s,v):u=\ell v r\text{ for some }\ell,r,\quad
s\in D_U(v)\setminus D_U^\eta(v)\}.
$$

It is closed.  The factors form a closed set by compactness.  For a fixed missing list, generation of $s$ at $v$ and of each entry above $v$ are closed conditions.  Absence of the joint labelling throughout $[v]_\eta$ depends only on $\eta(v)$.  Take the finite union over labellings and lists.

If $F$ is nonempty choose an element of least depth in $F$.  Generators and products exclude depth zero and the binary case.  In the idempotent case the two outside factors have smaller depth, so every factorization of the interior $y$ must have a factor in $F$ by the product hypothesis.  Simon's closed set $X$ of smaller depth and common image is disjoint from $F$.  Equal ends gives a factor $PZP\in F$ of $y$ with $P\in X$ and $Z\in\overline{X^+}$.  The common idempotent image gives $P=(s,p)$, $Z=(s,z)$, $s^2=s$ and $p=_\theta z=_\theta p^2$.  Projecting to words gives $u=\ell pzp r$.  Thus $P\notin F$ gives $s\in D_U^\eta(p)$, whereas $PZP=(s,pzp)\in F$ gives $s\in D_U(pzp)\setminus D_U^\eta(pzp)$, contradicting insertion.  The factorization giving $PZP$ takes place in the graph before projection to words.

### Two ingredients for Lemma 2

**Approximate merge.** For every eligible $U$, $1\le n$ with $2n\le C$ and every continuous morphism $\eta$ into a finite monoid, there exists a continuous morphism $\theta$ into a finite monoid refining $\eta$ such that for all $p=_\theta z=_\theta p^2$ and all labellings,

$$
\frac{(s,a_1,e_1,\ldots,a_n,e_n)\in D_{U+2nS}(p)
\qquad \delta_j\in D_S(\uparrow_i z)\ (1\le j\le n)}
{(s,a_1\delta_1e_1,\ldots,a_n\delta_ne_n)\in D_{U+nS}([p]_\eta)}.
$$

In $\widehat{A^*}\times\widehat{A^*}$ separate $\{(w,w):w^2=w\}$ from the pairs $(p,z)$ where the displayed premises hold and the conclusion fails for some labellings.  The latter set is closed by finiteness, closedness of generation and dependence of the conclusion on $\eta(p)$.  The sets are disjoint by repeated derived merge at $w$, keeping the untouched pairs and completed entries.  For a separating morphism $\psi$ take

$$
\theta(v)=(\eta(v),\psi(v,\varepsilon),\psi(\varepsilon,v)).
$$

Then $p=_\theta z=_\theta p^2$ implies $\psi(p,z)=\psi(p^\omega,p^\omega)$, proving the inference.  This single refinement works before $p,z$ and the labellings are chosen.

**Strict rank decrease.** For every word $u$ there exists a continuous morphism $\theta$ into a finite monoid such that for every $u=\ell pzp r$ with $p=_\theta z=_\theta p^2$,

$$
D_S(\uparrow_i(pzp))\nsubseteq D_S(\uparrow_i p)
\quad\Longrightarrow\quad
\rho(D_S(\uparrow_i p))<\rho(D_S(\uparrow_i u)).
$$

Separate $u$ from the closed set $\{v:D_S(\uparrow_i v)\nsubseteq D_S(\uparrow_i u)\}$, a finite union over labellings missing above $u$.  Since $\ell p r=_\theta u$, we have $D_S(\uparrow_i(\ell p r))\subseteq D_S(\uparrow_i u)$.  Choose $D_S(\uparrow_i p)=XZY$ with $|Z|$ maximal.  Splitting and multiplication give

$$
\begin{aligned}
D_S(\uparrow_i u)
&=D_S(\uparrow_i\ell)
\bigl(D_S(\uparrow_i p)\cup D_S(\uparrow_i(pzp))\bigr)D_S(\uparrow_i r)\\
&=D_S(\uparrow_i\ell)X
\bigl(Z\cup ZY D_S(\uparrow_i z)XZ\bigr)Y D_S(\uparrow_i r).
\end{aligned}
$$

The noninclusion forces the displayed middle set to contain $Z$ strictly, proving the claim.

### Lemma 2 — Reduction to generators

Fix an eligible tree $U$.  Suppose that for every word $u$, every integer $n$ satisfying (1) at $u$, every continuous morphism $\eta$ into a finite monoid and every generator $(t,u)$ of $D_U$, we have $t\in D_U^\eta(u)$.

Then for every word $u$, every integer $n$ satisfying (1) at $u$ and every continuous morphism $\eta$ into a finite monoid,

$$
D_U^\eta(u)=D_U(u).
$$

Equivalently, for all such $u,n$ we have exact simultaneous attachment on $U$.

**Proof by induction on $\rho(D_S(\uparrow_i u))$.** Keep $U$ fixed and prove the assertion simultaneously for all words of the given rank, all lengths satisfying (1) and all $\eta$.  Apply Lemma 1.  The generator hypothesis applies because (1) passes to every factor.  For products split each list entry above $xy$ at the cut and multiply the joint witnesses for the two lists.  Together with the unit construction for $2n\le C$ this makes $D_U^\eta$ a partial relational morphism.  Neither closedness nor totality is assumed.

For insertion take a common refinement $\theta$ from approximate merge at $U,n,\eta$ and strict rank decrease at $u$.  Given $u=\ell pzp r$, $p=_\theta z=_\theta p^2$, $s\in D_U^\eta(p)$ and $s\in D_U(pzp)$, we have $[p]_\eta=[pzp]_\eta$.  If $D_S(\uparrow_i(pzp))\subseteq D_S(\uparrow_i p)$, the witnesses supplied by $s\in D_U^\eta(p)$ suffice.

Otherwise the rank at $p$ is strictly smaller and

$$
(2n)2^{\rho(D_S(\uparrow_i p))}
\le n2^{\rho(D_S(\uparrow_i u))}\le C.
$$

For any list $m_1,\ldots,m_n$ generated above $pzp$, split each $m_j=a_j\delta_j e_j$ with $a_j,e_j\in D_S(\uparrow_i p)$ and $\delta_j\in D_S(\uparrow_i z)$.  The induction hypothesis at $p$ for length $2n$ holds for **every** continuous morphism into a finite monoid.  Since $s\in D_U(p)$, the equivalence with exact attachment gives

$$
(s,a_1,e_1,\ldots,a_n,e_n)\in D_{U+2nS}(p).
$$

Approximate merge gives $(s,m_1,\ldots,m_n)\in D_{U+nS}([pzp]_\eta)$, proving insertion.  At minimum rank only the first case is possible.

### Lemma 3 — Simultaneous attachment

For every eligible tree $U$, every word $u$, every integer $n$ satisfying (1) at $u$ and every continuous morphism $\eta$ into a finite monoid,

$$
D_U^\eta(u)=D_U(u).
$$

Equivalently, for every such $U,u,n$,

$$
D_U(u)\times D_S(\uparrow_i u)^n\subseteq D_{U+nS}(u).
$$

**Proof by induction on unused multiplicities.** Sum, over the distinct shapes already present at the root of $U$, the number of copies still available under each shape's generation bound.  Apply Lemma 2.  It remains to establish exact attachment at generators for every $u,n$ satisfying (1), which supplies the hypothesis for every $\eta$.

- **Unit.** At $\varepsilon$ merge $2n$ unit flanks in pairs around the $n$ entries.  This construction works whenever $2n\le C$.
- **Letter.** Split each entry at $\varepsilon c\varepsilon$.  Use the unit construction for the two lists on either side of $\operatorname{diag}_{U+nS}(c)$ and multiply.
- **Merge.** At sum zero no merge can conclude on $U$.  Otherwise a merge into $U=T+J$ has premise tree $T+2J$ with $J\ne S$, the same root shapes and one fewer unused place.  The word and length are unchanged.  By induction attach the list exactly to the premise at the original idempotent word.  Repeat the derived merge, which needs only idempotence of the word.

**Recover the attachment rule.** For every $1\le n\le N$, (1) holds at all words, giving $D_U^\eta=D_U$ for every $\eta$.  For $T=U+rS$ with $r<N$, detach the $r$ copies, then reattach their labellings together with the new one using Lemma 3 at $n=r+1\le N$.  Restore their positions.

## 5. Checks after integration (§§4–6)

- **Finite tests.** Retain $p^2=p$ in a formal merge.  Each root duplication lowers the sum of unused multiplicities without introducing a new shape.  This supports the regular substitutions for $L_t(E)$ and finite enumeration at any fixed dependency radius.  Keep the inclusion $L_t(F)\subseteq L_t(E_{n-1})$ for a family $F$ passing on itself when the initial set covers distance $n$.  It is used again for modified tests.
- **Comparisons and maps.** Remove identically labelled repetitions among the moved subtrees.  Apply attachment one new subtree at a time at the same representative.  Keep the ordinary source of a map unrestricted by the target bounds.  Treat affected source subtrees separately even when their images coincide.  A bound on the sizes of the attached subtrees gives finitely many shapes with bounded multiplicities, preserving well-foundedness of the cost and its decrease on duplication.
- **Ordinary and arbitrary trees.** Use the actual allowances for the round bounds in §5.  In §6 the bounded search and subsequence extraction still use finiteness at each fixed size.  After deleting all subtrees attached to the root by ordinary edges of a given level, the replacement at that level is fresh.  Retain the other use of attachment to a singleton in the proof of the claim.  Restore deleted labelled copies and project back to the original image.

**Final check.** Search for stale word-first pairs, both meanings of a class, references to the old simultaneous-generation display, and uses of “attainment”.  Preserve the level preorders and the comparison in §6.  The auxiliary preorder once used on generated pairs is unnecessary.

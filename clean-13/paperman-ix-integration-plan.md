# Paperman IX · Integration plan

**Start with arbitrary comparison trees. Derive the form needed for generation. State attainment for one more subtree and prove it for all copies of its type together.**

Baseline [TeX](paperman-ix.tex) at SHA-256 `363eda09faf1eafcf827f5b2e31014ca9394674974bbad996d217699efeec9ff`, [seven-page PDF](paperman-ix.pdf). This plan incorporates the two supplied changesets and the indexed-equation argument. It leaves the manuscript unchanged.

A stronger statement belongs in this note when it simplifies a definition, an induction or the argument. General trees give the reader a simpler definition. Normalization earns its place by explaining why the proof can work with ordered levels and centred blocks. Simultaneous attainment makes the induction possible. Bounds on the history of an individual derivation add machinery without simplifying any of the three applications in §5.

## 1. From a common source to arbitrary trees (§§1–2)

Start from the three comparisons in lifting. Two pairs sharing their first image in $M$ can have different profinite sources. A tree records the common word. Its idempotence is a separate hypothesis of a merge.

Define a finite rooted tree with a level in $\{0,\ldots,k\}$ at each vertex, positive away from the root. Each edge is outward or bidirected. For a child $v$ at level $i$ with parent $p$, require respectively
$$
\rho(p)\le_i\rho(v)\qquad\text{or}\qquad \rho(p)\equiv_i\rho(v).
$$
Both directions use the child's level. An $i$-edge is shorthand for this convention. Allow arbitrary level sequences and both edge kinds anywhere. A realization $\rho$ assigns profinite words. Its projection $\mu\circ\rho$ is a labelling, and a candidate labelling is any element of $K_T=M^{V(T)}$. Compute all projections by testing candidates. One ordinary $k$-edge gives the pairs of §1.

### Normalize before prescribing a word at the root

The lemma should say that the restrictions of the new realizations to the original vertices are **exactly** the original realizations. Give the input root level zero, since its level affects no internal comparison. A detached subtree in its parent retains its inherited level.

1. **Order the levels.** For consecutive edges of levels $j>i$, move the second edge to the grandparent, retaining its kind. The ends of the first edge agree modulo $\equiv_i$, so either constraint at $i$ is preserved in both directions. The sum of depths decreases.
2. **Separate incident levels.** At each vertex take the distinct levels of that vertex and its children in increasing order. Make a chain of copies at those levels with ordinary edges between successive copies. Join the two $i$-copies for each old $i$-edge, retaining its kind. The incoming edge reaches the lowest copy. Identify the highest copy with the original vertex. Extend by copying the word. Conversely, at each positive incident level $i$ the $i$-copy agrees with the highest copy modulo $\equiv_i$, since every intervening edge has higher level. This proves restriction. The new root may differ from the old one and has no bidirected edge.
3. **Form blocks.** Each component of bidirected edges, including singletons, now has a single level. Outside the root component its unique vertex receiving the incoming ordinary edge is the centre. Replace the component by a bidirected star there. Move same-level ordinary continuations to the centre and keep higher ones at their own vertices. Equivalence within the component proves both directions.

The resulting normal form requires nondecreasing levels and these block conventions. The intermediate chains are part of the reduction only. In particular the proof may still attach or duplicate ordinary subtrees at a root.

**Prescribed labellings.** Copy each old label along its chain. Copying a realization proves sufficiency of this choice, and restriction to the highest copies recovers the old labelling. Only then remove identically labelled copies of the same ordinary subtree bottom-up, retaining one of each. Reuse a surviving realization to restore duplicates. This last reduction preserves existence for that candidate and can discard individual word assignments. It leaves at most $N=|K_S|$ ordinary copies of each ordered subtree type $S$ per parent. Allow $N^2$ during generation, including merge premises. Count only ordinary attachments. The detached subtree includes its root level and excludes its parent.

## 2. One notation for generation and attachment (§2)

Explain independence by cutting one edge. Once the actual word at its parent is fixed, the detached subtree can be realized independently subject to that comparison. Keep the common word fixed until after forming the products. The goal is to recover this independence by generation.

Use $D$ throughout. Define the least family on normalized trees with no bidirected edge at the root, with the existing unit, diagonal letters, products, limits and actual merges. Give the following conventions before displaying the merge premise. They extend **any candidate family** monotonically, so the definition by leastness is well founded.

- For $X\subseteq\widehat{A^*}$ put $D_S(X)=\bigcup_{v\in X}D_S(v)$. Write $\uparrow_i u=\{v:u\le_i v\}$ and $[v]_i=\{w:v\equiv_i w\}$.
- If a detached $S$ has a nontrivial top block at level $i$, cut its bidirected edges into $S_0$ at the centre and $S_1,\ldots,S_r$ at its neighbours. At a prescribed centre word $v$ put
$$
D_S(v)=D_{S_0}(v)\times\prod_{\ell=1}^r D_{S_\ell}([v]_i).
$$
  For a singleton block use ordinary generation directly. In $D_S(\uparrow_i u)$ one choice of $v$ determines **one class** for every neighbour. Taking a separate upward closure for each factor would lose this condition.

An actual merge at $h^2=h$ keeps the idempotent joint premise and uses $m\in D_S(\uparrow_i h)$ separately. Products and limits of diagonals stay diagonal. Ordinary multiplication of the three whole labellings would already require the middle edge. Direct attachment projected over all sources, even for one leaf, would ask for exactly the pairs of §1. The comparison one level down used later suffices for the product and need not permit direct attachment of the middle.

### State attainment for one ordinary attachment

Write $T+S$ for adding an ordinary $i$-edge to a copy of $S$ at the root of a normalized $T$ with no bidirected root edge. For $N=|K_S|$, if fewer than $N$ copies of $S$ occur there, state
$$
\boxed{D_{T+S}(u)=D_T(u)\times D_S(\uparrow_i u).}
$$
The count is visible in $T$. All other types may already be at their generation bounds. Repeated application from the bare root gives the product of the root singleton and the attached sets for input multiplicities. Apply this from the leaves upwards at the prescribed representatives to obtain exactness on reduced inputs.

## 3. Prove attainment simultaneously (§3)

For $U$ with no root copy of $S$, prove for $0\le r\le N$
$$
D_{U+rS}(u)=D_U(u)\times D_S(\uparrow_i u)^{\times r}.
$$
Deletion and membership of each detached label in $D_S(\uparrow_i u)$ give one inclusion. For $T=U+rS$ with $r<N$, applying this equality at $r+1$ and $r$ gives the one-branch statement up to coordinate order. Give this bridge once. Prove the reverse inclusion jointly without assuming the one-branch statement.

### Distinguish the two splitting identities

For $c$ a letter or $\varepsilon$, state the domain beside each equation.

- At a **prescribed root word**, for $T$ with no bidirected edge at its root,
$$
D_T(xcy)=D_T(x)\operatorname{diag}_T(c)D_T(y).
$$
- For a **detached subtree** $S$ at level $i$, including a nontrivial top block,
$$
D_S(\uparrow_i(xcy))=D_S(\uparrow_i x)\operatorname{diag}_S(c)D_S(\uparrow_i y).
$$

Keep the current proof for generation, including both absorption identities from $p^2=p$. For the second equation lift the cut along a single comparison. Credit [Almeida, Klíma and Kunc, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/1601.08237#page=7) in their polynomially closed pseudovariety setting and retain the fixed-alphabet proof. For a block maximize the total memberships of both sides in the first $n$ tests among cuts above the incoming cut at any representative. Lift to every other representative. Maximality prevents gains. Take simultaneous limits, then split each component at its own cut. This simultaneous choice is essential.

If space permits one example, use the first-letter morphism over the trivial base. The bidirected level-one pair $(a,b)$ occurs at centre $(ab)^\omega$ using neighbour $(ba)^\omega$. Splitting at the initial $a$ of the prescribed centre would force both images to start with $a$. Thus the first identity does not extend to a fixed centre of a nontrivial block.

### Let the merge introduce the equations

Keep the arbitrary-premise lemma. Before the lemma say why it is needed. Even if we generate both outside entries together with the old labelling, that tuple may fail to be idempotent. The lemma removes this restriction. Obtaining the joint tuple is the remaining problem.

Use the calculation below once, **before** the bound. Reserve $i$ for the attachment level, use $j$ for equations, and put $K=K_S$ locally. Start from $1p_j=m_j$ and require the old labelling and all $p_j$ in one generated tuple.

> After a prefix $x\in K$, only the product $xp$ matters. At an idempotent $h$, suppose the two outside factors must be taken from $F\subseteq B=D_S(\uparrow_i h)$, while the middle may use all of $B$. Given $y=xa\delta e$ with $a,e\in F$ and $\delta\in B$, keep $xp=y$ if $y\in xF$. Otherwise ask for
> $$
> xp=xa,\qquad (xa\delta)q=y
> $$
> together. Then $x(p\delta q)=y$. The first multiplier cannot reach the second target in $F$, precisely because $y\notin xF$. Thus any group in which every multiplier reaches every target in $F$ contains at most one equation from each split.

Indicate that $F$ will come from the identical ends in the limit argument. With $B$ alone there would be no reason to split. The multiplier $x$ is arbitrary and need not be realized. Omit the name “projection in a left context,” the table, and the second notation for left multiplication.

**Count indexed equations directly.** For $n$ equations $x_jp_j=y_j$ over $K$, allowing repetitions, require individual solvability $y_j\in x_j D_S(\uparrow_i u)$ and
$$
\forall I\subseteq\{1,\ldots,n\},\qquad
\bigl(\forall a,b\in I,\ y_b\in x_a D_S(\uparrow_i u)\bigr)
\ \Longrightarrow\ |I|\le N.
$$
Indices with the same target form such a group, so $n\le N^2$. For every $t\in D_U(u)$ with $S$ absent at the root, the strengthened conclusion is that a single $(t,p_1,\ldots,p_n)\in D_{U+nS}(u)$ solves all the equations. For the original $r\le N$ requests the bound is automatic. This replaces the ordered lists and forward shortcuts in both proposals.

**Keep two preservation arguments explicit.**

- At a split, projection to parent indices is therefore injective, including for repeated equations. Restore the missing prefix $a\delta$ on the source side and suffix $\delta e$ on the target side when needed. This gives every corresponding membership for the parents in $B$, since $F\subseteq B$ and $B^2\subseteq B$.
- At a cut $vcw$, fix $z_j\in x_j D_S(\uparrow_i v)$ with $y_j\in z_j\operatorname{diag}_S(c)D_S(\uparrow_i w)$. All left comparisons on one $I$ at $v'$ extend at the same $v'cw$ by the chosen target suffixes. On the right use the source prefixes and $vcw'$. Solve the two sides independently and multiply.

Keep induction on unused multiplicities. A label in $D_S(\uparrow_i z)$ can be absent at every approximant. For transfer require $D_S(\uparrow_i w)\subseteq D_S(\uparrow_i z)$ and $D_{U+rS}(w)\subseteq D_{U+rS}(z)$ throughout a sufficiently fine finite-morphism class of $z$, by extracting witnesses. In goodness require individual solvability at $v$ and the implication on $I$ separately over $D_S(\uparrow_i w)$ at every $w$ with $\alpha(w)=\alpha(v)$. One joint solution at some such $w$ suffices. Keep transfer for all lengths through $N^2$ and the two successive limits in their present order.

Eventually $\alpha(d)=\alpha(dyd)=\alpha(h)$, so the bound holds over $B=D_S(\uparrow_i h)$. If nothing splits, use goodness at $d$ in this class. A genuine split increases $n$ and gives the bound over $F=D_S(\uparrow_i d)$. Apply exact induction at $d$, transfer to $h$, then merge.

## 4. Consequences for the finite algorithm (§§4–7)

- **§4.** Keep actual generation separate from the finite tests. For $i>1$ the comparison $z\le_{i-1}h$ suffices for lifting a product, even if $h\le_i z$ fails. Keep the level-one oracle. When the higher tree at a vertex becomes a standalone comparison, reset its root to zero. After moving lower subtrees, give the attached premise root level $i-1$.
- **§5.** Write $C$ for an equivalence class to leave $D$ for generation. For $u\in C$, $D_S(\uparrow_i u)$ depends only on $C$. If $u'\le_i u$, then $\uparrow_i u\subseteq\uparrow_i u'$. Preserve individual representatives when constructing comparisons. In the sequence argument all copies at the affected level were deleted. At the centre only higher levels remain before restoring the listed subtrees. In the comparison, moved lower subtrees have had repetitions removed and the other new levels are distinct. The attainment statement applies in all three cases while preserving the generated remainder.
- **§§4 and 6.** Maps between whole trees send root to root because only the root has level zero. Every positive level is then tested at the root, giving finite replacement search and the initial rank. A detached subtree retains its positive root level and its root can map elsewhere at that level. Do not infer the whole-tree bound for such maps. In the ordinary source for the middle comparison reset the new root to zero and retag the copied premise root exactly as in §4. Retain arbitrary source multiplicities and the use of $p^2=p$ for products of premise realizations.
- **§7.** State decidability for the original arbitrary trees. Copy the candidate labels through normalization, reduce repeated identical labelled subtrees, and run the existing dependency search on the result. The equivalences in §2 give the answer for the original candidate. Enumerating all original labellings recovers all projections. One bidirected $k$-edge now expresses the Boolean query directly. Normalization inserts the auxiliary ordinary edge used internally. For full-level covering take one bidirected star. Preserve the deletion overview, $\forall r\,\exists E_0$, search, hypotheses and uniformity qualifications.

## 5. Results to keep separate

**One attachment with a prescribed allowance.** The Attainment proposal is valid if $b$ bounds every old root premise, and generation on detached subtrees remains fixed. With bounds $C_U$, the conclusion under $b+N\le C_S$ gives a new derivation using at most $b+N$ root copies of $S$. The induction must count $b-r_S(T)$ even for old merges on $S$. Repeating such a merge uses the arbitrary-premise lemma on the designated old positions. This extra quantitative result would introduce two different root restrictions and a same-type merge case. It is unnecessary for the visible-copy theorem.

**General caps.** The auditor also observed that one can replace the bound on $\lvert I\rvert$ by $q$ with $qN\le C_S$ in the indexed proof. Equal targets give $n\le qN$. Use $qN-n$ for the new type in the induction. This gives the simultaneous theorem for up to $q$ fresh copies. Taking sufficiently large bounds at each type in a given finite tree recovers the unrestricted product identity by induction. Leave this generality outside IX.

**Boundary of the product formula.** The absorbing-zero example refutes an identity at a saturated finite cap. At $\varepsilon$ over the trivial base with $\mu(a)=0$ in $\{1,0\}$, four equal level-one leaves leave no room for a fifth. Only the diagonal is generated there, though each leaf admits $0$ above $\varepsilon$. Keep this as a check on the hypothesis, outside the note.

## 6. Review and later implementation

The student and independent proof auditor rechecked the general normalization and the use of $D$ on words, sets and top blocks. Their main checks were the changed root, the distinction between restriction and duplicate removal, the shared class in a block, and the scope of the splitting and map arguments. The one-branch and simultaneous formulations remain compatible with these decisions.

For a later authorized revision, replace the initial restrictions by the normalization lemma. Fold the cut interpretation into the introduction of $D$ and use the upward-set notation throughout, including the transfer formula. Keep the merge picture if space allows. Omit the separate finite-word proof, failed-rule examples and extra oracle computation. Prioritize the normalization and the two splitting domains over illustrative material. Have the scientist and auditor check the revised proof and the student read the transitions. Compile against the existing layout and compare page and word counts. Seven pages remains the target, pending a revision and build.

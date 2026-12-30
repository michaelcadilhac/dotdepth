# Paperman XII · Changes to the expert note

For the author and proof reviewer.  Baseline **`paperman-xii.tex`, revision `ba2e75dd`**.  Section numbers below locate material in that revision.  This is a list of replacements and checks.  Keep the current length and density.  Reuse the existing proofs, combine repeated definitions, and leave examples and motivation for the full paper.

**Scope.** Preserve the proof of this revision, including its numerical hypothesis and the common witness in **Simultaneous generation**.  The proposed arrangement is **Generation**, **Derived rules and completeness**, **Admissibility of the attachment rule**.  Put finite transfer and profinite factorization together in **A profinite toolbox**, available before the last part.  These can be local headings.  Keep cross-references by statement name.

## 1. Conventions and normalization (§§1–2)

- Use **admissibility of the attachment rule** for the content of the attainment theorem.  State the rule and its multiplicity hypothesis once.  In subsequent proofs use “by attachment” and “by detachment”.  Use **admits attachment** for a property of a generated pair.
- Write generated pairs **labelling first**, $(s,u)$, everywhere, including the limit rule, projections, generators and finite coordinates.  Keep $[u]_i$ for the $\equiv_i$-class and $[u]_\eta$ for the preimage of $\eta(u)$ under a continuous morphism into a finite monoid.  Retain “permitted at $u$” as an abbreviation for $m\in D_S(\uparrow_i u)$.
- Use **a copy of $S$**.  Identify unlabelled trees up to rooted isomorphism preserving levels, edge kinds and child order.  Count copies regardless of labelling.  When permuting root children, transport their labellings.  Deleting duplicates in the reduction requires equal labellings as well.
- Preserve both normalization guarantees.  Every realization of the original tree extends by copying words to new parents, and restriction recovers a realization.  Then fix a candidate labelling in the augmented image, copy the prescribed labels, and delete identically labelled siblings bottom-up.  The candidate is realizable iff its restriction is realizable.  Restore the deleted copies in reverse order and project back to the original image.
- For each $S$ separately, $K_S=M^{V(S)}$ uses the augmented image, $N=|K_S|$ bounds reduced multiplicity and $C=N2^N$ bounds generation and the algorithm, including premises.  Other shapes may be at their bounds when attaching $S$.
- Retain the distinction between target level $k$ and lifting level $j$.  Preserve $\pi(v^{\omega+1})=\pi(z^{\omega+1})$ at $j=1$ and $z\le_{j-1}v$ at $j>1$.  The choice of separation oracle is independent of this case split.

## 2. One family of judgements (§2)

A detached subtree is a tree.  Let $D_T:\widehat{A^*}\to\mathcal P(K_T)$ be defined simultaneously for all normalized trees within the bounds, with $D_T(X)=\bigcup_{v\in X}D_T(v)$.  A detached tree keeps its root level $i$.  Use root level zero as the convention for a whole tree in the algorithm.  For generation on a singleton root block the root may equivalently be reset to zero.  Retain the explicit level convention in tree maps and ranks.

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

Prove simultaneous deletion of any root branches.  If a merged branch is deleted, project away both flanks and use closure of permission under products at $w^3=w$.  Otherwise project the premise and repeat the merge.  Extract all representatives together at limits.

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

## 4. Admissibility of the attachment rule (§3)

Keep the revised profinite factorization theorem with its multiplicative parameter $R$, closed memberships and bounded depth for a fixed finite morphism $\beta$.  State explicitly that only the two ends must have smaller depth, and the common **image** is idempotent.  Keep finite transfer before its use in the proof with chains.

### Simultaneous attachment from generators

Replace the abstract $Q_n$ formulation and its translation back to trees with the following statement.  Fix $U$ with singleton root block and $S$ of root level $i\ge1$ absent at its root.  Set

$$
H=\{(s,u)\in K_U\times\widehat{A^*}:s\in D_U(u)\},
\qquad \lambda_j(s,u)=(s,\eta_j(u)).
$$

Let $G$ consist of the unit, diagonal letters and actual merge outputs with their sources.  Retain the proof of closedness by fixing positions and finite labellings along a subsequence.  The equality $H=\overline{G^*}$ follows by stopping at every merge into $U$.  Its premises are unrestricted derivations.  Nontrivial block assembly cannot conclude on $U$.

**Lemma.** Suppose that for every $(s,u)\in G$ and every $1\le n\le C$ satisfying

$$
n2^{|Z|}\le C
\quad\text{for every setwise factorization }
D_S(\uparrow_i u)=XZY
\tag{1}
$$

into nonempty subsets of $K_S$, we have

$$
\{s\}\times D_S(\uparrow_i u)^n\subseteq D_{U+nS}(u).
\tag{2}
$$

Then the same implication holds for every $(s,u)\in H$.  Powers in (2) are Cartesian.  Repetitions are allowed.  Use $(s,u)\mapsto D_S(\uparrow_i u)$ as $R$ when applying profinite factorization.

### Quantifiers to preserve in the proof

1. **Descend on $n$ before choosing the target.** Assume (1) implies (2) for every $n<q\le C$ in place of $n$ and every pair in $H$.  Cases $n>C/2$ are vacuous.  The bound passes to factors by absorbing the surrounding sets into $X,Y$.
2. **Fix $(t,u)$ and choose $\eta_m$ there.** For every $u'\in[u]_{\eta_m}$ require $D_S(\uparrow_i u')\subseteq D_S(\uparrow_i u)$ and $D_{U+nS}(u')\subseteq D_{U+nS}(u)$.  For each factor $(s,v)$ of $(t,u)$ in $H$ seek

   $$
   \exists v'\in[v]_{\eta_m}\quad
   \{s\}\times D_S(\uparrow_i v)^n\subseteq D_{U+nS}(v').
   \tag{3}
   $$

   One $v'$ serves every list.  The phrase **admits simultaneous attachment modulo $\eta_m$** with $D_{U+nS}([v]_{\eta_m})$ on the right permits a different witness per list.  Use (3) explicitly in the proof.  The second transfer inclusion recovers (2) at the target.
3. **For each $j\ge m$**, use $\beta_j=\lambda_j$ and choose a factor failing (3) of least depth for that $j$.  Keep $\eta_m$ fixed.  Generators witness themselves.  Binary products multiply the two common witnesses after splitting each request.  In the other case retain the end $p_j$ with a witness and the middle $z_j$ from the theorem.  With $v_j$ the failing word, $D_S(\uparrow_i v_j)\nsubseteq D_S(\uparrow_i p_j)$ since the old labels and $\eta_m$-classes agree.
4. **Pass to a subsequence** with constant old label $s$ and $p_j\to w$.  Agreement at every fixed precision gives $z_j\to w$ and $w^2=w$.  At one sufficiently late index write $v,p,z$ for the word coordinates.  Transfer at $w$ gives $D_{U+2nS}(p)\subseteq D_{U+2nS}(w)$ and $D_S(\uparrow_i p)\cup D_S(\uparrow_i z)\subseteq D_S(\uparrow_i w)$.  We have $w\in[v]_{\eta_m}$.
5. **Keep the surrounding factors in the numerical argument.** With $u=\ell vr$, $F=D_S(\uparrow_i p)$ and $B=D_S(\uparrow_i w)$, retain $D_S(\uparrow_i v)\subseteq FBF$, $FBF\nsubseteq F$ and

   $$
   D_S(\uparrow_i u)
   \subseteq D_S(\uparrow_i\ell)(F\cup FBF)D_S(\uparrow_i r)
   \subseteq D_S(\uparrow_i(\ell wr))\subseteq D_S(\uparrow_i u).
   $$

   The last inclusion uses the first transfer condition at $u$.  For each $F=XZY$, the middle $Z\cup ZYBXZ$ strictly contains $Z$.  Thus (1) holds at $p$ for $2n$.  Invoke the descending hypothesis there, transfer the full tuple to $w$, and merge consecutive pairs by the derived rule.  This gives (3) at $v$.

### Application to trees

Fix $S$.  Prove (1) implies (2) for all lengths together by induction on the sum of unused multiplicities of the distinct root branches already present in $U$.  The lemma reduces this to $G$.

- At the unit use $2n$ unit flanks.  For a letter $c$, split at $\varepsilon c\varepsilon$ and use the unit construction on **both** lists.  It works whenever $2n\le C$.
- A merge on an old branch $J$ has a premise with one more copy of $J$.  The sum drops by one and (1) is unchanged.  Attach at that source, then repeat the old merge using the derived rule.

Condition (1) covers $1\le n\le N$.  If $T=U+rS$, $r<N$, detach those $r$ copies and reattach their labels with the new one at $n=r+1$.  This discharges the hypothesis of conditional completeness.

## 5. Checks after integration (§§4–6)

- **Finite tests.** Retain $p^2=p$ in a formal merge.  Each root duplication lowers the sum of unused multiplicities without introducing a new shape.  This supports the regular substitutions for $L_t(E)$ and finite enumeration at any fixed dependency radius.  Keep the inclusion $L_t(F)\subseteq L_t(E_{n-1})$ for a family $F$ passing on itself when the initial set covers distance $n$.  It is used again for modified tests.
- **Comparisons and maps.** Remove identically labelled repetitions among moved branches.  Apply attachment one fresh branch at a time at the same representative.  Keep the ordinary source of a map unrestricted by the target bounds.  Treat affected source branches separately even when their images coincide.  Bounded largest branch size gives finitely many shapes with bounded multiplicities, preserving well-foundedness of the cost and its decrease on duplication.
- **Ordinary and arbitrary trees.** Use the actual allowances for the round bounds in §5.  In §6 the bounded search and subsequence extraction still use finiteness at each fixed size.  After deleting all branches of a level, the replacement at that level is fresh.  Retain the other use of attachment to a singleton in the proof of the claim.  Restore deleted labelled copies and project back to the original image.

**Final check.** Search for stale word-first pairs, both meanings of a class, references to the old simultaneous-generation display, and uses of “attainment”.  Preserve the level preorders and the comparison in §6.  The auxiliary preorder once used on generated pairs is unnecessary.

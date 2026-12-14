# One fixed morphism and a finite tree of insertion permissions

## Conclusion

The ordinary word theorem, its recursive use, the occurrence computation and the group extension admit a common proof with one input morphism. All other finite monoids are determined from it by the shapes of the questions. A question at a word may already retain older sets when a new set of values above this word is requested. Those older sets are precisely the other outgoing edges at the root. No independent lower relation, lower monoid, starting morphisms, ordered lists of rounds or general collecting relation need be specified.

The change of substance is **deletion of one permission**. In a simultaneous least closure, deleting permission to insert into a particular idempotent set on one edge leaves every premise for that insertion available. This gives both a proof by induction for adjoining an edge and the recursive call for computing occurrences. No such claim is needed for an arbitrary intermediate round of a prescribed sequence.

This replaces the constructions used in clean-6. The proof makes no claim that arbitrary prescribed round sequences have the same meaning as the trees below. The general finite-sequence occurrence theorem would lose scope if replaced outright. All the stated separation and common-witness applications survive, including the pointwise word theorem, its ordinary round bound and the mixed group bases.

## The object and the finite data

Fix a morphism $\mu:A^*\to M$. Use $\theta=(\mu,\delta)$ with image $N$ throughout instead in the group application. As in clean-6, put $W_i=\operatorname{Pol}(V_i)$ and use the version of $V_i$ giving the correct reversal. For the purely structural assertions one can put any quotienting lattice on an edge and use its polynomial closure. Write $U=\widehat{A^*}$. The admissible sources are all of $U$ in the ordinary case and $\{h:h\equiv_{\mathcal G}\varepsilon\}$ in the group case. In either case this set is closed and contains every idempotent.

A finite rooted tree $X$ has distinguishable outgoing edges $e$ at its root. Each leads to a subtree $T_e$, carries a level $i_e$ and specifies a subset $P_e$ of the idempotent subsets of $M_{T_e}$. These are the allowed input sets for insertion on the edge. The edge is full if all are allowed. An edge with no permissions remains present. Its set still has a value.

Define, from the leaves upwards,
\[
 M_X=M\times\prod_e 2^{M_{T_e}},\qquad
 \iota_X(w)=(\mu(w),(\{\iota_{T_e}(w)\})_e).
\]
The one-vertex tree has $M_X=M$ and $\iota_X=\mu$. Use the same notation $\iota_X$ for the continuous extension. Thus all starting morphisms are determined. Permissions have no effect on the monoid or starting morphism at a fixed shape.

Write $X[u]$ for the finite set of values available at $u$. Its graph is the least closed submonoid containing the unit and the letter pairs $(a,\iota_X(a))$ and obeying the following rules, simultaneously for all outgoing edges. If $t\in X[h]$, $F=t_e\in P_e$, $h$ is admissible, $h\le_{V_{i_e}}z$ and $m\in T_e[z]$, put at $h^\omega$ the value
\[
 r_j=(t^\omega)_j\quad(j\ne e),\qquad
 r_e=G=F\cup F\{m\}F.
\]
Here $j\ne e$ includes the scalar coordinate. The children have already been defined by structural induction. Existence follows by intersection. This definition assigns meaning at every profinite word without requiring an algorithm to evaluate a fibre. At a leaf the graph is exactly the graph of $\hat\mu$. In general every scalar at $u$ is $\hat\mu(u)$.

The semantic question for a new edge of level $k$ to a tree $T$ is
\[
 D(u)=\bigcup_{u\le_{W_k}v}T[v].
\]
For $t\in X[u]$ the goal is to obtain **all of $D(u)$ at that very $u$ alongside $t$**. The statement needed throughout is the following identity. Write $Y$ for $X$ with one additional full edge $(k,T)$.
\[
 \tag{1}
 \exists F\ [(t,F)\in Y[u],\ J\subseteq F]
 \quad\Longleftrightarrow\quad
 t\in X[u]\ \text{and}\ J\subseteq D(u).
\]
Equivalently the projection is exactly $X[u]$ and the maximum set over each $t$ is $D(u)$. Taking $X,T$ both one-vertex trees gives the ordinary word theorem. Erasing the forced scalar coordinate then gives exactly the least family of the original word rules, since adding the scalar commutes with products, limits and every insertion. Taking $J=\{t'\}$ gives the comparison test used below.

## Deleting a permission

In $E=2^H$ use $d(F)=|E|-|FE|$, as in the proof of the bound in clean-6. It never decreases when a factor is multiplied on either side. A strict insertion gives $FG=GF=G$ and $d(G)>d(F)$. Indeed $GE\subseteq FE$, and equality would make left multiplication by $G$ permute $FE$ although its orbit from $F$ increases strictly at the first step and never decreases. A non-strict insertion is already the power $t^\omega$. Every insertion satisfies
\[
 \tag{2} t^\omega r=rt^\omega=r.
\]

Fix one edge $e$ and one $F\in P_e$. Let $X^-$ delete just this permission, without changing the shape. Then
\[
 \tag{3} X^-[h]\subseteq X[h],\qquad
 \{t\in X[h]:d(t_e)\le d(F)\}\subseteq X^-[h].
\]
The first inclusion is monotonicity. For the second take the union of the graph for $X^-$ with all pairs whose selected coordinate has $d>d(F)$. It is a closed submonoid. An insertion from the latter pairs keeps $d>d(F)$, even when it acts on another edge, since the selected coordinate is then powered. An insertion from $X^-$ either is allowed there, is a power already there or is a strict use of the deleted permission and passes the threshold. Hence the union is stable for $X$, proving (3) by minimality. In particular both $t$ at $h$ with $t_e=F$ and $t^\omega$ at $h^\omega$ are available in $X^-$.

Define $B_X$ canonically by the unit, the letter pairs and, for every outgoing edge $e$ and $F\in P_e$, all strict insertion outputs using premises in the corresponding $X^-$. Then $B_X$ is compact by the closed comparison conditions, compactness of the graphs and finiteness of the labels. By (3) it includes all strict generators from the final $X$. Consequently
\[
 \tag{4} X=[B_X],
\]
where brackets denote closure of finite products. Indeed $[B_X]\subseteq X$, and every insertion from $[B_X]$ belongs to $B_X$ or is already a power. This proof never evaluates $B_X$.

## Structural facts needed about a tree

For every $X$,
\[
 X[uv]=X[u]X[v],\qquad
 X[a]=X[\varepsilon]\{\iota_X(a)\}X[\varepsilon].
\]
Prove the first identity by induction on the total number of permissions at the root using (4). A strict generator at $w=h^\omega$ uses $t$ from $X^-$, hence $t^\omega\in X^-[w]$. At a cut $w=uv$, compare with $w=ww$. If $w=ux$ and $v=xw$, split $t^\omega=pq$ at $u,x$ in $X^-$ by induction and use $r=p(qr)$ by (2). In the other orientation use $r=(rp)q$. The unit and letter generators split directly. Extend to products and limits as in clean-6, Lemma on the factorization property. The two facts used there are that cuts of two factorizations can be put in order and that any given cut of a limit lifts along a subsequence. Both follow by finite-word approximation because products of prescribed recognizable neighbourhoods are recognizable. At zero permissions the graph is the starting morphism. For the second identity a sequence tending to the isolated word $a$ eventually equals $a$. In a product of generators equal to $a$ all factors except one equal $\varepsilon$, and the exceptional generator is a letter since inserted words are idempotents.

By polynomial cuts and compatibility $D(uv)=D(u)D(v)$ and the fibres $\{u:m\in D(u)\}$ are closed by compact projection. The marked cut gives
\[
 D(a)=D(\varepsilon)\{\iota_T(a)\}D(\varepsilon)
\]
since $T[\varepsilon]\subseteq D(\varepsilon)$ and both contain the unit.

For $Y$ as in (1) the projection to old coordinates lies in $X$ and the new coordinate is contained in $D(u)$. These two conditions together define a closed submonoid containing the seeds and stable under all root insertions. Old insertions project to old insertions and power the new coordinate, which preserves the bound by products and limits. New insertions project to powers and satisfy the bound by the original soundness proof. Explicitly $u=h^\omega=vh=hv$ for a limit $v$ of $h^{n!-1}$, $u\le_{V_k}vz$ and $u\le_{W_k}u(vz)u$. For idempotent $F\subseteq D(h)$ one has $F\subseteq D(u)\cap D(v)$, so $F\{m\}F=FF\{m\}F\subseteq D(u)$. This proves the forward direction of (1).

## From generators to all words

The only forest assertion needed is this. **If $(t,D(u))\in Y[u]$ for $(u,t)\in B_X$, the same holds for every $t\in X[u]$.** Neither an arbitrary lower graph nor an independently specified set of generators occurs. The fresh edge is full. The proof uses only stability on this edge.

For clarity the finite approximation and the forest step can remain separate. Fix a word $u$ and a finite morphism $\alpha$ separating $u$ from every closed fibre of $Y$ missing $u$. Enlarge the graph of $Y$ to a recognizable submonoid $Z$ stable on the fresh edge and agreeing at $u$. Here is the construction, to verify that no circular appeal to an effective description of $X$ or $T$ is involved.

* For a finite morphism and a finite family of closed sets, take a refinement such that for each refined cell one word with the original image belongs to every closed set meeting that cell. Otherwise take a convergent sequence from bad cells in successive joins with the first $n$ morphisms. Its limit lies in every set meeting infinitely many chosen cells and agrees eventually on the original image. Finiteness gives a contradiction.
* Let $b=|2^{M_T}|-1$, take $\alpha_b=\alpha$ and choose $\alpha_i$ refining $\alpha_{i+1}$ backwards by this fact for all fibres of $Y$ and the closed sets of admissible sources permitting each $m\in M_T$ on the new edge. The latter are compact projections involving $T$ and $\le_{V_k}$. Give a word the label $(t,F)$ in $Z$ if this label occurs in $Y$ somewhere in its $\alpha_{d(F)}$-cell. Multiplication holds by monotonicity of $d$ and the nesting of cells. For a strict insertion the refinement brings the premise and permission for $m$ together at a single word with the same next coarser image. Power that word and use the strict increase of $d$. Non-strict insertions follow by powers. Thus $Z$ works, recognized by $\alpha_0$. It need not be stable on the old edges.

Refine a recognizer for $Z$ once more, to $\beta$ with image $N'$, for the closed sets of idempotent words, the fibres of $B_X$ and the fibres of $D$. For each $\beta$-cell $P_x$ obtain a word $v_x$ agreeing with that cell under the coarser recognizer of $Z$, carrying every generator label from that cell and with $D(v_x)\supseteq\bigcup_{w\in P_x}D(w)$. We do not require $v_x\in P_x$. It is idempotent whenever $x$ is, since then $P_x$ meets the idempotents.

Use a factorization forest in $N'\times M_X$ on the generator pairs. At a node of old label $t$ retain a product of $\beta$-cells containing the word and a single $F$ with
\[
 D(w)\subseteq F,\qquad (t,F)\in Z[w]
\]
throughout that product. At a leaf use $D(v_x)$ and the assumption on $B_X$. Binary nodes concatenate and multiply. At a node with common idempotent pair $(x,t)$, take two disjoint intervals with the same idempotent product $F$ of bounds. The first gives $(t,F)\in Z[v_x]$. Every $m\in D(v_x)$ is permitted for insertion there since $W_k\supseteq V_k$ and the source is idempotent. Multiplying the separate insertions gives a bound containing $F\cup FD(v_x)F$ by (2), with old label $t$ throughout $P_x$. This permits replacing the intervening nonempty product of cells by $P_x$. Adjacent intervals use $FF=F$ directly.

For the length bound let $r=2^{3|2^{M_T}|}+1$. Every $r$ consecutive bounds have an idempotent subproduct by the forest theorem. Choose one in the first $r$, pair it if possible with the last disjoint subsequent interval of length at most $r$ of the same product, and continue after the last interval used. No suffix can use the same idempotent again. Thus at most $|2^{M_T}|$ steps retain at most $2r$ children and one extra cell per step, followed by fewer than $r$ children. Bounded height now yields only finitely many products of cells. By (4) pass to a subsequence of products tending to $(u,t)$ with the same label, product of cells and bound $F$. The product of cells is closed and contains $u$. Thus $D(u)\subseteq F$ and $(t,F)\in Z[u]=Y[u]$. Soundness gives equality.

## Adjoining a full edge

Prove the reverse direction of (1) by induction on the number of permissions at the root of $X$. At every stage it suffices by the forest assertion to handle $B_X$.

At $\varepsilon$ the initial new set is $\{1\}$. Inserting each $m\in D(\varepsilon)$ separately at this admissible source and multiplying gives the entire set there with old label $1$, using soundness for the reverse inclusion. At $a$ sandwich the letter generator by these pairs and use the marked-cut formula. This handles every generator when the number of old permissions is zero.

For a strict old generator $r$ at $u=h^\omega$ from $t$ at $h$, delete its input permission as in (3). Apply induction to $X^-$ with the same new edge. Monotonicity gives in $Y$
\[
 (t,D(h))\text{ at }h,\qquad (t^\omega,D(u))\text{ at }u.
\]
The old insertion can act on the first pair since only its own coordinate must be idempotent. It gives $(r,D(h)^\omega)$ at $u$. Multiply by the second pair. Equation (2) leaves $r$ unchanged. To see $D(h)^\omega D(u)=D(u)$ take $n>0$ with $D(h)^n=D(h)^\omega$ and use $u=h^nv^n$ for $v$ as in the soundness proof. Then $D(u)=D(h)^\omega D(v)^n$. This proves the assertion for the generator and completes the induction.

This argument does not identify $D(h)^\omega$ with $D(h^\omega)$. The cyclic example in clean-6 disproves that equality. A second shortcut would start an old generator at $u$ with the singleton $\{\iota_T(u)\}$ and try to recover $D(u)$ merely by multiplying with the available maximum at $u$. Even $D(u)\{\iota_T(u)\}D(u)=D(u)$ can fail. Take $W=\Sigma_1$, $T$ a leaf with the syntactic morphism of words avoiding $aa$, and $u=a^\omega$. The middle image is the absorbing zero while $(ab)^\omega$ lies above $u$ and has nonzero image. This obstructs that multiplication argument, without claiming that every different ordering of the closures fails.

## Occurrence and termination

The finite input is the tree with permissions. No word fibre is an input table. By (4) the values occurring anywhere form the finite submonoid generated by the unit, the letter values and the strict generators with witnesses. For each outgoing edge $e$, $F\in P_e$ and proposed premise $t$ with $t_e=F$, test for each $m\in M_{T_e}$ whether
\[
 \tag{5}
 \exists h,z\quad t\in X^-[h],\quad m\in T_e[z],
 \qquad h\text{ admissible},\quad h\le_{V_{i_e}}z .
\]
This is exact by (3). At level one for the trivial base the two occurrence tests are independent. At level $i>1$ for pure order, reverse the inequality. The **only** tree needed for that test is $T_e$ with one full edge of level $i-1$ to $X^-$. By (1) it suffices to find an occurring $(m,K)$ with $t\in K$. The lower side is consequently fixed by the very edge whose permission is being tested. Already on reversing twice at level at least three it can carry old permissions. Erasing this part would discard the demand $m\in T_e[z]$ at the same $z$.

For termination count permissions by level at the root. One may equivalently replace each edge by one formal entry $(i,T_e)$ per permission for the purpose of this proof alone. A call chooses one entry, deletes it to form $X^-$, and calls $X^-$, $T_e$, or $T_e$ with finitely many entries $(i-1,X^-)$ added. A tree with no root permissions needs no calls. The safety proof of clean-6 works for arbitrary selected entries. Call $(i,T)$ safe when adding any finite family of safe entries of indices below $i$ to $T$ yields termination. For trees whose root entries are safe, induct on the vector of root counts from largest index down, with a fixed bound on root indices. Deleting the selected entry decreases the vector. Adding any safe entries below $i-1$ to the deletion still decreases it compared with the original, so $(i-1,X^-)$ is safe. Safety of $(i,T_e)$ now covers the reversed call and also $T_e$ alone. Structural induction makes every entry safe. All local branching is finite.

The ordinary word bound is unchanged. With a leaf at each end of the sole full edge, iteration by rounds from the graph of $\iota_X$ reaches the least closure by $2^{|M|}-1$ rounds, since only strict insertions add generators and a pair first appearing after $n$ rounds has $d\ge n$ by the original induction. The occurrence algorithm needs no ordered round schedule. For an occurring $(s,G)$ output all $(s,F)$ with $F\subseteq G$, as justified by (1).

## Group and mixed bases

Use the fixed morphism $\theta$ throughout, with the admissible sources specified above. Compactness of the admissibility restriction enters finite approximation and (4). Idempotent sources suffice in the forest and at $\varepsilon$. The old insertion used in proving (1) keeps exactly the same source and middle word. Nothing else in the structural proof changes.

For every $X$ and label $t$ construct a regular language $K_t$ whose images under each syntactic group morphism $\sigma$ of a language of $\mathcal G$ are exactly $\{\hat\sigma(u):t\in X[u]\}$. In the automaton on $M_X$ from the unit to $t$, letters multiply by $\iota_X(a)$ and each successful strict generator from (5) supplies an $\varepsilon$-transition multiplying by $r$. Indeed its source word for the output is $h^\omega$ of group image $1$. Finite products of generators lift independently, and limits add no finite pair of label and group image, proving the equality by (4). Nonemptiness decides unrestricted occurrence. Failure of $\mathcal G$-separation of $\{\varepsilon\}$ from $K_t$ decides occurrence at an admissible word by compactness, exactly as in clean-6.

For (5) require $\delta_t\preceq\delta_m$ before powering. At level one require admissible occurrences of $t,m$ separately in $X^-,T_e$. At level $i>1$ require an admissible occurrence of $(m,K)$ with $t\in K$ in the same reversed tree as above. The inequality in $W_{i-1}$ forces agreement on $\mathcal G$, so the other word is admissible too. The comparison of the $\delta$-images now supplies precisely the additional base comparison. This uses the level-two correction even for a non-Boolean finite lattice joined to $\mathcal G$. The recursive calls and termination proof are unchanged. Project the scalar and upper images back from $\theta$ to $\mu$ as in clean-6.

## Scope of the simplification

The new primitive choices are an edge, its level and its permitted idempotents. Partial permissions are forced by (5), and the old coordinates at the first word are exactly those of $T_e$. The only additional relation introduced for the forest proof is a temporary recognizable enlargement at one fixed word, with no claim that it can be computed. Compactness proves that it exists. The finite computation uses (3), (4) and (1), in that order for the generator tests. This separates the semantic structure from its effective consequences.

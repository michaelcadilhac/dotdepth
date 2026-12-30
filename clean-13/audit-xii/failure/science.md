# Paperman XII · Failure of attachment

[Project brief](PROJECT-BRIEF.md) · [Frozen source](baseline.tex) · [Approved passage](approved-passage.tex) · [Preceding scientific record](../modular/science.md) · [Generation and derived rules](../attachment/science.md#derived-rules-and-completeness) · [Algorithms](../modular/science.md#what-is-supplied-and-what-is-computed)

## Scientific decision before editing

The [approved passage](approved-passage.tex), with “counterexamples $(U,u,n)$” in the maximum argument, proves the same simultaneous attachment lemma and one-copy theorem as lines 263–303 of the [baseline](baseline.tex). The SHA-256 of the passage before inserting the triple is `7cd39077263c0a3e70876ec6382fd853b0b7d0287fa0ab131df233f24fd85e15`. The baseline has SHA-256 `44a0c7bfc14bb79479ca4cd631336a540a41590096d4a9d0db188e13cca6aacd` and is [v2 of the preceding revision](../modular/science.md#scientific-check-of-v2).

The new lemma separates the consequences of a failure at a single tree from the numerical condition ruling out failures in the required range. One finite projection at the original word and one subsequence fixing every split triple replace the three eventual inclusions at a selected index in the [previous proof](../modular/science.md#single-induction-for-simultaneous-attachment). Maximizing the number of children for fixed root shapes is equivalent to minimizing the sum of their unused allowances. The proof still needs strict enlargement inside the product for every setwise factor. The argument below establishes both alternatives independently of simultaneous attachment and completeness.

## What attachment requires

Use the [normalization and generation conventions](../attachment/science.md#trees-and-generation) of §2. Fix a normalized tree $S$ rooted at level $i\ge1$, with any root block. For the augmented finite image $M$ put $K_S=M^{V(S)}$, $N=|K_S|$ and $C=N2^N$. Bounds apply to each shape separately at each parent. Take a normalized $U$ with singleton root block, compatible with adding $S$ by an ordinary $i$-edge and with no such copy at its root. All trees used for generation obey the bounds. For $u\in\widehat{A^*}$ and $1\le n\le C$ attachment means the exact equality

$$
D_{U+nS}(u)=D_U(u)\times D_S(\uparrow_i u)^n.
$$

Detachment gives the forward inclusion. Thus failure supplies one $s_0\in D_U(u)$ and one ordered list $a_0\in D_S(\uparrow_i u)^n$ with $(s_0,a_0)\notin D_{U+nS}(u)$. The Cartesian power allows repetitions. The joint labelling keeps the entire old labelling and every list entry at a common root word.

A setwise factor $Z$ of $D_S(\uparrow_i u)$ means $D_S(\uparrow_i u)=XZY$ for subsets of $K_S$, with setwise multiplication. All three sets are nonempty since diagonals give nonempty values. The unit of the power monoid is $\{1_{K_S}\}$. In particular the whole value is itself a factor, even if $D_S(\uparrow_i\varepsilon)$ has other elements. We use the [splitting and merge rules](../attachment/science.md#derived-rules-and-completeness). Splitting above a word works for every $S$ by lifting one common class for a nonsingleton root block. The unmarked case gives equality under products. The derived merge requires an idempotent word and allows an arbitrary generated joint premise there.

## Failure at one tree

Assume $2n\le C$ and failure at $(U,u,n)$. The tree $U+2nS$ is available. No inequality involving setwise factors is assumed yet.

**One projection.** Choose a projection $\eta$ onto sufficiently many initial word coordinates so that for $x\in[u]_\eta$,

$$
(s_0,a_0)\notin D_{U+nS}(x),\qquad D_S(\uparrow_i x)\subseteq D_S(\uparrow_i u).
$$

Otherwise take for each $j$ a profinite word matching $u$ in the first $j$ coordinates and violating one requirement. Pass to a subsequence with the same violation and, in the second case, the same excluded label in the finite $K_S$. These profinite words converge to $u$. Either violation contradicts the applicable closed graph in §2.

Use the [graph and generators](../modular/science.md#single-induction-for-simultaneous-attachment) for $U$, with $H=\{(s,x):s\in D_U(x)\}$ and $H=\overline{G^*}$. In $H$ put

$$
 F=\{(s,x)\in H:x\text{ is a factor of }u,\quad
 \{s\}\times D_S(\uparrow_i x)^n\nsubseteq D_{U+nS}([x]_\eta)\}.
$$

The pair $(s_0,u)$ belongs to $F$. For $(s_j,x_j)\to(s,x)$ in $H$ with terms in $F$, write $u=\ell_j x_j r_j$. Extract simultaneous limits of the two contexts and fix the old label and a missing list on a subsequence. This gives $u=\ell x r$. Every entry remains generated above $x$ by closedness. The joint labelling stays absent throughout $[x]_\eta$ since eventually $[x_j]_\eta=[x]_\eta$. Thus $F$ is closed.

Take $(s,x),(t,y)\in H\setminus F$. If $xy$ is a factor of $u$, both $x$ and $y$ are factors. Split each entry of an arbitrary list above $xy$ into a product of entries above $x$ and $y$. The two pairs outside $F$ give one common profinite word in $[x]_\eta$ for $s$ and the first list and one in $[y]_\eta$ for $t$ and the second list. Each word may depend on the list. Multiplication gives the desired joint labelling with $st$ in $[xy]_\eta$. In the other case the product lies outside $F$ by definition. This proves product closure of $H\setminus F$.

### A generator belongs to the failure set

The unit on $U+2nS$ at $\varepsilon$ gives $2n$ unit flanks. Merge the pairs successively around the requested entries generated above $\varepsilon$. Each derived merge keeps earlier results and pending pairs. At a letter $c$, marked splitting at $\varepsilon c\varepsilon$ gives two lists above $\varepsilon$ on either side of the diagonal on $S$. The unit constructions on both sides of the diagonal on $U+nS$ give the requested list with the diagonal on $U$ at $c$. These generators meet every request at their own words.

Consequently a generator in $F$ comes from a primitive merge into $U=T+J$ at a factor $p=p^2$ of $u$. Its premise $T+2J$ already obeys the bound on $J$. Since $J\ne S$, the tree $T+2J+nS$ is also legal. If attachment of $n$ copies to $T+2J$ succeeded at $p$, adjoin the missing list to that very premise and repeat the merge with its original middle. The derived rule applies since $p^2=p$, even if adjoining entries destroys idempotence of the premise labelling. Transporting the root positions gives the missing joint labelling at $p\in[p]_\eta$. This contradiction proves failure at $(T+2J,p,n)$.

### The failure set misses the generators

Apply [Repeated ends](../modular/science.md#the-extracted-repeated-factors) in $H$. The two sequences converge to one idempotent $(s,h)$. Their finite labelling coordinates eventually equal $s=s^2$. Hence, using $s^3=s$ and $h^3=h$ and discarding initial terms,

$$
(s,p_j)\in H\setminus F,\quad (s,p_jz_jp_j)\in F,\quad
p_j,z_j\to h=h^2,\quad [p_j]_\eta=[p_jz_jp_j]_\eta=[h]_\eta .
$$

For each $j$ split a missing list above $p_jz_jp_j$ into $n$ triples of labels over $p_j,z_j,p_j$ in that order. The finite set $K_S^{3n}$ lets us fix all triples $(e_d,m_d,e'_d)_{1\le d\le n}$ on one subsequence. The list $(e_dm_de'_d)_d$ is now fixed and missing with $s$ throughout $[h]_\eta$. If its $2n$ flanks were jointly generated with $s$ at every retained $p_j$, closedness would give

$$
(s,e_1,e'_1,\ldots,e_n,e'_n)\in D_{U+2nS}(h),\qquad
m_d\in D_S(\uparrow_i h)\quad(1\le d\le n).
$$

The second assertion follows by passing to the limit from $z_j$. Successive derived merges at $h$ give exactly the missing joint labelling in $[h]_\eta$. Consequently at some retained $p=p_j$ the joint premise fails. The old label belongs to $D_U(p)$ and every flank is generated above $p$, so attachment fails at $(U,p,2n)$. The argument uses neither idempotence of $p$ nor a factorization of $u$ through $h$.

Keep this index. Write $z=z_j$ and $u=\ell pzpr$. Then $p$ is a factor of $u$. Some entry of the missing list lies outside $D_S(\uparrow_i p)$, since otherwise $(s,p)\notin F$ gives the whole list with $s$ in $[p]_\eta=[pzp]_\eta$. Also $\ell pr\in[u]_\eta$ by multiplicativity of $\eta$. The second requirement on $\eta$ gives $D_S(\uparrow_i(\ell pr))\subseteq D_S(\uparrow_i u)$. For **every** decomposition $D_S(\uparrow_i p)=XZY$, splitting yields

$$
\begin{aligned}
D_S(\uparrow_i u)
 &=D_S(\uparrow_i\ell)\bigl(D_S(\uparrow_i p)\cup D_S(\uparrow_i(pzp))\bigr)D_S(\uparrow_i r)\\
 &=D_S(\uparrow_i\ell)X\bigl(Z\cup ZY D_S(\uparrow_i z)XZ\bigr)Y D_S(\uparrow_i r).
\end{aligned}
$$

If the union in the second line were $Z$, multiplying by $X,Y$ would give $D_S(\uparrow_i(pzp))\subseteq XZY$, contrary to the excluded entry. The enlarged middle is a setwise factor of $D_S(\uparrow_i u)$ properly containing $Z$. The same $p$ works for every $Z$. The larger factor may depend on the decomposition. Strictness need only hold inside the product since multiplication by the outer contexts may identify different sets.

## Excluding counterexamples

Keep $S$ fixed and suppose attachment fails for a triple $(U,u,n)$ satisfying $n2^{|Z|}\le C$ for every setwise factor $Z$ of $D_S(\uparrow_i u)$. Taking the whole nonempty value gives $2n\le C$. Fix the set of distinct root shapes of this $U+nS$, including $S$. Among counterexamples with these shapes, vary **all** of $U,u,n$ and maximize the number of root children of $U+nS$. The root block is a singleton, so every child counts toward the allowance of its shape. The sum of the allowances for the fixed shapes is a finite upper bound.

* In the first case, write $u=\ell pr$. A decomposition $D_S(\uparrow_i p)=XZY$ gives $D_S(\uparrow_i u)=(D_S(\uparrow_i\ell)X)Z(YD_S(\uparrow_i r))$. Thus the condition at length $n$ passes to $p$. The failed triple $(T+2J,p,n)$ adds one root child of an existing shape.
* In the second case, each factor $Z$ at $p$ is properly contained in a factor $Z'$ at $u$. Hence $(2n)2^{|Z|}\le n2^{|Z'|}\le C$. The failed triple $(U,p,2n)$ adds $n$ root children of the existing shape $S$.

Either case contradicts maximality. Every $1\le n\le N$ meets the hypothesis because $|Z|\le N$. For $T=U+rS$ with $0\le r<N$, detach the old copies and reattach all their labels together with the new one at the same $u$ using $n=r+1$. Restore the positions by root permutations. This covers $r=0$ and $N=1$ and permits unrelated shapes at their bounds.

## Scientific check of the integrated source

I checked the [revised TeX](../../paperman-xii.tex) at SHA-256 `48c7b757c80c625042303792d8fc011a38ac4b350c9dc44081c90867ebd2c936` and the [unified diff](paperman-xii.diff) at SHA-256 `e53b1f07ed183855f5e9f7f8e28d54421b99fc9dfa2562d8f8b161128284ed7c`. Applying the diff to the frozen source reproduces the revised source. Regenerating it with GNU diff reproduces the diff hash. Replacing baseline lines 263–303 by the approved passage with the triple inserted gives the same 503-line file byte for byte. All 76 reference uses resolve uniquely among 45 labels.

At 263–270 the equality and the distinction between Cartesian lists and setwise factors give the hypotheses used above. Lines 273–279 use one projection for both requirements and duplicate only a shape already present. Lines 281–286 fix all triples together after the fibres agree. Lines 288–292 apply the projection to $\ell pr$ and enlarge the middle for every decomposition at the same failing $p$. Lines 295–303 maximize over $(U,u,n)$ and use the resulting bound for the prescribed old list and one more entry. The [inventory update](inventory.md) agrees with these scopes. No premise of this argument uses the completeness corollary at 212–217.

### Consequences for the computations

The [fixed data, instances and oracles](../modular/science.md#fixed-data-instances-and-oracles) and [finite constructions](../modular/science.md#finite-computations-shared-by-the-decisions) remain in force. For the fixed quotienting Boolean algebra $\mathcal V$ over finite $A$, the quotient $P$ by agreement on $\mathcal V$ has finitely many idempotents. Augment the supplied recognizing morphism with the fixed distinguishing coordinate and use its actual finite image $M$. For varying bases supply the coordinate, or supply the exact idempotent count with $\mathcal V$-separation as at line 70. Compute $N$ and $C$ for each shape from $M$ and its vertices. The failure set, projection $\eta$, missing lists, profinite factors, common limit and extremal counterexample are proof witnesses. The procedures never test attachment at a given profinite word or compute a setwise factor of its value.

* **Completeness and survival.** At 203–217, given a realization with reduced projected labelling, the one-copy result generates this labelling at the prescribed root word by attaching each ordinary child in turn and then assembling each block. At 339–347 an actual merge supplies a common representative $z$ for a comparison. The higher part is generated at $z$. The attached levels $j$ and, if used, $j-1$ are fresh. The moved lower subtrees have distinct labellings within each shape, so each addition has fewer than $N$ previous copies. Attachment generates the comparison at $z$. The unrestricted graph lemma at 256–261 still supplies spelling at 343. The induction on unused places for regular substitution at 313 is unchanged. Thus [actual merges and survival](../modular/science.md#why-the-tests-suffice) still apply. Level one asks whether $L_p(E)$ can be separated from $L_q(E)$ by the supplied class $\mathcal V$ or $\mathcal W_1$, with a negative answer required.
* **Ordinary trees.** At 403–415 the procedure computes the map threshold $r(\mathrm{id}_T)$ and tests nonemptiness after $n-1$ rounds at radius $n=r(\mathrm{id}_T)+1$. Completeness and survival give the forward direction. Soundness for the identity map gives the converse. Its recursion at 367–401 still uses all formal premises and the middle map for every affected occurrence. The new maximum in §3 has no role in this recursion.
* **Arbitrary trees.** In the [compression argument](../modular/science.md#arbitrary-trees-and-the-proof-of-termination), line 464 deletes all root subtrees at each affected level before attaching one replacement there. Line 476 attaches to a singleton. Thus every addition starts with zero copies of the shape. The resulting bound and finite family in 479–486 witness survival under the modified tests. At 489–492 the procedure tries successive finite radii, rejecting on emptiness at $E_{n-1}$ and accepting on nonemptiness at stabilization. A realizable reduced candidate is generated and survives each radius by the finite family. Eventually all its reachable members survive to stabilization. Conversely acceptance or infinite search gives arbitrarily many rounds of survival and therefore realizability by the modified map argument and traversal. This excludes infinite search without requiring the algorithm to find the compression bound, family of actual merges or modified thresholds.

Both decisions restore deleted copies, restrict to the original tree and project to the input monoid. They compute all projected realizations uniformly in $k\ge1$ for the fixed base. The [pair and star applications](../modular/science.md#applications-and-inherited-sources) at 411–415 and 495–502 still decide separation and covering for $\mathcal W_k$ and $\operatorname{Bool}(\mathcal W_k)$. The previous external dependencies and examples are unchanged.

**Verdict.** The integrated proof passes the scientific check for the expert note. A specialist can recover the suppressed steps from the stated hypotheses and earlier results. No open mathematical issue remains in the change or its dependent uses. This check covers the revised source, diff and affected arguments. It carries forward the preceding source checks for unchanged results.

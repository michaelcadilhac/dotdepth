# Paperman XII · Attachment by doubling

[Brief](PROJECT-BRIEF.md) · [Frozen source](baseline.tex) · [Proposal C](../linear-growth/comparison-c.tex) · [Previous scientific record](../linear-growth/science.md) · [Previous inventory](../linear-growth/inventory.md)

## Decision before editing

The [frozen source](baseline.tex) has SHA-256 `50f0db3482a2f321a1675d70f86e32ed9729f3f7eaf147442410ca8cf3d0a530`. I checked the argument of [C](../linear-growth/comparison-c.tex), SHA-256 `d0dac51d13f1b6cbadfbb85c80c016d754b284794805a1b9aee36ab41ec056f9`, against this source and the [prior verification](../linear-growth/science.md#scientific-check-of-the-published-revision). C proves the same Attachment theorem. The [linear proof](../linear-growth/science.md#grouping-repeated-ends) remains valid. The author chose the proof with one common cut for the whole list. Its multiplicity allowance is larger. The [earlier comparisons](../linear-growth/README.md#procedure-and-checks) describe the alternatives.

Keep the [fixed data, instances and oracles](../modular/science.md#fixed-data-instances-and-oracles). For a finite alphabet $A$ fix a quotienting Boolean algebra $\mathcal V$ of regular languages for which the quotient $P$ by agreement on $\mathcal V$ has finitely many idempotents. Put $\mathcal W_1=\operatorname{Pol}(\mathcal V)$ and $\mathcal W_{j+1}=\operatorname{Pol}(\operatorname{co}\mathcal W_j)$. Given separation for $\mathcal V$ or $\mathcal W_1$, a finite comparison tree and a morphism into a finite monoid, compute all projected realizations uniformly in the level bound $k\ge1$. This decides separation and covering for $\mathcal W_k$ and $\operatorname{Bool}(\mathcal W_k)$.

For each ordered shape $S$ with levels and edge kinds, use the augmented image $M$ to form the finite monoid $K_S=M^{V(S)}$. Put $N=|K_S|$ and $C=N2^N$ separately for each shape. The counts refer to copies attached by ordinary edges at the same parent. Reduction leaves at most $N$ copies. The allowance $C$ applies to generation, all premises and algorithmic targets, including repetitions. In every argument below, interpret the [rules of generation](../attachment/science.md#trees-and-generation) and all their derived sets with these allowances. Ordinary sources of tree maps in the soundness argument have unrestricted multiplicities. No equality of intermediate sets for the two allowances is claimed.

## Generators above a product

Let $H$ be a closed submonoid of a countable product of finite monoids. The projection $\lambda_j$ retains the first $j$ coordinates. Take $G\subseteq H$ closed with $1_H\in G$ and $H=\overline{G^*}$. Use the [profinite forest theorem and Equal ends](../modular/science.md#the-extracted-repeated-factors), items 1 and 2. Let $K$ be a finite semigroup and let $R\colon H\to\mathcal P(K)$ have nonempty values, exact multiplication $R(yz)=R(y)R(z)$ and closed graph. Fix $x\in H$. For every $a\in R(x)$ the pair $(x,a)$ is a limit of nonempty finite products of the following pairs.

1. Take $(g,b)$ for $g\in G$ a factor of $x$ in $H$ and $b\in R(g)$.
2. Take $(h,b)$ whenever there are sequences in $H$ with $p_jz_jp_j$ a factor of $x$ for every $j$, $p_j,z_j\to h=h^2$ and one fixed $b\in R(p_jz_jp_j)\setminus R(p_j)$ for every $j$.

In the second case $p_jz_jp_j\to h^3=h$, so $b\in R(h)$ by closedness. Both kinds thus lie in the graph. The generating pairs may depend on $x$. No identity in $K$ is needed.

Fix a precision $k$ for this proof. Let $B_k$ consist of all nonempty products of $(\lambda_k(v),b)$ for the two kinds of pairs $(v,b)$ just specified for $x$. Keep $x,k,B_k$ fixed. Define

$$
 F=\{y\in H:y\text{ is a factor of }x,\quad
             (\lambda_k(y),b)\notin B_k\text{ for some }b\in R(y)\}.
$$

For $y_d\in F$ tending to $y$, write $x=\ell_d y_d r_d$. Extract simultaneous limits of both contexts and fix a missing $b$ on a subsequence. Then $y$ is a factor of $x$, $b\in R(y)$ by closedness and the projection is eventually $\lambda_k(y)$, so the image is still missing. Thus $F$ is closed. For $y,z\notin F$ with $yz$ a factor of $x$, both $y,z$ are factors of $x$. Split each $b\in R(yz)$ as $cd$ with $c\in R(y)$ and $d\in R(z)$. Both projected pairs lie in $B_k$ and their product does too. If $yz$ is no factor of $x$ it already lies outside $F$. Hence $H\setminus F$ is closed under products. The first kind gives $G\cap F=\varnothing$.

Suppose $F$ is nonempty. For each $j\ge k$ choose a member of $F$ of least forest depth for $\lambda_j$. Depth zero is excluded by $G\cap F=\varnothing$. A binary decomposition is excluded by product closure of the complement. In the ternary case the two outside factors and the closed set $X$ of smaller-depth elements of the prescribed idempotent image $e$ miss $F$. The middle belongs to $\overline{X^+}$. Every factorization of the middle in $H$ must meet $F$, since otherwise the whole element would lie outside $F$. Equal ends gives $p_j\in X$ and $z_j\in\overline{X^+}$ with $p_jz_jp_j\in F$. Thus $p_j\notin F$ and $\lambda_j(p_j)=\lambda_j(z_j)=e=e^2$. The idempotent image may depend on $j$.

Use finiteness of $K$ to fix a missing $b\in R(p_jz_jp_j)$ on a subsequence. The element $p_j$ is a factor of $x$. Since its $\lambda_k$-image equals that of $p_jz_jp_j$, membership of $b$ in $R(p_j)$ would put the missing pair in $B_k$. Hence $b\notin R(p_j)$. Extract simultaneous limits of $p_j,z_j$. Each fixed coordinate eventually occurs in $\lambda_j$, where the two images agree and are idempotent. The limits are the same $h=h^2$. Reindexing supplies a pair $(h,b)$ of the second kind. Its projected pair belongs to $B_k$ and agrees with the missing pair for all large indices of this subsequence. This contradiction proves $F=\varnothing$.

In particular $(\lambda_k(x),a)\in B_k$. For each $k$ lift one of its product expressions to a product of the indicated pairs. Its second coordinate is exactly $a$ and the first agrees with $x$ in the first $k$ coordinates. These products converge to $(x,a)$. This proves the corollary with the projection argument confined to it.

## Failure of attachment

Fix a normalized shape $S$ rooted at level $i\ge1$, with any root block. Take a normalized $U$ with singleton root block where $S$ may be attached by an ordinary $i$-edge but is absent. Other shapes may be at their own bounds. For $1\le n\le C$ use $R(v)=D_S(\uparrow_i v)$ in this record and consider the map on the graph $H$ of $D_U$ given by

$$
 H=\{(s,v):s\in D_U(v)\},\qquad
 (s,v)\longmapsto R(v)^n\subseteq K_S^n .
$$

The [splitting, limit and graph arguments](../linear-growth/science.md#dependencies-before-attachment) apply with the new allowances. In particular $H$ is a closed submonoid generated under products and limits by the unit, diagonal letters and primitive merge outputs with their words. The graph lemma holds for every permitted $U$ with singleton root block. The restriction on $S$ enters only at attachment. Splitting gives $R(xy)=R(x)R(y)$, lifting a common class for all components when the root block of $S$ has several vertices. Thus the map on $H$ above is a powerset morphism with closed graph for the finite monoid $K_S^n$. The power is Cartesian with repetitions. Each prescribed list splits entry by entry and its membership passes to limits in all $n$ positions.

Suppose $2n\le C$ and attachment of $n$ copies at $u$ fails, i.e.

$$
 D_{U+nS}(u)\subsetneq D_U(u)\times R(u)^n .
$$

Detachment gives the inclusion. Choose a missing $(t,a)$ on the right. Among pairs $((s,v),b)$ in the graph of the list map, those with $(s,b)\in D_{U+nS}(v)$ are closed under products and limits by generation. By the corollary at $x=(t,u)$ one of the two kinds must contain a pair with $(s,b)\notin D_{U+nS}(v)$. In particular $b$ is a single list throughout that pair's construction.

### A generator of the graph of $D_U$

At the unit start with $2n$ unit flanks on $U+2nS$. Merge them in pairs around the prescribed entries in $R(\varepsilon)$, preserving completed and unused entries. At a letter $c$ split each entry by $\varepsilon c\varepsilon$ using marked Splitting. Multiply the two unit constructions on either side of the diagonal for $c$. In both cases the prescribed list occurs jointly with the generator at its own word.

The missing pair of this kind must therefore use a primitive merge into $U=T+J$ at an idempotent word $p$ that is a factor of $u$. Its premise on $T+2J$ is legal. Since $J\ne S$, adjoining $n$ copies of $S$ still respects every allowance. If attachment there succeeded at $p$, take the list with the premise and repeat the merge with the same middle, transporting the prescribed positions. The [derived merge](../attachment/science.md#derived-rules-and-completeness) applies even if the enlarged labelling is no longer idempotent. This contradicts the omission at $p$. Thus attachment of $n$ fails after one legal duplication in $U$.

### An idempotent limit

Write the missing pair of the second kind as $((s,h),b)$. Here $(s,b)\notin D_{U+nS}(h)$ and $h^2=h$. Denote the word coordinates of the two sequences in $H$ by $p_j,z_j$. Their finite old labellings are both $s$ eventually, and $s^2=s$. Projecting the factorizations of $(t,u)$ in $H$ to words gives

$$
 u=\ell_j p_j z_j p_j r_j,\qquad
 p_j,z_j\longrightarrow h,\qquad
 b\in R(p_jz_jp_j)^n\setminus R(p_j)^n.
$$

For every $j$ split the same list once along $p_j,z_j,p_j$. For $1\le d\le n$ this gives $b_d=e_{j,d}m_{j,d}e'_{j,d}$ with the two flanks in $R(p_j)$ and the middle in $R(z_j)$. If attachment of $2n$ succeeds at infinitely many $p_j$, keep such a subsequence and fix all triples together by finiteness. Since $s\in D_U(p_j)$ eventually, the $2n$ flanks occur jointly with $s$ at $p_j$. Closedness transfers that entire premise to $h$ and each middle to $R(h)$. Successive derived merges at $h$ preserve every other position and yield $(s,b)\in D_{U+nS}(h)$, a contradiction. Thus attachment of $2n$ fails at every sufficiently late $p_j$.

In each finite word coordinate $p_jz_jp_j$ and $p_j$ eventually agree, since their common limit is $h$. Multiplication on both sides in that coordinate gives $\ell_j p_j r_j\to u$ even for varying contexts. Eventually $R(\ell_j p_j r_j)\subseteq R(u)$, since otherwise some fixed excluded label would persist along a subsequence in the closed graph. Choose one late term satisfying this inclusion and failure for $2n$. At this term, omitting subscripts, $R(pzp)\nsubseteq R(p)$ because at least one entry of $b$ lies outside $R(p)$. Both hypotheses of [Growth under insertion](../linear-growth/science.md#growth-under-insertion) hold for the word map $R$.

For each setwise factor $Z$ with $R(p)=XZY$, Growth gives

$$
 Z'=Z\cup ZYR(z)XZ,\qquad
 Z\subsetneq Z',\qquad R(u)=(R(\ell)X)Z'(YR(r)).
$$

Indeed $XZ'Y=R(p)\cup R(pzp)$ strictly contains $XZY$. Multiplication by the two outer contexts yields $R(u)$ by the inclusion for $\ell pr$. The same failing factor $p$ works for every $Z$. There is no strictness claim about the outer products, as the [absorbing zero example](../linear-growth/science.md#growth-under-insertion) shows.

## Simultaneous attachment and completeness

For a given $S$ the sufficient condition is

$$
 n\,2^{|Z|}\le C
 \quad\text{for every setwise factor }Z\text{ of } R(u).
$$

Suppose a counterexample exists. Fix the set of shapes at the root of its $U+nS$. Vary $(U,u,n)$ subject to these shapes and the condition, choosing a counterexample with the largest number of children there. The sum of the allowances of the fixed shapes bounds the count. The full $R(u)$ is a factor, with $\{1_{K_S}\}$ on each side, and contains the diagonal. Hence $2n\le C$.

In the first case of Failure, writing $u=\ell pr$ takes every $R(p)=XZY$ to $R(u)=(R(\ell)X)Z(YR(r))$. The condition at $n$ therefore holds at $p$ with one further child in $U$. In the second case every $Z$ at $p$ has a larger $Z'$ at $u$, giving $(2n)2^{|Z|}\le n2^{|Z'|}\le C$. This counterexample has $n$ further children of shape $S$. Either case contradicts maximality while keeping precisely the fixed shapes.

All $n\le N$ satisfy the condition since $Z\subseteq K_S$. From $T=U+rS$ with $0\le r<N$, detach every old copy of $S$ and reattach its labelling together with the new one using $n=r+1$. Restore the positions. This proves the stated one-copy rule for arbitrary repetitions and other shapes at capacity. When $N=1$, $C=2$ and strict inclusion of a nonempty factor in a larger one is impossible. The unit case also covers an empty alphabet. Empty contexts work by exact multiplication even when $R(\varepsilon)$ contains more than the identity. The [conditional proof of Completeness](../attachment/science.md#derived-rules-and-completeness) now applies at every prescribed word of a reduced realization, attaching ordinary children before assembling each block.

## Consequences for computation

The [algorithmic record](../modular/science.md#what-is-supplied-and-what-is-computed) uses the same $N2^N$ allowance as C. The following checks trace the change from the [linear revision](../linear-growth/science.md#consequences-for-the-computations) through both decisions. The finite searches, languages and thresholds can change with the allowance.

**Inputs and reduction.** For the fixed base use the finite coordinate distinguishing the idempotents of $P$. For varying bases supply the coordinate, or supply the exact count with $\mathcal V$-separation for the fibre enumeration in §1. Compute $M$ by closing the augmented letter images and unit under multiplication using the finite tables. For each candidate labelling normalize and remove identically labelled ordinary copies bottom-up. Keep the data to undo these operations. The finite tree of a shape gives $|V(S)|$, hence $N=|M|^{|V(S)|}$ and $C$, also for shapes encountered later. The notation $[u]_\eta$ in §1 loses its use with removal of the finite projection in Failure. Keep $\overline L=\eta^{-1}(\eta(L))$ for regular $L$ recognized by $\eta$, which justifies the eventual membership tests in the unchanged proofs.

**Formal merges and rounds in §4.** Enumerate legal root duplications with their orders, positions, matchings, idempotent premise labels and middle labels. For finite $E$ the [regular substitution](../modular/science.md#finite-computations-shared-by-the-decisions) computes $L_t(E)$ from the finite recognizer for $t$ on letters and merge symbols. Every recursive premise has the same root shapes and decreases the sum of unused allowances by one. Including all successive legal duplications in a dependency step therefore gives a finite set, as does iteration to any fixed radius. Level one asks whether $L_p(E)$ is separable from $L_q(E)$ by the supplied class, in that order, and requires a negative answer. Higher direct comparisons test regular nonemptiness. Each round only removes formal merges.

**Actual merges and spelling.** For finite $b$ there are finitely many shapes of size at most $b$ at fixed $k$ and each has finite allowance. This gives finiteness of the family $F_b$ of actual merges with this bound on each root subtree, without needing to decide actuality. The [spelling proof](../modular/science.md#why-the-tests-suffice) uses the same decrease under duplications and the graph lemma for all singleton root blocks. It holds also for $b=\infty$. In a comparison for a level-$j$ merge at $h$, the vertex representative $z\ge_j h$ generates the higher part there and the subtree entered at its block is generated above $z$. For $j>1$, $z\equiv_{j-1}h$ permits the moved lower subtrees and the rest of the premise above $z$ at their respective levels. Attach at the fresh level $j$ and, when present, $j-1$. The moved lower shapes retain only distinct labellings. Before any addition of a shape $S$ fewer than $|K_S|$ copies are present, even if other shapes are at capacity. Thus the comparison is generated. At level one its root subtrees still fit $b$, giving the two closure witnesses for either oracle. With $b=\infty$ all direct comparisons pass and the [distance argument](../modular/science.md#finite-computations-shared-by-the-decisions) gives survival of generated queries.

**Tree maps and §5.** At fixed maximum subtree size, finitely many shapes with bounded multiplicities bound the total count in each cost. Duplicating one copy preserves the maximum size and lowers the negative count. The [rank decrease](../modular/science.md#why-the-tests-suffice) still holds. At the merge level the premise preserves the maximum source path list and lowers the target cost. Each affected middle map loses the old root term on each path there. At the level immediately below, one or two smaller terms replace that term. At lower levels only the root term decreases. Include every legal formal merge irrespective of test success, its premise map and a middle map for each affected source occurrence. Finite branching and strict decrease give the computable threshold $r(f)$, with one plus the maximum of the recursive thresholds and empty maximum zero. The common-root argument and the identity of contextual powers in $P$ depend only on the same lifting hypotheses and the augmented coordinate. On a reduced ordinary query compute $n=r(\mathrm{id}_T)+1$ with the new bounds and test $L_t(E_{n-1})\ne\varnothing$. Completeness and survival give necessity, and map soundness gives sufficiency.

**Arbitrary trees in §6.** The [modified tests and compression proof](../modular/science.md#arbitrary-trees-and-the-proof-of-termination) use bounded targets throughout. At the zero root of a higher comparison the cost inequalities bound the maximum subtree sizes. The new allowances still leave finitely many candidate replacements and finite maps to test. Include the dependencies of every candidate. Composing a middle map with a replacement preserves all source paths and weakly lowers costs, so the strict rank decrease persists. The traversals need unrestricted ordinary sources. Their individual thresholds give realizability from survival for arbitrarily many rounds.

For sequences of higher trees the bounded remainders have finitely many possibilities. At each level with an oversized subtree remove all ordinary root subtrees at that level and attach one replacement there. The other use of attachment places a single copy below a singleton. Both start with zero copies of the relevant shape. Joining roots in compression uses bidirected edges and preserves the ordinary multiplicities. Thus the uniform size bound for replacements of generated whole trees still follows. Enlarging it to cover the query gives a finite $F_b$ spelling the query and passing on itself under the modified tests.

At successive radii $n$ reject on emptiness at $E_{n-1}$, otherwise iterate to stabilization and accept on nonemptiness there. For a realizable reduced candidate the distance argument with the finite family precludes rejection at each radius. Eventually the whole reachable part of that family lies in the initial set. Dependencies of reachable members are reachable, so monotonicity preserves those members and the query to stabilization. Acceptance or an infinite search gives arbitrarily long survival and hence realizability. These implications exclude an infinite search.

**Outputs and witnesses.** Both procedures undo the deletions in reverse order, restrict to the original vertices and project off the added coordinate. The [pair and star applications and base examples](../modular/science.md#applications-and-inherited-sources) retain their hypotheses. The supplied oracle and the order of its arguments are unchanged. Neither algorithm computes generation at a profinite word, the two kinds of generators, the projected products used to prove the corollary, the set $F$, failing lists, limiting factors, setwise factors or extremal counterexamples. The general decision needs no computation of traversal thresholds, compression bounds or actual merge families. The earlier source checks for the forest bound, cut attribution and group example carry forward.

**Pre-edit status.** The proposed proof and these consequences are established at the expert-note stage. The published source and its diff still require comparison with the argument above.

## Scientific check of the reading copy

The reading copy has SHA-256 `f0d6f61ab6ad85934574a6bfaf6906476061f2300fa4ba3121cce9422469803c` and its [unified diff](reading.diff) has SHA-256 `dc004cb1d327576d97c866e37bea0838d47dd4028c9900921d9a0db46a04edb2`. Applying the diff to [the frozen source](baseline.tex) reproduced the reading copy. Regenerating the diff with the two supplied path labels gave the same diff digest. The line numbers below refer to this 501-line copy in six sections. All 77 reference uses resolve among 46 distinct labels. The external links and the text of §§4–6 are unchanged.

* **Lines 56, 106 and 203–216.** The regular-language observation still concerns a recognizing morphism on words extended to profinite words. The removed fibre notation has no uses. The per-shape allowance $C=N2^N$ governs all generation premises and algorithms. The strict threshold in Attachment and the use of at most $N$ copies in Completeness remain intact.
* **Lines 221–257.** The opening refers to the joint premise at the limiting idempotent. The forest and Equal ends remain as in the frozen proof. Corollary 3.3 requires nonempty products, so its finite semigroup needs no identity. At 249 one $b$ works at every index. At 252 the precision $k$ is arbitrary, then fixed throughout the proof with $x$. One product matching these coordinates for each $k$ gives the asserted limit. Closedness of $F$ uses the eventual value of $\lambda_k$ with the extracted contexts and fixed label. For product closure of the complement a factor $vw$ of $x$ makes both $v$ and $w$ factors of $x$, so both split images are available. At 254 least depth excludes a binary decomposition and puts both ends outside $F$. A factorization of the middle avoiding $F$ would place the entire element outside $F$. At 256 the repeated product and its end agree under $\lambda_k$, and $p_j$ itself is a factor of $x$ outside $F$. Thus $b\in R(p_j)$ would give the missing projected pair. After extraction $(h,b)$ supplies that pair for all large indices since the precision remained fixed. These deductions use only the stated forest properties, multiplication and finite coordinates.
* **Lines 259–278.** The separate Growth lemma still uses the power monoid. The graph lemma retains its scope over all singleton root blocks. Absence of $S$ enters at 274, and 278 distinguishes Cartesian lists from setwise products. Splitting applies to generation above the word for every allowed $S$.
* **Lines 280–291.** The two graphs at 284 distinguish membership of the pair $((s,v),b)$ in the list map from joint generation of $(s,b)$ at $v$. Products and limits preserve the latter, forcing a missing generator of the former. In the first case the graph factor projects to a word factor of $u$. Line 286 invokes the derived merge for the $2n$ unit flanks and again after attaching $b$ to the legal premise. In the second case the sequences at 288 have the common eventual old label $s$ by convergence in the finite label coordinate. The list $b$ has the same cut for each entry. A subsequence of successes fixes every triple together, and the proof transfers the entire joint premise before merging. Thus failure of $2n$ is eventual. At 290 the varying contexts pose no restriction since the two inner products eventually agree in each fixed coordinate. Finite labels and closedness yield the simultaneous outer inclusion at one failing term. The entry outside $D_S(\uparrow_i p_j)$ follows from the Cartesian set difference for $b$ in Corollary 3.3. This gives precisely the second hypothesis of Growth for the word map, at that same term.
* **Lines 293–302.** The counterexamples vary the tree, word and list length while retaining the set of root shapes. Nonemptiness yields $2n\le C$. The increase is one child after a duplication in $U$, and $n$ children when doubling $S$. The strict setwise enlargement in the latter case gives $|Z|+1\le |Z'|$ in the [calculation above](#simultaneous-attachment-and-completeness). The bound for $n\le N$ and the restoration at $r+1$ follow without any restriction on the other shapes.
* **Lines 304–500.** I checked the [computational dependencies](#consequences-for-computation) at the new allowance. At 306–352 the target bounds, legal duplications, substitution, comparison attachments and graph lemma give the same spelling and survival implications. At 365–406 the rank still decreases for each recursive call and the ordinary decision computes its radius with the augmented bounds. At 436–447 the finite replacement search and composite maps retain their bounds and direction. At 462 and 474 the two attachments used in compression start with the level vacant or the tree a singleton. At 481–490 the finite family still suffices for stabilization, and the final pairs and stars use the projected answer.

The [inventory](inventory.md) matches the definitions and their uses. The three factors $p_j,z_j,p_j$ give one common factorization with two cut positions for the entire list. Both procedures use the same oracle interface as before. The larger search may change the languages queried and the number of calls.

**Verdict.** This revision passes the scientific check at the expert-note stage. The abbreviated arguments leave only the deductions justified above for a specialist. No mathematical issue remains open in the changes or their downstream uses. This check covers the source and diff identified here and inherits the earlier verification of unchanged external results.

## Final verification after reflow

The [final source](../../paperman-xii.tex) has SHA-256 `41aad033ce9a27ebd2160ab1dd7beaaad2739a05bf526e3efda99c31e20aec3d`. Its [unified diff](paperman-xii.diff) has SHA-256 `e0027a8a3b9da3b08de00e1686529ce8da2a0e1e8b789a1b1fa719ef525c89f2`. I applied both recorded diffs separately to [the frozen source](baseline.tex) and compared each result byte for byte with its respective source. Regenerating each diff reproduced it exactly.

The final source adds only the two pairs of `samepage` lines at 203 and 211, 261 and 269. Removing those four lines reproduces the [reading copy](reading.diff) exactly. In the [PDF](../../paperman-xii.pdf) Theorem 2.12 and its rule appear together on page 4, and Lemma 3.4 and its proof appear together on page 5. The 505-line source retains the six sections and all 77 references resolve among 46 distinct labels. The [inventory](inventory.md) identifies the final source and records the reflow. The scientific verdict on the reading copy carries over to this version, including both algorithms and all affected dependencies.

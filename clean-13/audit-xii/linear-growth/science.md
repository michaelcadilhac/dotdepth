# Paperman XII · Linear multiplicities and growth under insertion

[Brief](PROJECT-BRIEF.md) · [Frozen source](baseline.tex) · [Previous verification](../failure/science.md) · [Generation and derived rules](../attachment/science.md#derived-rules-and-completeness) · [Algorithms](../modular/science.md#what-is-supplied-and-what-is-computed)

## Scope and decision before editing

The [baseline](baseline.tex) has SHA-256 `48c7b757c80c625042303792d8fc011a38ac4b350c9dc44081c90867ebd2c936`. It is the source verified in [Failure of attachment](../failure/science.md#scientific-check-of-the-integrated-source). The approved grouped proposal has SHA-256 `3ff9d71b7caef11961e87d29cc5c1d4218ffcfe606f7d7c976adef5a2fa2c630`. The proofs below include the separate lemma requested after that proposal. They justify its insertion between Repeated ends and Generators of the graph, and the new bound in §§2–3. The intended stage is an expert note.

Keep the [fixed base, input, oracle and output conventions](../modular/science.md#fixed-data-instances-and-oracles). Given a comparison tree and a morphism into a finite monoid, compute all projected labellings of realizations, uniformly in the level bound $k\ge1$ for the fixed quotienting Boolean algebra $\mathcal V$ over finite $A$. The quotient by agreement on $\mathcal V$ has finitely many idempotents. Supply separation for $\mathcal V$ or $\mathcal W_1=\operatorname{Pol}(\mathcal V)$. The pair and star applications decide separation and covering for $\mathcal W_k$ and $\operatorname{Bool}(\mathcal W_k)$, with $\mathcal W_{j+1}=\operatorname{Pol}(\operatorname{co}\mathcal W_j)$.

Use $M$ for the augmented image. For each normalized shape $S$ rooted at level $i\ge1$ put $K_S=M^{V(S)}$, $N=|K_S|$ and $C=2N$. Count copies attached by ordinary edges at one parent, regardless of their labels. Reduced candidates still have at most $N$ such copies. Use $C$ throughout generation and computation, including every premise. This supersedes $N2^N$ and the doubling argument in the previous record. Interpret all generated sets and subsequent constructions with the new bounds. The proof establishes the same output specification without identifying intermediate results for different bounds. It gives no optimality or running time claim.

## Dependencies before attachment

The [generation rules](../attachment/science.md#trees-and-generation) use only trees within the bounds. Unit, letters, products and limits use the same tree. Block assembly joins components by bidirected edges and changes no count of ordinary children. Permuting children at the root of the whole tree or compatibly resetting the level of a singleton root block preserves its counts and its set of ordinary child shapes. Detachment deletes copies. If the result of a merge is deleted, delete both flanks. Otherwise repeat the merge on the projected premise, which is still legal. Finite labels and simultaneous limits of the representatives give the closed graphs in Lemma 2.6, including that of $x\mapsto D_S(\uparrow_i x)$.

For clarity this record writes $R(x)=D_S(\uparrow_i x)$ for the application of the abstract lemma. Splitting gives $R(xy)=R(x)R(y)$ for any $S$, including a nonsingleton root block. In the latter case lift the cut to the common class once. Every component representative then has a cut with the same two side classes. Split each component and assemble the two sides separately. For singleton blocks the comparison of two cuts in the [proof of splitting](../attachment/science.md#derived-rules-and-completeness) uses words realizing the two regular products fixing the marks and the first $j$ coordinates of the pieces. Their intersection has the profinite word in its closure by a common finite recognizer. Fix the order of cuts on a subsequence and extract the intervening factors together. At a limit, each fixed regular cut condition holds eventually, so take successively finer such conditions along a subsequence. The projected merge case of splitting retains one flank and appends or prepends the intact output by the absorption identities for the idempotent premise. This uses no larger tree. The case of a marked cut gives the two end factors and the diagonal used at a letter below.

The derived merge at $h=h^2$ in Lemma 2.11 applies to **any** generated joint premise at $h$. Split the premise into sufficiently many factors at $h$, find equal nonempty prefix labels before the end, and power the intervening block to obtain a decomposition $\ell f r$ of the same premise with $f^2=f$. Merge $f$ around $r_1m\ell_2$ and multiply by the outside factors with the unused flank deleted in each. The requested entry is $\ell_1 f_1 r_1m\ell_2 f_2r_2$ and every other entry is restored. All operations use the original premise or its projections. The two flanks themselves need no idempotence.

For any $U$ with singleton root block the [graph argument](../modular/science.md#single-induction-for-simultaneous-attachment) applies with the new bounds. In the closed monoid $H=\{(s,x):s\in D_U(x)\}$ take the unit, diagonal letters and all legal primitive merge outputs paired with their words as $G$. A sequence of generators has a subsequence of fixed kind, positions and finite data. For a merge, simultaneous limits preserve idempotence, the joint premise and the middle above the same word. Thus $G$ is closed. Replacing the family at $U$ by $\overline{G^*}$ preserves all applicable rules by inclusion of every merge output and the absence of a block assembly into $U$. Leastness gives $H=\overline{G^*}$. This holds for every such $U$ in the spelling argument. Only when testing attachment do we require the absence of $S$ at the root.

## Grouping repeated ends

Use the [forest and equal ends arguments](../modular/science.md#the-extracted-repeated-factors). Here $H$ is any closed submonoid of a countable product of finite monoids, $G$ is closed, $1_H\in G$, $H=\overline{G^*}$, and $F$ is nonempty, closed, disjoint from $G$ with multiplicatively closed complement. For each fixed $n\ge1$ obtain sequences with

$$
\mathbf p_j=\mathbf a_{j,1}\cdots\mathbf a_{j,n},\qquad
\mathbf a_{j,k}\notin F,\qquad \mathbf p_j\mathbf z_j\mathbf p_j\in F,\qquad
\mathbf a_{j,k},\mathbf z_j\longrightarrow\mathbf h=\mathbf h^2
\quad(1\le k\le n).
$$

For the projection $\lambda_j$ onto the first $j$ coordinates take $x\in F$ of least forest depth. Depth zero and a binary decomposition are impossible by the assumptions on $G$ and $H\setminus F$. Thus $x=x_1yx_2$ with both ends outside $F$, so $y\in F$. Every factorization of $y$ contains a factor in $F$. The forest gives $y\in\overline{X^+}$ with $X$ closed, of smaller depth and constant idempotent $\lambda_j$-image $e$. By minimality $X$ misses $F$.

Each bounded union of positive powers of $X$ is closed by extracting the factors simultaneously at fixed length, and misses $F$ by product closure of its complement. Thus the lengths of products over $X$ approaching $y$ tend to infinity. Group every product of length at least $n$ into blocks of length $n$, adding the remainder to the last. For $Y=\bigcup_{d=n}^{2n-1}X^d$ we have $y\in\overline{Y^+}$. Apply Equal ends to this same $y$ with $Y,F$. It gives $\mathbf p_j\in Y$, $\mathbf z_j\in\overline{Y^+}$ with $\mathbf p_j\mathbf z_j\mathbf p_j\in F$. Split $\mathbf p_j$ into $n$ nonempty products over $X$. Each avoids $F$, as does their product, and each has $\lambda_j$-image $e$, as does $\mathbf z_j$. Extract the $n+1$ limits together as $j$ grows. Each fixed coordinate eventually belongs to the projection, so the limits agree and are idempotent. Reindex this subsequence. The limit need not avoid $F$.

## Growth under insertion

For monoids $H,K$, let $R\colon H\to\mathcal P(K)$ be a powerset morphism as defined in §2. A setwise factor of $B\subseteq K$ is a subset $Z$ with $B=XZY$ for some $X,Y\subseteq K$. Use this convention by the first occurrence in the lemma. For $\ell,p,z,r\in H$ suppose

$$
R(\ell pr)\subseteq R(\ell pzpr),\qquad R(pzp)\nsubseteq R(p).
$$

For any $R(p)=XZY$ put $Z'=Z\cup ZYR(z)XZ$. Then

$$
XZ'Y=R(p)\cup R(pzp)\supsetneq XZY,\qquad
R(\ell)XZ'YR(r)=R(\ell pr)\cup R(\ell pzpr)=R(\ell pzpr).
$$

Thus $Z\subsetneq Z'$ and $Z'$ is a setwise factor of $R(\ell pzpr)$. The enlargement can depend on the chosen decomposition. The proof uses only multiplication, distributivity over union and the two assumptions. No finiteness, continuity, idempotence or equality $R(1_H)=\{1_K\}$ is needed. Strict growth after multiplication by the outer contexts would be false. For example, take the singleton map $R(x)=\{x\}$ on the monoid $\{0,1\}$ with absorbing zero, $p=r=1$ and $\ell=z=0$. The assumptions hold and both outer products are $\{0\}$.

## Failure at one factor

Fix $S$ as above and $U$ with singleton root block allowing an ordinary $i$-edge to $S$ but having no such root child. Other shapes may be at their respective bounds. Attachment of $n$ copies at $u$ means

$$
D_{U+nS}(u)=D_U(u)\times R(u)^n.
$$

Here $R(u)^n$ is Cartesian, so repetitions and prescribed positions are allowed. Detachment gives the forward inclusion. Suppose equality fails and $n+1\le C$. We obtain a factor $v$ of $u$ at which either attachment of $n$ fails after one legal duplication in $U$, or attachment of $n+1$ to $U$ fails and every setwise factor of $R(v)$ is properly contained in one of $R(u)$.

### The finite projection and the generators

Take one projection $\eta$ onto sufficiently many initial word coordinates so that throughout $[u]_\eta$

$$
D_{U+nS}(x)\subseteq D_{U+nS}(u),\qquad R(x)\subseteq R(u).
$$

Otherwise take violations matching ever longer initial segments of $u$. Fix one violation and an excluded label along a subsequence, contradicting the corresponding closed graph. The first inclusion preserves a missing joint labelling throughout the class. The second will apply to a shorter product in this same class.

In the graph $H$ of $D_U$ put

$$
F=\{(s,x)\in H:x\text{ is a factor of }u,\ \{s\}\times R(x)^n\nsubseteq D_{U+nS}([x]_\eta)\}.
$$

There is a pair in $F$ at $u$. For a convergent sequence in $F$ extract limiting contexts for the factorizations of $u$, fixing both $s$ and a missing list on this subsequence. The list remains in $R(x)^n$ at the limit by closedness. The omission persists since the $\eta$-class is eventually the same. Thus $F$ is closed. If $(s,x),(t,y)$ lie outside $F$ and $xy$ is a factor, both $x$ and $y$ are factors. Split each entry in a list over $xy$ into entries over $x,y$. Obtain a joint witness for each of the two lists, respectively with $s$ in $[x]_\eta$ and $t$ in $[y]_\eta$. Their product works with $st$ in $[xy]_\eta$. Each witness may depend on the list. If $xy$ is not a factor its pair already avoids $F$. This proves product closure of the complement.

At $\varepsilon$ start with the unit on $U+(n+1)S$. For position $k$ merge two units around the requested entry leaving all other positions units. Multiply the $n$ resulting labellings on $U+nS$ to obtain the requested list with the unit on $U$. At a letter $c$, split the entries at $\varepsilon c\varepsilon$ and use the two unit constructions on either side of the diagonal on $U+nS$. These generators always satisfy every request at their own words. Hence a generator in $F$ is a primitive merge into $U=T+J$ at a factor $v=v^2$. Its premise on $T+2J$ is legal. Since $J\ne S$, adjoining $n$ copies of $S$ still respects the bounds. If attachment there succeeded, adjoin the missing list to that premise and repeat the merge with the same middle by Lemma 2.11, retaining the transported positions. The resulting joint labelling at $v$ contradicts its omission on $[v]_\eta$. This gives the first case.

### One term for all the cuts

Suppose $F$ misses the generators. Apply the grouped corollary in the graph. On discarding finitely many terms, the label of every $\mathbf a_{j,k}$ and $\mathbf z_j$ is the same $s$ with $s^2=s$, by convergence in the finite coordinate. Suppress $j$ and write the word coordinates as $a_k,z$, all tending to $h=h^2$. With $p=a_1\cdots a_n$ we have

$$
(s,a_k),(s,p)\in H\setminus F,\qquad (s,pzp)\in F.
$$

The second occurrence of $p$ has exactly the same factorization. Write $b_k=a_{k+1}\cdots a_n z a_1\cdots a_{k-1}$. All $b_k$ tend to $h$, since each contains $z$ and the other factors have the same idempotent limit. Thus at one sufficiently late term

$$
[p]_\eta=[pzp]_\eta=[h]_\eta,\qquad
D_{U+(n+1)S}(a_k)\subseteq D_{U+(n+1)S}(h),\qquad R(b_k)\subseteq R(h)\quad(1\le k\le n).
$$

The inclusions hold eventually by the same finite label and closed graph argument as at $u$, now along finitely many sequences. They hold for **all** labels at this one term. Thus we may choose and split a missing list at each term before selecting a late one or just at this term. We keep $\eta$ fixed.

For each missing list entry $d_k\in R(pzp)$ split it by exact multiplication along

$$
pzp=a_1\cdots a_{k-1}\,[a_k b_k a_k]\,a_{k+1}\cdots a_n.
$$

Row $k$ has one entry in $R(a_j)$ for each column $j\ne k$ and the product $e_km_ke'_k$ in column $k$, with $e_k,e'_k\in R(a_k)$ and $m_k\in R(b_k)$. The order in each row is the original one in $pzp$. If attachment of $n+1$ succeeded at each $a_k$, take in column $k$ its $n-1$ ordinary entries and the two flanks $e_k,e'_k$ together with $s\in D_U(a_k)$. The inclusion transfers this entire premise to $h$, and $m_k$ is generated above $h$. One derived merge at $h$ restores row $k$'s product in this column and leaves all other entries intact. Permute positions back and multiply the $n$ column outputs in order. The old labelling is $s^n=s$, each row recovers $d_k$, and the root is $h^n=h\in[pzp]_\eta$, contradicting the missing list. Thus attachment of $n+1$ fails at some $v=a_k$.

### Applying growth at that failure

At this same term write $u=\ell pzpr$, possible by $(s,pzp)\in F$. Both $p$ and $v$ are factors of $u$. If every missing list entry belonged to $R(p)$, then $(s,p)\notin F$ would realize the entire list with $s$ somewhere in $[p]_\eta=[pzp]_\eta$. Thus $R(pzp)\nsubseteq R(p)$. Also $\ell pr\in[u]_\eta$ by multiplicativity of $\eta$, so $R(\ell pr)\subseteq R(\ell pzpr)$. Apply Growth under insertion on the monoid of profinite words with values in $\mathcal P(K_S)$. Each setwise factor of $R(v)$ is one of $R(p)$ by splitting off the other pieces. The lemma enlarges each such factor inside $R(u)$. The argument uses $p$ for both hypotheses of growth even when the failing $v$ is a proper piece of $p$.

## Additive bound and the attachment theorem

Suppose attachment fails despite $n+|Z|\le C$ for **every** setwise factor $Z$ of $R(u)$. Fix $S$ and the set of root child shapes of this $U+nS$. Among counterexamples with these shapes vary $(U,u,n)$ and maximize the number of children there. This number is bounded by the sum of their per-shape allowances, since the root block is a singleton. The whole $R(u)$ is a setwise factor using the power monoid unit $\{1_{K_S}\}$ on both sides. It is nonempty by diagonals. Thus $n+1\le C$.

If a child of $U$ is duplicated, $u=\ell vr$ and $R(v)=XZY$ imply $R(u)=(R(\ell)X)Z(YR(r))$, so the condition at $n$ passes to $v$. If $S$ is duplicated, every setwise factor $Z$ of $R(v)$ has a larger counterpart $Z'$ at $u$, giving $n+1+|Z|\le n+|Z'|\le C$. Either duplication gives another counterexample with the same shapes and one more child. This contradicts maximality. In particular $n\le N$ suffices since every $Z\subseteq K_S$ has at most $N$ members.

For the one-copy theorem write $T=U+rS$, $0\le r<N$. Detach the old copies and reattach their labels with the prescribed new one at $u$ by simultaneous attachment for $r+1\le N$. Restore their positions. This admits repeated entries and other shapes at capacity. For $n=1$ the middle word $b_1=z$ and the single column has only its two flanks. For $N=1$ the bound is two and no proper enlargement of a nonempty factor beyond size one is possible. Empty word contexts use $R(\varepsilon)R(x)=R(x)=R(x)R(\varepsilon)$ by exact splitting. No argument requires a letter when $A$ is empty.

## Consequences for the computations

The [earlier analysis](../modular/science.md#what-is-supplied-and-what-is-computed) gives the representations, proofs of termination and inputs. The following checks replace its per-shape allowance by $2N$ at every use, including indirect calls. Line numbers refer to the [integrated source](../../paperman-xii.tex) identified below.

**Inputs and reduction, 45–70 and 83–109.** The fixed base supplies the finite coordinate distinguishing its quotient idempotents. For a varying base supply it explicitly, or with $\mathcal V$-separation supply the exact idempotent count for the fibre enumeration in §1. For the given letter images and monoid table compute the actual image of the augmented morphism by closing the letters and unit under multiplication. Enumerate candidate labellings there, normalize and delete repeated identically labelled copies bottom-up. This computes the reduced tree and the data to restore copies in reverse order. The number $N=|M|^{|V(S)|}$ is available for every ordered shape with levels and edge kinds, even for shapes arising during the computation. At 203–217 a realization on a reduced tree generates its labelling by attaching the children one at a time at the prescribed representatives and then assembling each block. Each attachment starts with fewer than $N$ copies of that shape. The converse uses soundness of generation.

**Spelling and comparisons, 311–360.** For a whole target with zero root enumerate legal formal merges by the root positions, permutations, correspondence between unchanged branches, idempotent premise labels and middle labels. Duplication preserves the set of root shapes and lowers the sum of their unused allowances by one. Hence the substitutions for $L_t(E)$ at finite $E$ terminate. Use the preimage of $t$ in $K_T$ for diagonal letters and symbols for merges into $T$, substituting the recursively computed regular premise languages. The same finite tree of duplications includes all the dependencies of a language in one step. Fixed radii give finite sets of formal merges by iterating dependency steps. Level one tests inseparability of $L_p(E)$ from $L_q(E)$, in that order, by a negative answer to the supplied separation query. Direct higher tests use regular language nonemptiness.

For a fixed size bound $b$ on individual root subtrees, the family $F_b$ of actual merges with this bound is finite. There are finitely many such shapes at fixed $k$, each with finite allowance. The induction for spelling uses the unrestricted generator lemma on singleton root blocks and the same decrease under legal duplications, also when $b=\infty$ and finiteness of $F_b$ is not asserted. For an actual merge the representative $z\ge_j h$ at the comparison vertex generates its higher part at $z$. The subtree entered at that block is generated above $z$. For $j>1$, $z\equiv_{j-1}h$ permits the moved lower subtrees and the rest of the premise above $z$ at their levels. Append at the vacant level $j$ and, if present, $j-1$. The moved lower copies were reduced to distinct labellings per shape. Each addition therefore starts with fewer than $N$ copies of its own shape, whatever the counts on higher shapes. Thus the comparison $q$ is generated. At level one it keeps the size bound, giving closure witnesses for the oracle. At all levels taking $b=\infty$ gives survival for each fixed radius by the [distance induction](../modular/science.md#finite-computations-shared-by-the-decisions).

**Maps and ordinary trees, 364–420.** The second cost component is the negative total count with repetitions at the indicated level. Bounded maximum size implies finitely many possible counts by the new allowances. Every legal duplication preserves the largest size and increases the count by one. This is exactly the use of multiplicities in the [rank descent](../modular/science.md#why-the-tests-suffice). The premise retains the maximum path list and lowers the cost at the merge level. A middle map loses the old root term on each path there. At the next lower level one or two smaller terms replace it and below that only the root term decreases. The finite recursion still includes every legal formal merge regardless of test success, the premise map and one middle map per affected source occurrence. Ordinary sources keep unrestricted multiplicities. The proof with one common root for all occurrences uses only those maps, the lifting lemma and the augmented image, all with the same hypotheses. Recompute $r(\mathrm{id}_T)$ using the new bounds. For an ordinary reduced query take $n=r(\mathrm{id}_T)+1$ and test $L_t(E_{n-1})\ne\varnothing$ at radius $n$. Generation and survival give necessity, and soundness for the identity map gives sufficiency.

**Arbitrary trees, 423–497.** In the [modified tests](../modular/science.md#arbitrary-trees-and-the-proof-of-termination) replacement maps from a comparison with zero root bound the maximum size at each level. The new multiplicities still yield a finite search. Include the dependencies of every candidate replacement. A composite with such a replacement preserves source paths and weakly lowers all relevant costs, so the rank still drops. Traversals have ordinary sources, which need no bound. Survival for arbitrarily many rounds therefore implies realizability. The sequence lemma in the compression proof removes **all** root subtrees at a level before adding one replacement there. Finitely many remainders are possible under bounded sizes. Joining roots uses bidirected edges only. The other attachment in compression places a single subtree at a singleton. These steps respect the bounds even when the retained subtrees have full multiplicities. The resulting uniform size bound enlarged to cover the query gives a finite $F_b$ with nonempty query and all members passing under the modified tests.

At successive radii $n$ reject on emptiness at $E_{n-1}$, otherwise iterate to stabilization and accept on nonemptiness there. For a realizable reduced candidate the finite family above excludes rejection by the distance induction. At some radius every reachable member of this finite family lies in $E_0$. Since dependencies of a reachable member are reachable, monotonicity preserves these members and the query to stabilization. Conversely acceptance or infinite search gives arbitrarily long survival, hence realizability. This excludes infinite search. Each decision restores deleted copies, restricts to the original vertices and projects off the extra coordinate. The [pair and star tests and base examples](../modular/science.md#applications-and-inherited-sources) at 416–421 and 500–507 retain their assumptions and answers.

**Proof witnesses.** Neither decision computes the generation sets at a profinite word, $\eta$, the failure set, grouped ends and cuts, a missing list, its failing factor, setwise factors, or the extremal counterexample. Testing actuality, finding $F_b$, computing the compression bound or evaluating the modified map thresholds is unnecessary. Generation and the new attachment proof enter correctness and the termination argument. The level-one oracle, regular operations, radii, finite dependency sets and the ordinary map threshold remain the effective steps. The earlier external source checks for the unchanged forest theorem, cut attribution and group example carry forward.

## Scientific check of the first integration

I checked the first 508-line source at SHA-256 `edd8b94e0bf6db63c077dffabefb7d79b1280046b3f69e1d07024574d8a76736` and the [corresponding unified diff](first-integration.diff) at SHA-256 `b7e493bbc433e9416ceb536c7e41846fcfaf3ab01dcb1db1f3c7859ca8bd5fa1`. Applying that diff to the frozen source reproduced the first integration. Recomputing the diff with the supplied labels gave the same diff digest. There were 46 unique labels and all 76 reference uses resolved. The first inventory agreed with the implemented changes.

* Lines 103–109 and 271–275 apply $C=2N$ per shape to generation, premises and algorithms. The upper threshold on **old** copies in Attachment at 203–209 stays strict. The result still covers all reduced labellings and the unreduced intermediate uses described above.
* Lines 221 and 246–254 give one piece of the repeated end per merge. The suppressed index in the corollary ranges over a common subsequence with $n$ fixed. Every grouped product uses the same $y$, and $\overline{Y^+}\subseteq\overline{X^+}$ gives the stated image for the middle.
* Lines 256–262 define setwise factors before use. “Powerset morphism of monoids” has the meaning at 142–144, allowing a nonunital semigroup morphism into the power monoid. The proof needs only exact multiplication. It involves no finite projection, convergence, closedness or extra hypothesis on $H$. The application at 297 uses profinite words as domain and $K_S$ as label monoid by 194. The occurrence of $H$ at 265 instead denotes the graph used for Repeated ends.
* Lines 277–287 retain the two uniform inclusions for a single $\eta$, enforce omission throughout one class, and handle every kind of generator with legal premises. Lines 289–295 split the rows at the two occurrences of the same $a_k$. There are $n$ columns with $n+1$ entries per column before merging. A single late term transfers every whole premise and every middle. The contradiction works even though the chosen lists can vary with the sequence index. Line 297 obtains both hypotheses of growth with the full $p$ and transfers the conclusion to the same $v$ witnessing failure.
* Lines 300–309 vary the tree, word and multiplicity together. Both legal duplications increase the extremal child count by one, and the proper inclusion pays for the increment of $n$ in the second case. Detachment and reattachment restore every prescribed copy at the required word.

**Verdict.** The integrated argument and its affected dependencies pass the scientific check at the expert-note stage. No mathematical gap remains open in this change. This verification covers the stated source, diff, inventory and consequences for both algorithms. It relies on the recorded checks of unchanged external results and makes no judgment on independent readings or layout.

## Scientific check of the independent reading draft

The independent reading draft has SHA-256 `cca56c45d2a86522f9d1d705ca64f39206b7462432060fbc3694204b3551598d`. Its [unified diff](reading.diff) has SHA-256 `6ef535c4015e9f84a3013f48b84d3043ff77b42ba792a4b1cb92fcb9fd2ccb8d`. Applying it to [the baseline](baseline.tex) reproduced the reading draft. Regenerating it with the supplied labels reproduced the diff digest. The inventory at SHA-256 `cb08b621c33a3c7d3ccb9d13ed540a7b51eda4aa08e9ba38e68d02f01210fd32` agreed with the statements, uses and computational roles. The six sections have 508 source lines, 46 unique labels and 75 reference uses, all resolved. The only reference removed since the first integration was to Generators of the graph at line 281. The spelling argument retains its reference at 348. External links match the baseline.

I compared the reading draft line by line with the preserved first integration identified above. Exactly nine lines changed, all in §3.

* **221, 234 and 243.** One piece per merge refers to the same $a_k$ occupying both flank positions of column $k$. The forest proof uses the finite alphabet $\beta(G)$ with each original generator at its leaf. Trees of height at most $d$ give a closed set of limits by the diagonal argument in §1. At positive least depth a subsequence has a binary root or a root of arity at least three with common idempotent image $e$, fixed by finiteness. Each child has smaller height, so interior children in the second case lie in $X$. The two ends and the product of the nonempty interior have simultaneous limits with the required images. In Equal ends the block bound is for fixed $j$. After splitting length-two blocks, the limiting blocks factor $y$. At least one lies in $F$ by hypothesis and no singleton can, since its limit is in $X$. This supplies the nonempty interior and both ends used in the second extraction as $j$ grows. No common bound on block counts across projections is required.
* **256 and 258.** The explicit declaration of monoids $H,K$ gives Growth under insertion its own scope. The factors $X,Z,Y$ are subsets of $K$ under setwise product. The [growth calculation](#growth-under-insertion) uses exact multiplication from Definition 2.5, allowing $R(1_H)$ to contain elements besides the identity. No profinite hypothesis is used. The application at 297 has domain $\widehat{A^*}$ and label monoid $K_S$ as before.
* **265 and 268.** This lemma defines $H$ anew as the graph of $D_U$. Definition 2.4 works with pairs, so a merge output includes its word as well as its label. By Lemma 2.6 the graph is a closed submonoid of $K_U\times\widehat{A^*}$. A convergent sequence of generators either has an infinite subsequence among the finitely many unit and letter pairs or eventually consists of merges. In the latter case fix positions, orders and finite labels, then take simultaneous limits of witnesses. Both closed graphs of Lemma 2.6 apply at the same limiting idempotent word. Thus $G$ is closed. Products and limits give $\overline{G^*}\subseteq H$. Replacing the family only at $U$ by this closed submonoid retains all possible merge conclusions, and assembly cannot conclude at a singleton root block. Leastness gives equality. The lemma still applies to every legal $U$ with singleton root block, including those used for spelling.
* **281 and 304.** The graph $H$ in Failure refers to the graph just defined for $U$. For an excluded label occurring along $x\to u$, take a violation for each initial projection and pass to a subsequence with that same label. This proves both simultaneous inclusions for one $\eta$. In Simultaneous attachment, fix the root shapes of a counterexample and maximize over $(U,u,n)$. Since $n,C$ are integers, $n<C$ is exactly $n+1\le C$. The two cases still give a legal extra child at the same set of shapes. The proof at 308 reattaches all $r+1$ entries at the prescribed word.

**Reading draft verdict.** The revised proof passes the scientific check for the expert note. No substantive issue remains in the change. The [checks of both algorithms](#consequences-for-the-computations) apply with the same line numbers. The unchanged statements of Attachment and Completeness and the full scope of the graph lemma still supply their hypotheses. No additional input, oracle call or computation of proof witnesses is required.

## Scientific check of the published revision

The [published source](../../paperman-xii.tex) has SHA-256 `50f0db3482a2f321a1675d70f86e32ed9729f3f7eaf147442410ca8cf3d0a530`. The [unified diff](paperman-xii.diff) has SHA-256 `a1dc4d3e898c7a70ee86cff10a1222281d19a4c9e4acbfd538e6cd3ff3d4de44`. Applying the diff to [the baseline](baseline.tex) reproduced this source, and regenerating the diff yielded the same digest. The [inventory](inventory.md) at SHA-256 `226154c67f2054cf4d43bc485c5e4036cb30a3c9c7d580294d445c66a5192abe` matches the final wording and mathematical roles. All 75 references resolve among 46 distinct labels.

The two 508-line sources differ only at lines 221, 256 and 275. At 221 the count $n+1$ describes each merge premise in the repeated-ends step for $n$ copies. In column $k$, $n-1$ entries from the other rows accompany two flanks from row $k$ at the same piece $a_k$ of both ends. The bound throughout a derivation remains $C=2N$ as at 106 and 271. At 256 the equation $B=XZY$ in $\mathcal P(K)$ means that $B,X,Z,Y$ are subsets of $K$ and some choice of $X,Y$ witnesses the factorization. This moves the reason for using setwise factors to their definition. Line 275 retains repetitions and the inclusion given by detachment, so the Cartesian power in attachment still has its stated meaning.

**Final verdict.** The published wording passes the focused scientific check at the expert-note stage. The three edits preserve the proof, per-shape bounds and both algorithmic arguments. No mathematical issue remains open in this change.

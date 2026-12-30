# Paperman XII · Factorization and attainment

[Brief](../README.md#brief) · [Frozen source](baseline/paperman-xii.tex) · [Earlier scientific record](../science.md) · [Continuations](../../audit-ix/proof-check.md#13--direct-notation-for-continuations)

## Before editing

The frozen source has SHA-256 `2ff477099f3300e9c2f13ea9e11384199c6fdaf4f963253be614c98199775f7b`. This focused check by `tcs_scientist` concerns the proposed §3 change at the expert-note stage. The finite Simon theorem and the elementary treatment of profinite words in §1 are prerequisites. The supplied presentation has SHA-256 `1b84a0f63ae5da6a37eab4837bc8255df1baa26201cd8d5ba445723c40ec87e1`. The argument below includes the requested two inequalities in the compatible case. The more general closure characterization in the supplied presentation is omitted.

The objective is still to compute all projected realizations of comparison trees under the hypotheses in §§1–2. The local change supplies a factorization theorem independent of trees, then uses depth in the proof of joint solvability. It replaces the extraction of bad pairs with identical ends at lines 198–208. Keep the exact outer induction, the pair condition in the union over a finite class, and transfer at the prescribed source.

## The factorization theorem

Write $Q$ for a profinite monoid whose elements are distinguished by countably many continuous morphisms into finite monoids. Take successive products $\theta_j$ of these morphisms, repeating if necessary. Closed sets contain the limits of their sequences. A closed set $G$ contains $1$, and each element of $Q$ is a limit of finite products from $G$. For a finite family $\mathcal F$ of closed sets put

$$
 T(x)=\{F\in\mathcal F\mid x\in F\},\qquad
 x\le_{\mathcal F}y\ \Longleftrightarrow\ T(x)\subseteq T(y).
$$

There is a bounded natural number depth on $Q$ with depth zero exactly on $G$. Each $x\notin G$ is either a binary product of elements of smaller depth or $awb$ with comparable ends $a,b$ of smaller depth and a common upper bound $h$ of $a,w,b$ satisfying $h^2=h$. The depth requirement applies only to the ends in the second case. If the preorder is compatible with multiplication and $d$ is a larger end, then

$$
 x\le_{\mathcal F}dhd\le_{\mathcal F}h.
$$

**Finite coordinates.** As in §1, convergence is eventual agreement in each $\theta_j$. Diagonal extraction gives convergent subsequences, simultaneously for a fixed finite number of sequences. Here is the finite-coordinate justification in case a profinite monoid is initially given by a larger system of finite quotients. In the inverse limit of finite quotients, any prescriptions realized on every finite subfamily can be realized together. To see this, order the remaining coordinates in a well-order and prescribe one value at a time, preserving finite realizability. If all values fail, combine the finitely many finite obstructions. At a limit stage every finite prescription has already occurred. The final tuple satisfies the compatibility equations, each of which concerns only finitely many coordinates. This applies in the system of all continuous finite quotients, which includes the images of the $\theta_j$. The stabilized values prescribe a unique element by separation. A further finite coordinate differing from its value there infinitely often could be fixed to another value along a subsequence. This would give a second element with the same separating coordinates. For the graph used below, §1 and a single additional finite label give the subsequence argument directly.

**One finite morphism for the idempotent bound.** If $x_j\to h$ then eventually $x_j\le_{\mathcal F}h$. Otherwise some fixed $F$ missing $h$ contains a subsequence, contrary to closedness. Choose $\beta=\theta_m$ such that the preimage of each idempotent has a common idempotent upper bound. If this fails, for each $m$ choose an offending preimage and a point in it. On a convergent subsequence let the limit be $h$. Every fixed $\theta_j(h)$ is idempotent by refinement, so $h^2=h$. All choices from the same subsequence of preimages converge to $h$, since every fixed coordinate agrees eventually with that of the first choices. Infinitely many preimages containing a point outside the lower set of $h$ would now contradict the preceding eventual inequality. Thus $h$ bounds each sufficiently late preimage in this subsequence. It need not belong to that preimage. The argument uses no assertion that comparisons of two varying points survive limits.

**Finitely many colors.** For $x\in Q$ set

$$
 T_j(x)=\{F\in\mathcal F\mid\theta_j(x)\in\theta_j(F)\}.
$$

Refinement gives a decreasing chain. Its intersection is $T(x)$, since witnesses in $F$ matching $\theta_j(x)$ for all successive $j$ converge to $x$. Finiteness gives stabilization at a possibly different index for each $x$. Use the chain with repetitions removed as the color. There are finitely many colors, say $C\ge1$. If $x_j\to a$, choose $m$ after stabilization for $a$. Eventually $T_m(x_j)=T_m(a)=T(a)$, so the colors of all late terms contain this entry. Thus two sequences of the same fixed color have comparable limits. The two sets of tests at their limits occur on the same chain.

**Uniform depth.** Count a leaf from $G$ as height zero. A binary product adds one to the maximum height of its operands. A permitted factorization $awb$ adds one to the maximum height of its ends. Use finite Simon on words over the finite alphabet $\beta(G)$, taking the actual elements of $G$ as the underlying factors of each product. An empty product can be represented by the generator $1$. The resulting height bound is uniform over products.

Limits of products with Simon trees of height at most $j$ admit derivations of height at most $Cj$. The leaf case follows from closedness of $G$. Fix the root kind on a subsequence. Binary roots allow simultaneous limits of the two child products, both covered by the preceding height. At a root with three or more children fix the common idempotent image of the children. Cut after the last child of the first child's color, and repeat on the suffix. Each cut removes a color from further use, giving at most $C$ pieces. Fix their number, their lengths up to the alternatives $1,2,\ge3$, and the colors of their end children. Take simultaneous limits of the ends and of every nonempty interior product. Each end is a limit from the preceding height. One or two children use at most one extra level. In a longer piece the end limits are comparable by the color argument. Both ends and the nonempty interior have the same idempotent $\beta$-image, so they share the idempotent upper bound. This piece also uses at most one extra level. Joining the pieces takes at most $C-1$ further binary levels. Continuity of multiplication identifies the result with the original limit. This proves the bound.

Take the least derivation height of each element. Leaves are exactly the possibilities at depth zero, and a minimum derivation gives the strict decreases asserted. For a compatible preorder either larger end $d$ in the second case satisfies $a,b\le_{\mathcal F}d\le_{\mathcal F}h$. Using also $w\le_{\mathcal F}h$ gives $awb\le_{\mathcal F}dhd\le_{\mathcal F}h^3=h$. This covers equivalent ends as well.

## Application in §3

Use the notation of the [frozen proof](baseline/paperman-xii.tex), lines 136–196. Fix the branch $S$ of level $i$, $N=|K_S|$, $1\le r\le N$, $n$ equations in $r$ groups and a tree $U$ without $S$ at the root. Write $R(v)=D_S(\uparrow_i v)$. A solution at $v$ with old label $s$ means **one tuple** in $D_{U+nS}(v)$ with those old coordinates and all continuation coordinates solving the equations. The outer induction on $rN-n$ plus unused multiplicities of old root types proves exact joint solvability simultaneously for all $U$ and all sources. At a fixed step, choose $\alpha$ at the prescribed $u$ as at lines 183–188. The finitely many inclusions there hold on a common class since an excluded label recurring along a sequence converging to $u$ would occur at $u$.

Apply the theorem on $Q=\{(v,s)\mid s\in D_U(v)\}$ with componentwise product. This is a monoid by generation and it contains its limits. The coordinates $(\eta_j(v),s)$ separate the elements, and any consistent sequence of their values is realized by taking a limit of representatives. By lines 143–153 the unit, diagonal letters and actual merge outputs on $U$, each paired with its source, form a closed generating set. In particular fixing the merge positions and finite labels on a subsequence allows the witnesses to pass to limits.

Use one test per value of $(\alpha(v),s)$ and one per possible label in each of

$$
 R(v),\qquad D_{U+\ell S}(v)\quad(n<\ell\le rN).
$$

The first tests impose equality, the others inclusion in the direction of comparison. All are closed by finite agreement and the limit properties at lines 143–157. They are finite in number. The two splitting identities at the empty cut give $R(vw)=R(v)R(w)$ and the corresponding equalities for each whole tree. Thus multiplication preserves comparison on both sides. If $n=rN$ the second range is empty.

Goodness means individual solvability in $R(v)$ and the pair condition in $R_\alpha(v)=\bigcup_{\alpha(w)=\alpha(v)}R(w)$ imply a joint solution with $s$ somewhere in that class, for every list of the fixed size and grouping. Goodness passes down the comparison. Individual witnesses pass up by inclusion, and the pair condition and required conclusion depend only on $(\alpha(v),s)$ for this list.

**Products and generators.** At a cut $vcw$ the same intermediate targets $z_j$ work for both sides. Any forbidden pair of cross-memberships on either side would give the forbidden pair for the original equations by restoring the opposite factors. The product inclusion for $R_\alpha$ follows by multiplying representatives of the two classes around $c$. Solutions on the two sides therefore give one solution in the required class. At the unit use $F=\{1\}$ and $B=R(\varepsilon)$, solve the resulting equations by unit labels, then merge at the unit. A letter follows from the cut between two units. An actual old merge at $v$ has a premise with one more old copy. The pair condition in $R_\alpha(v)$ implies it in $R(v)$. The outer induction supplies exact solutions with the premise at $v$. Repeating the merge preserves them, using the rule at lines 159–160 for a possibly nonidempotent extended premise.

**Depth induction.** Generators and binary products are covered. In the second case it suffices by downward closure to prove goodness at $dhd$ with $d$ good by smaller depth. Suppress the old coordinate. Since $d\le_{\mathcal F}h=h^2$, the elements $d,h,dhd$ have a common idempotent $\alpha$-image and common idempotent old label $s$. Individual solvability at $dhd$ is solvability in $FBF$ for $F=R(d)$ and $B=R(h)$. We have $F\subseteq B$, $BB=B$ and the pair condition in $B$ by the common $\alpha$-class.

If all equations are solvable in $F$, apply goodness at $d$ with the unchanged pair condition in $R_\alpha(d)$. Otherwise split as at lines 165–180. Both equations for a split request are solvable in $F$ and the pair condition between them follows from the failure to solve the original request in $F$. A violation for children of different requests in one group would give a violation in $B$ for the original requests by restoring the omitted factors. Thus targets are distinct within each group, and the new number $\ell$ satisfies $n<\ell\le rN\le N^2$. In particular a split is impossible at $n=rN$.

The exact outer induction at $d$ now applies, with a strict decrease in $rN-n$. Inclusion of $D_{U+\ell S}(d)$ in $D_{U+\ell S}(h)$ transfers the whole solution, including $s$, to the idempotent $h$. Merge the split pairs there, one at a time, preserving every other coordinate and using the chosen middle in $B$. The result has the required $\alpha$-image and old label. This proves goodness at $dhd$, hence at $x$. No decrease for $h$, $w$ or $dhd$ was used.

At $u$ one has $R_\alpha(u)=R(u)$. Transfer of the joint solution in $D_{U+nS}$ from the resulting class representative to $u$ uses the original choice of $\alpha$. Start from the $r$ singleton groups $1p_j=m_j$ to get simultaneous attainment. Deletion gives the reverse inclusion and using the result at $r$ and $r+1$ gives single attachment when the previous multiplicity is below $N$. The case $r=0$ of simultaneous attainment is immediate.

## Consequences and status

The argument preserves prescribed sources, the old labels, the multiplicity cap and unrestricted saturation of other types. In §4 the product description for spelling generated labels is unchanged. The comparison at a middle representative still permits attachment of the fresh types at that very representative. In §6 the sequence argument still appends a single permitted branch at each deleted level, and the claim's proof still attaches a permitted branch to a singleton. The reduced-tree equivalence used in §§5–6 follows by the same bottom-up applications. Neither the new finite morphism nor the depth nor the tests on $Q$ are computed. The [record for §§4–6](../science.md#direct-tests-and-the-shared-argument) applies to the decision procedures, both oracles, varying bases, separation and covering.

The pre-edit check established the proposed change. The verification below covers its implementation.

## Verification of the written revision

Applying the [diff](paperman-xii.diff) to the [frozen source](baseline/paperman-xii.tex) reproduces the [revised source](../../paperman-xii.tex) with SHA-256 `b1e14985ada6416ee6ff360ac07294a9ecc21837bae129b26d519abb3527ac22`. Only §3 changed.

Lines 200–223 give the stated theorem with $H,\lambda_m,\mathcal F(x)$ in place of $Q,\theta_m,T(x)$ above. Generation under products and limits suffices at line 219 since the preimage of the submonoid generated by $\lambda_m(G)$ contains $G$ and is closed under products and limits. The fixed idempotent bound, chain colors, cuts and least depths give the two decompositions and the boxed inequalities, including either choice of larger end in a tie.

Lines 225–238 use smaller depth only at the ends. After a split the larger equation count justifies exact outer induction at $d$, and the preimage and membership tests preserve the old label and transfer the whole solution to $h$. Line 188 still transfers the answer to $u$. The prescribed source and bounds required at lines 284–286, 346, 402, 411 and 419 are unchanged. No scientific objection remains within this expert-note check.

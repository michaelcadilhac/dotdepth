# Paperman XII · Direct induction for Corollary 3.3

[Brief](PROJECT-BRIEF.md) · [Frozen source](baseline.tex) · [Revised source](../../paperman-xii.tex) · [Inventory](inventory.md) · [Previous scientific record](../adopt-c/science.md) · [Previous inventory](../adopt-c/inventory.md) · [Previous brief](../adopt-c/PROJECT-BRIEF.md)

## Scope and decision before editing

The [baseline](baseline.tex) has SHA-256 `41aad033ce9a27ebd2160ab1dd7beaaad2739a05bf526e3efda99c31e20aec3d`. This continues the [scientific check of that version](../adopt-c/science.md#final-verification-after-reflow). The [objective, fixed base, inputs and oracles](../modular/science.md#fixed-data-instances-and-oracles) and the [generation rules](../attachment/science.md#trees-and-generation) carry over. The allowance is $N2^N$ per shape. The result remains computation of projected realizations and hence separation and covering at the stated levels, uniformly in $k\ge1$ for the fixed base.

The approved change replaces Lemma 3.2 by a statement about labels of factors and proves Corollary 3.3 directly by induction on depth for one projection per finite test. The [old proof](../adopt-c/science.md#generators-above-a-product) remains valid. Its set of failing factors and its choice of a least-depth failure for each refinement disappear. The only use of the old Equal ends was in that proof. The hypotheses on $R,K$ move to the lemma and apply unchanged in the corollary. No other application needs the assertion about arbitrary closed sets meeting all factorizations.

## Equal ends

Work in a closed submonoid $H$ of a countable product of finite monoids. The projection $\lambda_j$ keeps the first $j$ coordinates. Eventual agreement in each coordinate gives convergence. As in §1, successive stabilization and a diagonal subsequence give simultaneous limits of finitely many sequences in $H$. Products preserve limits in each coordinate. Closure by sequences is closed by matching the first $j$ coordinates at step $j$. A factor $v$ of $y$ satisfies $y=\ell v r$ in $H$, allowing either context to be the unit.

Let $K$ be a finite semigroup and let $R\colon H\to\mathcal P(K)$ have nonempty values, exact multiplication $R(vw)=R(v)R(w)$ and closed graph. In particular a fixed label present throughout a convergent sequence persists at its limit. For closed $X\subseteq H$ and $y\in\overline{X^+}$, let $B$ be the set of nonempty products of labels from $R(v)$ where $v$ is a factor of $y$ of either form

$$
p,\qquad pzp,\qquad p\in X,\quad z\in\overline{X^+}.
$$

Then $R(y)\subseteq B$. Indeed, a sequence of products over $X$ converging to $y$ gives at least one factor in $X$ by taking simultaneous limits of the first element and the rest, with an empty rest interpreted in $H$. Thus the generating set is nonempty. For $X=\varnothing$ there is no such $y$.

Suppose $a\in R(y)\setminus B$. Fix $j$. In each approximating product take a partition into as few nonempty consecutive blocks as possible with equal $\lambda_j$-images of the first and last element in each block. Singletons are eligible. Two blocks with the same end image would allow their union with all intervening blocks as one block. Hence there are at most $|\lambda_j(H)|$ blocks. Split each block of length two into singletons. There are now at most $2|\lambda_j(H)|$ blocks, each a singleton or of length at least three.

Fix the number and kinds on a subsequence. Take simultaneous limits of all singleton elements, both ends of each longer block and its nonempty interior product. This gives a factorization of $y$. Only now split $a$ over that factorization using exact multiplication. Closedness alone gives no label on the approximants from its presence at $y$. Some block label $b_j$ lies outside $B$, since $B$ is closed under products. A singleton limit lies in $X$ and is a factor of $y$, so the offending block has the form

$$
y=\ell_j p_j z_j q_j r_j,\quad
p_j,q_j\in X,\quad \lambda_j(p_j)=\lambda_j(q_j),\quad
z_j\in\overline{X^+},\quad b_j\in R(p_j z_j q_j)\setminus B .
$$

Now let $j$ grow. Fix $b_j=b$ on a subsequence by finiteness of $K$ and extract limits of all five factors together. In each fixed coordinate the ends eventually agree, so their limits are the same $p\in X$. We get $y=\ell pzp r$, $z\in\overline{X^+}$ and $b\in R(pzp)$ by the closed graph. This puts $b$ in $B$, a contradiction. Neither the number of blocks nor the choice of an offending block needs to be uniform in $j$.

## Generators above a product

Assume also that $G\subseteq H$ is closed, $1_H\in G$ and $H=\overline{G^*}$. Fix $x\in H$. Use exactly the following pairs in $H\times K$.

1. Take $(g,b)$ for $g\in G$ a factor of $x$ and $b\in R(g)$.
2. Take $(h,b)$ if there are sequences $p_m,z_m\to h=h^2$ with $p_mz_mp_m$ a factor of $x$ and $b\in R(p_mz_mp_m)\setminus R(p_m)$ for every $m$.

The second kind lies in the graph since $p_mz_mp_m\to h^3=h$ and $b$ is fixed. The factor property also passes to the limit by simultaneous extraction of the two contexts. The condition $b\notin R(p_m)$ is imposed at the terms only.

Fix a finite set $I$ of coordinates of $H$. To match a pair means to agree on $I$ and exactly in $K$. For all sufficiently large $j$ the following holds simultaneously for all $p,z,b$. If $pzp$ divides $x$, $\lambda_j(p)=\lambda_j(z)=e=e^2$ and $b\in R(pzp)\setminus R(p)$, then one allowed pair matches $(pzp,b)$. Otherwise choose violations for strictly increasing $j$. Fix $b$ on a subsequence and take simultaneous limits of the two factors $p,z$. Each fixed coordinate eventually occurs in $\lambda_j$, so the limits agree at an idempotent $h$. Reindexing these violating terms gives $(h,b)$ of the second kind. On the fixed finite set $I$ the products $pzp$ eventually agree with $h$, a contradiction. This choice needs no information about depth.

Choose one such $j$ containing $I$ and use the [forest theorem](../modular/science.md#the-extracted-repeated-factors), item 1, with $\beta=\lambda_j$. Induct on its depth $d(y)$ for **all** factors $y$ of $x$ and **all** $a\in R(y)$. The assertion is that a nonempty product of allowed pairs matches $(y,a)$.

* Depth zero gives a pair of the first kind. In a binary decomposition both factors divide $x$ and have smaller depth. Split $a$ by multiplicativity and concatenate the two products in order.
* In the ternary decomposition write $y=y_1wy_2$ with common image $e=e^2$. Put $X=\{v:d(v)<d(y),\ \lambda_j(v)=e\}$. This set is closed by the closed depth sublevels and eventual agreement. Since $y_1,y_2\in X$ and $w\in\overline{X^+}$, adjoining the ends to each approximant of $w$ gives $y\in\overline{X^+}$.
* Equal ends writes $a$ as a nonempty product of labels carried by factors $p$ or $pzp$ of $y$. These factors divide $x$, and $p$ does too. For a label in $R(p)$ use induction at $p\in X$, also when the label came from $R(pzp)$. For a label in $R(pzp)\setminus R(p)$ use the choice of $j$. Indeed $\lambda_j(z)=e$ since all positive products over $X$ have image $e$, so $\lambda_j(p)=\lambda_j(pzp)=\lambda_j(y)=e$.

The selected factors need not multiply to $y$. Each replacement product has the projection of $e$ on $I$, which is idempotent. Their concatenation in the order of the label product therefore matches $(y,a)$. This uses no unit in $K$. Apply the assertion at $y=x$ and take $I$ to be successively longer initial segments. One such product for each segment converges to $(x,a)$. The proof uses one forest for each fixed test, and requires no agreement of the replacements on the extra coordinates of that forest.

## Two restrictions on alternative arguments

The trial comparison supplied two examples. Both use $K=\{0,1\}$ under maximum.

**Matching a moving projection.** Take $H=(\mathbb N_0\times\{0,1\})\cup\{h\}$ with componentwise maximum and absorbing top $h$. Coordinate $j\ge1$ keeps points below level $j$, identifies the two points at level $j$ and sends higher points to $h$. These are finite quotients since multiplication preserves each identification. They separate points and the image is closed since a sequence has a constant subsequence or a subsequence escaping all finite levels and converging to $h$. Let $G$ consist of $h,(0,1)$ and all $(n,0)$. It is closed and generates $H$. Put $R(n,0)=\{0\}$ and $R(n,1)=R(h)=K$. The multiplication rule follows by maximum, and the only possible limit of distinct points is $h$, where all labels occur.

For $x=h$, $p=(j,0)$ and $z=(j,1)$ we have $pzp=z$, $\lambda_j(p)=\lambda_j(z)$ idempotent and $1\in R(pzp)\setminus R(p)$. No single allowed pair has that image and label $1$. The only first-kind possibilities with this label are at $(0,1)$ and $h$. A second-kind pair must lie at $h$ since at an isolated limit both sequences eventually equal that point. The pair $(h,1)$ does match at every fixed precision eventually. The example rules out individual replacement at the moving precision. A product of two first-kind pairs at $(j,0)$ and $(0,1)$ already gives the required pair there.

**Closedness of exact failures.** Let $D=\mathbb N_0\cup\{\infty\}$ under addition observed by capped sums, $H=D^2$, $x=(\infty,\infty)$ and $G=\{(0,0),(1,0),(0,1),x\}$. Finite sums of the two generators on the axes approximate every element. All elements divide $x$. Let $R(u,v)=\{0\}$ for finite $u$ and $R(\infty,v)=K$. A sum has infinite first component precisely when some summand does, and limits preserve an infinite first component. Thus the map is multiplicative with closed graph. The closure of nonempty products of first-kind pairs is

$$
T=(H\times\{0\})\cup\{(x,1)\}
$$

since label $1$ requires a factor $x$, which is absorbing. Exactly $(\infty,n)$ for finite $n$ lack a pair in $T$ with one of their labels. Their limit $x$ has both pairs. Thus a closed graph and a closed subsemigroup alone do not imply closedness of the exact failures. This example addresses the first kind alone.

## Failure of attachment and the bound

The [full proof of Failure](../adopt-c/science.md#failure-of-attachment) applies unchanged. For a singleton root block of $U$ take $H=\{(s,v):s\in D_U(v)\}$. The [graph and splitting arguments](../linear-growth/science.md#dependencies-before-attachment) give the closed generating set of Lemma 3.5 containing the unit and, for any permitted shape $S$ rooted at level $i\ge1$, the powerset morphism $R_S(v)=D_S(\uparrow_i v)$ with closed graph. For nonsingleton root blocks of $S$ splitting uses one cut of the common class. On $H$ the map $(s,v)\mapsto R_S(v)^n$ is multiplicative and has closed graph by splitting and passing to limits in all $n$ entries. Its values are Cartesian powers in the finite monoid $K_S^n$, allowing repetitions.

Suppose $S$ is absent at the root of $U$, $2n\le C$ and $((t,u),a)$ is missing. Joint generation of $(s,b)$ at $v$ on $U+nS$ respects products and limits. The corollary therefore gives a missing allowed pair. In the first case its old component divides $(t,u)$, so its word divides $u$. Unit and letter cases are excluded by merging unit flanks and by marked splitting. The remaining primitive merge duplicates a shape $J\ne S$ legally, and attaching the list to its premise would restore the missing pair by the [derived merge](../attachment/science.md#derived-rules-and-completeness). Hence attachment fails at that premise.

The second case supplies one list $b$ and one sequence of factorizations $u=\ell_m p_m z_m p_m r_m$ after projection to words. The two old labels both equal $s$ eventually because both sequences converge to the same $(s,h)$ in $H$. At every term $b\in R_S(p_m z_m p_m)^n\setminus R_S(p_m)^n$. Split all entries at those same two cuts. Infinitely many successful attachments of $2n$ copies at $p_m$ would give a subsequence on which all triples are fixed and the entire list of flanks occurs jointly with $s$. Passing to $h$ gives that joint premise and all middle labels above $h$. Successive derived merges restore $(s,b)$ at $h$, a contradiction.

Thus failure at $2n$ holds eventually. Since $p_m z_m p_m$ and $p_m$ eventually agree in each fixed coordinate, $\ell_m p_m r_m\to u$. Finiteness and closedness give $R_S(\ell_m p_m r_m)\subseteq R_S(u)$ eventually. At one term with both properties some entry of $b$ also gives $R_S(p_m z_m p_m)\nsubseteq R_S(p_m)$. The [growth calculation](../linear-growth/science.md#growth-under-insertion) enlarges every setwise factor $Z$ of $R_S(p_m)$ to a setwise factor $Z'$ of $R_S(u)$ with $|Z'|\ge |Z|+1$ at this same term.

Keep the [maximality argument](../adopt-c/science.md#simultaneous-attachment-and-completeness) with $N=|M|^{|V(S)|}$ for the augmented image and $C=N2^N$. The condition $n2^{|Z|}\le C$ for all setwise factors at $u$ implies $2n\le C$ by taking the whole nonempty set. In the first case every factor at the new word is one at $u$ by multiplication by its contexts. In the second case $(2n)2^{|Z|}\le n2^{|Z'|}\le C$. Each case increases the bounded number of children for the same root shapes. Since $|Z|\le N$, all $n\le N$ qualify. Detaching the $r<N$ old copies and reattaching at $n=r+1$ therefore proves Attachment with all other permitted multiplicities unchanged.

## Algorithmic status

The [computations and dependencies](../adopt-c/science.md#consequences-for-computation) carry over in full. The fixed coordinates, refinement index, forest, factorizations, allowed pairs and products approximating a pair are witnesses for correctness. Neither decision procedure computes them or needs an effective refinement threshold. The finite bounds still come directly from each shape and the augmented image.

* Completeness uses Attachment for reduced ordinary children before block assembly. In §4 the graph lemma used for spelling is independent of Equal ends. Actual comparisons use Attachment at fresh levels and for distinct lower labels, so every addition starts below $N$ for its shape.
* In §§4–5 formal duplications, regular substitutions, dependency radii, the computed ordinary threshold and the query at $r(\mathrm{id}_T)+1$ retain the [same finite constructions](../modular/science.md#finite-computations-shared-by-the-decisions). At level one the supplied separation procedure is queried on $L_p(E)$ from $L_q(E)$ in that order. Inseparability is required. Higher direct tests use nonemptiness.
* In §6 the [modified tests and termination proof](../modular/science.md#arbitrary-trees-and-the-proof-of-termination) retain the bounded search for replacements and the unrestricted ordinary sources. Compression attaches at vacant levels or to a singleton. The uniform size bound and actual finite family remain existence witnesses. The computations still use increasing radii and stabilization. Both algorithms restore copies, restrict vertices and project to the supplied monoid. The [applications to pairs and stars and inherited sources](../modular/science.md#applications-and-inherited-sources) are unaffected.

## Check of the integrated revision

The [503-line source](../../paperman-xii.tex) has SHA-256 `e7ef9157b585e6e889094dfedf1ab7b14b751adaaa756323eb22d04de875fc46`. I regenerated the [unified diff](paperman-xii.diff), SHA-256 `4ce00b0fae87599ca16324503099f9ad631771170de114d797f5b9e039aa6826`, with GNU diff under the recorded path labels. It matched exactly. Applying the recorded patch to [the frozen source](baseline.tex) reproduced the revision byte for byte. The text before Lemma 3.2 and after the proof of Corollary 3.3 is identical. The six sections and 46 distinct labels remain. All 78 references resolve, including the added reference from Corollary 3.3 to Lemma 3.2 for the hypotheses on $R$.

* **Lines 239–246.** At fixed $j$ the minimal partition bounds the number of extracted sequences. The proof explicitly splits the label over the limiting factorization of $y$. Singleton limits already contribute permitted labels. Splitting the blocks of length two ensures every other block has a nonempty interior. The second extraction retains the contexts and a fixed offending label as required by closedness.
* **Lines 248–257.** The descriptions of both kinds of pairs are byte-identical to the baseline. The argument at 254 fixes the label coordinate and the finite observations before quantifying over all sufficiently large $j$. At 256 the same $j$ works at every depth. The two ends in $X$ justify the application to all of $y$. The last sentence distinguishes the common $\lambda_j$-image of the original factors from agreement of the replacements on the prescribed coordinates. The binary split, $\lambda_j(z)=e$ and convergence by increasing finite tests follow from the [induction above](#generators-above-a-product).
* **Lines 259–304 and §§2, 4–6.** The sole invocation of Corollary 3.3 is at 286. I checked both cases at 288–292, the count at 299–303, the [uses of Attachment and the decisions](#algorithmic-status), and the [updated inventory](inventory.md). All still apply with the same hypotheses.

The [historical comparison](comparison.tex), SHA-256 `c7c18f4b243abe9bec4b6f0779f4204b9b111488e52b59efc5a648380e351156`, uses the [structured note](../modular/baseline.tex) with MD5 `ad97b7db4a82dbe9edcbbf9901ec11bb` recorded at [its delivery](../structured/README.md#delivery). I compared both columns with their respective sources. The earlier Lemma 3.3 and Theorem 3.2 and the current Lemma 3.2 and Theorem 3.1 agree exactly after restoring the forest displays to one line. The earlier §3 requires continuity in its opening convention at line 223. The current theorem states this hypothesis explicitly and has been unchanged since the immediate baseline. The comparison preserves both depth index names and the common scope of $H$.

**Scientific verdict.** The integrated revision passes the expert-note check for these two passages and their affected dependencies. No mathematical gap remains in this change. The [existing checks of external results](../modular/science.md#applications-and-inherited-sources) and the [forest bound](../modular/science.md#the-extracted-repeated-factors) carry forward. This assessment concerns the specified sources and their mathematical content.

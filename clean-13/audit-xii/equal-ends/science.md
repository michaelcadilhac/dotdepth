# Paperman XII · Equal ends and direct induction

[Brief](PROJECT-BRIEF.md) · [Baseline](baseline.tex) · [Previous scientific record](../direct-induction/science.md) · [Previous inventory](../direct-induction/inventory.md)

## Decision before editing

The proposed passage (SHA-256 starting `68865f8d`) can replace Lemma 3.2 through the proof of Corollary 3.3 in the expert note (`e7ef9157`). Equal ends now concerns one closed set meeting every factorization. Its only application recovers the [previous assertion about labels](../direct-induction/science.md#equal-ends). The hypotheses on $R,K$ move to the corollary. Both kinds of pairs and the direct induction remain valid.

## Equal ends

Use the closed submonoid $H$ of §3. A factor $v$ of $y$ satisfies $y=\ell v r$ in $H$, allowing unit contexts. Take closed $X,F\subseteq H$ and $y\in\overline{X^+}$. Thus $X$ is nonempty. Suppose every nonempty finite factorization of $y$ in $H$ contains a piece in $F$.

Fix $j$ and approximate $y$ by nonempty products over $X$. A shortest partition of each product into blocks with equal first and last $\lambda_j$-images has at most $|\lambda_j(H)|$ blocks. Equal end images in two blocks would allow joining both and everything between. Split each block of length two into singletons. The number of blocks at most doubles and every longer block now has a nonempty interior.

On a subsequence fix the number and kinds of blocks. Extract simultaneous limits of singleton elements, ends and interior products. Multiplication preserves these limits, giving a factorization of $y$ with a piece in $F$. A singleton gives the result at once by closedness of $X$. Otherwise for each $j$ we obtain

$$
y=\ell_j p_j z_j q_j r_j,\qquad
p_j z_j q_j\in F,\quad p_j,q_j\in X,\quad
\lambda_j(p_j)=\lambda_j(q_j),\quad z_j\in\overline{X^+}.
$$

As $j$ increases, extract the five limits together. In each fixed coordinate the ends eventually agree. Hence $y=\ell pzp r$ with $p\in X$, $z\in\overline{X^+}$ and $pzp\in F$ by closedness. The block bound need only hold at each fixed $j$.

## Recovering the label product

Fix $y,X$ as above. Let $A_y$ consist of the labels in $R(v)$ over all factors $v$ of $y$ of the two indicated forms $p,pzp$. If $b\in R(y)\setminus A_y^+$, take

$$
F=\{w\in H: R(w)\setminus A_y\ne\varnothing\}.
$$

For every $y=w_1\cdots w_m$ with $m\ge1$, exact multiplication splits $b=b_1\cdots b_m$ with $b_i\in R(w_i)$. Some $b_i$ lies outside $A_y$, so this same $F$ meets every factorization. For a converging sequence in $F$ fix one label outside $A_y$ on a subsequence by finiteness of $K$. The closed graph preserves that label at the limit. Equal ends therefore gives an indicated factor in $F$, contradicting the definition of $A_y$.

In the [direct induction](../direct-induction/science.md#generators-above-a-product) the ternary node has $X$ closed by the depth sublevels and the prescribed idempotent image $e$. Adjoining its two ends to products approaching the middle gives $y\in\overline{X^+}$. Every indicated $p$ divides $x$ and has smaller depth. Induction supplies labels in $R(p)$. The uniform choice of $j$ supplies the others since $\lambda_j(z)=e$ on $\overline{X^+}$. The factors need not multiply to $y$. In the order witnessing $b\in A_y^+$ the replacements multiply to label $b$ and agree with $y$ on the fixed coordinates by idempotence. The [distinction between those coordinates and the finer projection](../direct-induction/science.md#two-restrictions-on-alternative-arguments) persists.

## Algorithmic status

The sole application of Corollary 3.3 in [Failure of attachment](../direct-induction/science.md#failure-of-attachment-and-the-bound) takes $K=K_S^n$. For a pair of the second kind the list $b$ is fixed throughout the sequence. At each term all its entries split at the same two cuts. Thus the argument with $2n$ flanks and the bound $C=N2^N$ per shape carry over. The set $F$, label factorization, choice of $j$ and forest serve only in the proof. Neither procedure needs to compute them. The [algorithmic record](../direct-induction/science.md#algorithmic-status) retains the fixed base, supplied separation procedure, computed ordinary radius, modified tests and stabilization for arbitrary trees, and projection to the supplied monoid.

## Verification of the integrated revision

The [TeX](../../paperman-xii.tex) has SHA-256 `d10659190e729a6c148bf186926841f8d8deb80979d7bd8d8e197cf468a3b188`. Regenerating the [diff](paperman-xii.diff) reproduced it exactly. Applying it to the baseline reproduced the 507-line revision byte for byte. Lines 239–261 contain the approved passage. Everything before the lemma and after the proof is unchanged. All 77 references resolve among 46 labels.

* Lines 243–245 keep the contexts in the second extraction. At 254 a sequence of violations with increasing $j$ gives a single offending label on a subsequence and the same idempotent limit in both positions. This proves uniform agreement on the fixed coordinates before depth induction. Lines 256–260 use the single closed condition above. Applying the induction at $x$ on successive initial segments yields the asserted limit.
* At 290 exact multiplication of the list map follows by splitting every entry. A missing pair forces a missing generator by closure under products and limits. Lines 292–307 retain both cases and the same multiplicity argument. Completeness still attaches reduced copies, actual comparisons attach at fresh levels or with distinct lower labels, and compression attaches at a vacant level or to a singleton. These uses preserve the hypotheses for both decisions.

The two passages and affected dependencies pass the expert-note scientific check. No missing inference or open mathematical obligation arose in this change.

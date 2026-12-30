# Paperman XII · Minimal partition in the factorization proof

[Brief](brief.md) · [Frozen source](baseline/paperman-xii.tex) · [Previous scientific record](../simultaneous-generation/science.md) · [Finite coordinates](../factorization/science.md#the-factorization-theorem)

## Before editing

The baseline has SHA-256 `174fc60ac6b96b079f44e4208a345ae33d1839ada43c2d52075611354fd8eace`. The proposed replacement for lines 184–188 concerns the case of at least three children in the proof of the profinite factorization theorem. The statement at 173–179, the setup at 182 and the [application to simultaneous generation](../simultaneous-generation/science.md#simultaneous-generation) remain in force.

Let $H$ have the separating finite coordinates $\lambda_j$ of line 165, with each $\lambda_{j+1}$ refining $\lambda_j$. Let $G$ contain the identity, be closed under limits and generate $H$ under products and limits. The morphism $\beta$ is continuous with finite image. Each $R(y)$ is a nonempty subset of a finite monoid $K$, memberships are closed under limits and $R(xy)=R(x)R(y)$. As in the [previous proof](../simultaneous-generation/science.md#profinite-factorization), use finite Simon on words over $\beta(G)$, retaining the underlying generators. Every $v\in H$ is a limit of products of generators matching successive $\lambda_j(v)$.

### Comparing the limits of the ends

At a root of arity at least three fix the common idempotent $\beta$-image $e$ on a subsequence. Each child is represented by its product $y\in H$. We need the two ends of each long piece to have comparable $R$-values after taking limits. For each $y$ consider

$$
 A_j(y)=\bigcup_{\lambda_j(t)=\lambda_j(y)}R(t),\qquad
 \mathcal C(y)=\{A_j(y):j\ge1\}.
$$

The sets $A_j(y)$ decrease under inclusion. Thus $\mathcal C(y)$ is a chain, with repetitions discarded. There are only finitely many such chains since each is a subset of the power set of $K$. If $y_n\to a$, fix $j$ by finite transfer at $a$ for $R$. Every member of the $\lambda_j$-class contributes a subset of $R(a)$, and $a$ contributes $R(a)$ itself. Eventually $A_j(y_n)=A_j(a)=R(a)$, so $R(a)\in\mathcal C(y_n)$. The precision may depend on the limit.

Partition each list of children into the fewest nonempty consecutive pieces whose first and last children have equal chains in each piece. Singleton pieces give one such partition. If two different pieces used the same chain at their ends, the interval from the start of the first to the end of the second would itself be an admissible piece. Replacing that interval by one piece would contradict minimality. Thus every partition chosen this way has at most $p=|\{\mathcal C(y):y\in H\}|$ pieces.

Fix the number of pieces and the three length alternatives $1,2,\ge3$ for each on a subsequence. Extract simultaneous limits of their ends and of the products of all nonempty interiors. For one long piece let the ends tend to $a,b$ and the interior product tend to $z$. In each sufficiently late list the common chain of the ends contains both $R(a)$ and $R(b)$ by the two fixed-precision arguments. The chain itself may vary. Hence the two sets are comparable. Take $d$ to be the end with larger value, either in case of equality. Then

$$
 R(azb)=R(a)R(z)R(b)\subseteq R(d)R(z)R(d)=R(dzd).
$$

The nonempty interior has image $e$ since every child does and $e^2=e$. Continuity gives $\beta(a)=\beta(z)=\beta(b)=e$ and identifies $azb$ as the limit of the piece.

### Uniform depth and later uses

For products with Simon height at most $t$, the limits admit decompositions of height at most $pt$. Count leaves at zero. The leaf case follows from closure of $G$. At a binary root extract limits of the two children, giving height at most $p(t-1)+1$. In the partition at a root of larger arity each endpoint comes from height at most $t-1$. A singleton needs only induction. Two children take one binary step, and a longer piece takes one step by the calculation above, ignoring the depth of $z$. Joining all pieces costs at most $p-1$ further binary steps. This proves the bound. Simon gives a uniform bound for $t$. Taking least heights gives depth zero exactly on $G$ and strict decreases at both ends.

The argument replaces successive cuts made after choosing limits by a finite partition chosen before taking limits. Its bound uses the number of chains. At lines 210–226 only the existence of a decomposition with smaller ends, the common idempotent image and the inclusion for one end $d$ are needed. Transfer still provides one $h$ for all three factors and takes the whole tuple from $d$ to $h$. The number of pieces enters neither the bound $C=N2^N$ nor the algorithms. The [earlier verification](../simultaneous-generation/science.md#verification-of-the-written-revision) covers tree attachment and the decisions.

The proposed change is justified at the expert-note stage. The following check covers the written revision.

## Verification of the written revision

Applying the [diff](paperman-xii.diff) to the frozen source reproduces the [revised source](../../paperman-xii.tex) at SHA-256 `6015fcf4fe2e779fe4196f8c68e076ac3d12f367ba8a5f832b6d013775a3a32c`. The only change replaces baseline lines 184–188 by lines 184–192.

At 184–188 the nested classes of 165 give a chain of subsets of $K$. Transfer at $a$ gives equality of one union with $R(a)$ since $a$ belongs to its class. At 190 minimality excludes two pieces with the same end chain even if other pieces intervene. Thus the number of chains bounds the number of pieces before extraction. At 192 each late common chain contains both limiting values. Their comparability suffices by multiplicativity. The interior is nonempty in every piece of length at least three, so its product has the common idempotent image. Only the two ends require induction. The height calculation above applies, giving the bounded least depths and both strict decreases required at 176–179.

At 214–222 the theorem applies to the refinement for $R,Q_{2n}$ with $R$ supplying the chains. The chosen $d$ has smaller depth and the same $\beta$-image as the middle. Thus the inclusions at 220 and transfer of all $2n$ entries at 230 remain valid. The tree application at 233–241 keeps $C=N2^N$ and the same word when repeating an old merge. At 289 attainment applies successively to fresh types at the prescribed representative. At 405 and 414 it applies at a deleted level and to a singleton. The decisions at 347–349 and 420–422 require no computation of the partition or its bound.

The revised proof and these dependencies pass the scientific check at the expert-note stage. No substantive objection remains.

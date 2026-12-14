# Optional proof of finite approximation by deleting an insertion

Claim for independent review. One may prove the finite approximation lemma of clean-6 with just the same deletion argument as the new evaluator. There is no need to select nested refinements indexed by ranks of sets. The subgroup restriction in the extension is allowed.

Fix a closed submonoid $Q$ of $\widehat{A^*}\times L\times 2^H$ stable under insertion in the last coordinate, for fixed permissible middles $m$ at $h$. For each $m$ the set of such $h$ must be closed. For an onto finite morphism $a$, start from the image of $Q$ on replacing words by their $a$-images. Take the least submonoid containing this image closed under strict insertions for $F$ in a set $J$ of eligible idempotents. Use the same insertion rule at $a(h)$ if $h$ permits the middle. The output word coordinate is $a(h)^\omega$. Pull the result back to profinite words and call it $Q_a^J$. Show

$$
                          Q=\bigcap_a Q_a^J.
$$

For full $J$ each such enlargement is stable and recognizable. Only existence is needed. Neither $Q$ nor the set of words permitting a middle is assumed effectively given.

## Proof

Order the morphisms by refinement. For every fixed $J$, refinement decreases $Q_a^J$. Indeed the homomorphism from the finer monoid to the coarser one preserves the initial pairs and sends legal insertions to legal insertions. The image under this map of a finer computation is contained in the coarser result. Each $Q_a^J$ contains $Q$. We prove the reverse inclusion for their intersection by induction on $|J|$.

Fix a finite morphism $b$. It is enough to show that for all sufficiently fine $a$ refining $b$, the image of $Q_a^J$ under $b$ is contained in the image of $Q$ under $b$. Indeed finite morphisms separate every excluded pair from the closed set $Q$. The initial pairs already have the desired property. Since the image of $Q$ is a submonoid, it remains to consider each type of strict insertion generator, with fixed input $t=(l,F)$, $F\in J$, and middle $m$.

By deletion on the finite monoid, the representatives permitting this generator are exactly the members of the closed set
$$
 U_a=\{h:t\in Q_a^{J\setminus\{F\}}(h),\quad h\text{ permits }m\}.
$$
Here $Q_a^{J\setminus\{F\}}(h)$ means membership of $t$ at the image of $h$. One representative permitting $m$ suffices, even if other words with this image do not permit $m$. The consequent has value $r=(l^\omega,F\cup F\{m\}F)$ over $a(h)^\omega$. Thus any such generator projecting outside the image of $Q$ under $b$ has a source in
$$
 U_a\cap\{h:(b(h)^\omega,r)\notin (b\times\mathrm{id})(Q)\}.
$$
The latter condition is recognizable. The intersections are decreasing under refinement and have empty total intersection. Indeed the induction hypothesis would give $t\in Q(h)$ at a common source, and stability would give $r\in Q(h^\omega)$, a contradiction. By compactness one refinement makes the intersection empty. Join the refinements for the finitely many generator types. This proves the step and includes the empty case, where there are no insertions.

For agreement at any one word, join refinements excluding the finitely many unwanted values at that word. At full $J$ stability holds for actual words by projection and pullback. Thus the result suffices as the finite approximation used in the forest. The proof uses the elementary implication $F\notin EGE$ for $E=2^H$ and $G=F\cup F\{m\}F\ne F$, exactly as in the finite evaluator.

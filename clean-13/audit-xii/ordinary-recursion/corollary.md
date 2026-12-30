# Optional recovery of the root-language theorem

The direct procedure needs no depth-indexed languages. The two guarantees of [the current Theorem 6.3](../premise-middle/final/paperman-xii.tex#L385) can be recovered separately if desired. Use the original statement's targets and ordinary sources, with the fixed augmented morphism.

For each $n\ge0$ let
$$
H_n(t)=\mu^{-1}(t(r))\ \cap\
 \bigcap_{\substack{f:U\to T\\ |U|\le n}}
 L\bigl(\operatorname{red}(t\circ f)\bigr).
$$
Here $r$ is the target root, $L$ is the [ordinary recursion](ordinary.md), and reduction is applied separately to each projection with its tree. The intersection runs over tree maps from normalized ordinary trees rooted at zero, up to ordered isomorphism. There is no source multiplicity bound. The first term denotes a language of finite words. These finite intersections are effective and decreasing.

If $t\in D_T(u)$, pull a realization at $u$ back to each source, then restrict to the reduced tree. The root stays $u$. Completeness and ordinary persistence put $u$ in every corresponding closure. For a finite family of regular languages take the product of their recognizing morphisms. Finite approximants to $u$ eventually agree with $u$ under this product, so $u$ belongs to the closure of the intersection.

Conversely, for $n\ge|U|$ and $w\in\overline{H_n(t)}$, ordinary recovery for the factor indexed by $f$ gives a realization of the reduced projection. Restore the deleted copies without changing its root. This gives exactly the assertion about $t\circ f$ and (1). Thus $r(f)=|U|$ suffices **for this new family**. This gives no such estimate for the update printed in §6.4.

For rejection the specific traversals from Lemma 8.1 suffice. Neither the intersections nor this corollary are needed in that algorithm.


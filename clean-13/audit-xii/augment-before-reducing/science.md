# Paperman XII · Augmentation before reduction

This [expert-note check](PROJECT-BRIEF.md) continues [the last revision](../lifting-toolbox/science.md) at [a0591b548b50](baseline/paperman-xii.tex). It supersedes the order of [the two reductions](../ordinary-direct/science.md#inputs-reduction-and-output) and the references to a lift of a finite map in the earlier records.

## Input and output

For the input $\mu_0\colon A^*\to M_0$ compute $\mu=(\mu_0,\eta)$ onto its image $M$ once, closing the unit and letter images under multiplication. Write $\pi$ for projection onto the first coordinate. For the original tree $T_0$ and its normalization $T$ at level zero,
$$
\{\mu_0\circ\xi\mid \xi\text{ realizes }T_0\}
=\{(\pi\circ t)|_{V(T_0)}\mid t=\mu\circ\zeta,\ \zeta\text{ realizes }T\}.
$$
Every $\xi$ extends and every $\zeta$ restricts by [Lemma 3.3](baseline/paperman-xii.tex#L157). Each profinite word has its image in $M$ by eventual agreement. One realization supplies both coordinates at every vertex, preserving the common root in the covering application.

Enumerate all full maps into $M$ on $T$. Reduce each separately by [Lemma 3.5](baseline/paperman-xii.tex#L170), comparing both coordinates. Two sibling leaves can have distinct values over one first coordinate. Reduction can therefore keep more copies than before. Restriction preserves a realization, and copying survivors in reverse deletion order restores every prescribed pair. Keep the full map on success since original vertices may have been deleted. The set above gives exactly the output of Theorems 3.2 and 7.1, including for a nonsurjective input morphism.

## Computation and dependencies

* The [finite-coordinate argument](../x1-agreement/science.md#finite-data-and-the-varying-base-search) fixes the table and letter images of $\eta$ for the base, independently of $k$. Either separation procedure works with supplied $\eta$ for varying bases. With base separation and the exact class count, enumerate onto morphisms with that many idempotents and test each fibre against its complement. Powering preimages gives surjectivity from idempotent classes and the count gives injectivity. The distinguishing syntactic product onto its image passes. The product with $\mu_0$ inherits $(*)$ from $\eta$, as required for [idempotent insertion](../ordinary-direct/science.md#the-realization-for-one-branch-and-the-contextual-identity). Lifting for profinite words and cuts is unchanged.
* Use $K_S=M^{V(S)}$ throughout both tests. Reduced restrictions have at most $|K_S|$ copies of $S$, enough for attachment. Targets including unreduced premises allow $|K_S|2^{|K_S|}$ copies. Full candidates and ordinary traversal sources need no bound. For reduced ordinary inputs the [recursion](../ordinary-direct/science.md#the-two-calls-and-their-meaning) decides realizability by nonemptiness of $L(t)$. [Traversal tests](../ordinary-direct/science.md#traversals-and-rejection) reduce each pullback afresh under the same morphism.
* In the [general algorithm](../ordinary-direct/science.md#the-general-positive-test), failure of a traversal eventually rejects every unrealizable restriction. Every realizable reduced restriction is generated and passes with a [sufficient set of pairs](../ordinary-direct/science.md#sufficiency-and-consequences). The algorithm enumerates finite sets and checks them with the input. In both algorithms the level-one checks require a negative answer to separation of the premise language from the comparison language by $\mathcal V$ or $\mathcal W_1$. The size bound for a sufficient set and generation witnesses serve only in the proof. Uniformity in $k$ for the fixed base is preserved.

## First integrated check

The [patch](reading/changes.diff) at 28edde35ec66 applies with zero fuzz and reproduces [the source](reading/paperman-xii.tex) at 8908e7284488. All 166 references resolve among 68 unique labels. The text extracted from pages 6–7, 10, 12 and 15 of [the PDF](reading/paperman-xii.pdf) at 068adccfa250 confirms the revised procedures and references.

* [Section 6.1](reading/paperman-xii.tex#L351) keeps the choice for the fixed base and the two alternatives for varying bases. Lines 371–377 give the equality of projections for the same realization, switch to the product image, reduce each full map in both coordinates, then recover the output above. In [ordinary recovery](reading/paperman-xii.tex#L503) and [general recovery](reading/paperman-xii.tex#L686) the premise roots retain the same idempotent image in both coordinates. Thus $(*)$ applies to the product and its rotation in each insertion.
* [Section 7](reading/paperman-xii.tex#L533) tests the reduced ordinary restriction. [Section 8.1](reading/paperman-xii.tex#L558) tests the fresh reduction of each traversal under that same morphism. [Section 8.4](reading/paperman-xii.tex#L637) restarts at $n=1$ for each reduced input, testing the pair conditions and the input condition with one $E$. [The proof of Theorem 3.2](reading/paperman-xii.tex#L761) uses reducedness for generation and returns all projections under the given morphism. The ordinary and bidirected edges and the covering stars thus retain their original accepting sets.

The scoped scientific check passes. All remaining uses of lifting concern profinite words or cuts.

## The convention on the morphism

The [second patch](wording/recheck.diff) at e7b312df0b66 applies with zero fuzz to the first reading and gives [17e6d1933fb6](wording/paperman-xii.tex). All 167 references resolve among 68 unique labels. I checked the revised passages in the text extracted from pages 6–7, 10, 12 and 14–15 of [the PDF](wording/paperman-xii.pdf) at 9fcf8ad65aa7. The change in §8.7 concerns pagination only.

[Lemma 6.1](wording/paperman-xii.tex#L358) separates the exact-count search from the use of a supplied $\eta$ with either oracle. [Lines 371–377](wording/paperman-xii.tex#L371) reduce the problem to morphisms satisfying $(*)$ by taking the product onto its image. The algorithms for such a morphism return $M$-valued maps restricted to the original vertices. On the product this compares both coordinates at every reduction. Only the caller forgets the second coordinate. No step tests $(*)$.

Surjectivity is needed in the exact-count search. The algorithms work for any finite $\mu$ satisfying $(*)$. For each $u$ the [diagonal in Lemma 4.2](wording/paperman-xii.tex#L229) has value $\mu(u)$, obtained by products and limits of diagonal letters and the unit, with assembly at a common representative. Unused elements of $M$ can enlarge $K_S$, both bounds and the finite searches. Each value on a deleted copy also occurs on its survivor. By eventual agreement no profinite word has a value outside $\mu(A^*)$. Hence [Theorem 6.2(ii)](wording/paperman-xii.tex#L389) and [Lemma 8.8 for a checked set of pairs](wording/paperman-xii.tex#L673) exclude acceptance of any map with such a value. [Idempotent insertion](wording/paperman-xii.tex#L503) uses only $(*)$ and equality of images for the morphism. The preceding correctness and termination checks apply unchanged. No scientific issue remains in scope.

## Final check

The [layout patch](final/recheck.diff) at 94628c935341 applies with zero fuzz to 17e6d1933fb6 and gives [efa559955180](final/paperman-xii.tex#L733). It replaces the samepage environment with a page break before §8.7. The only change in the extracted PDF text is that the heading and opening sentence move from page 14 to [page 15](final/paperman-xii.pdf#page=15) of 78583c7d77ee, where Lemma 8.12 begins. All 167 references resolve. The scientific check above applies to the delivered revision.

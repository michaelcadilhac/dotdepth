# An effective seam test for eliminating a rank binder

[Finite checks](../../experiments/sigma4_rank_seams.py) · [Tests](../../experiments/test_sigma4_rank_seams.py) · [Earlier one-J transfer](sigma4-rank-limit-j-transfer.md) · [Rank implementation](sigma4-rank-limit-implementation.md)

This extends the cut-preserving replacement to arbitrary finite observers, including groups. It gives a decision test for a **particular replacement construction**, with a sharp refusal on the recursive gate. It is not a test for ω reducibility itself. Unless stated otherwise the required outputs are all selected level-four comparisons among token expressions. The replacement is a substitution on the tokens and therefore keeps every displayed product of them.

## Finding exactly the unbounded adjacencies

Fix a finite endomorphism h on I, allowing erasures. For each ordered pair (i,j), track the vector c_n of its adjacent occurrence counts in h^n(a) for every a. Also store the vector b_n of first and last tokens, or the empty flag. The update is

    b_(n+1) = f(b_n),       c_(n+1) = A c_n + g(b_n),

where A counts letters in the h-images and g counts matching seams between consecutive nonempty images. Find a<b with b_a=b_b and c_a≤c_b coordinatewise. This terminates by Dickson's lemma. Then c_(b+r)−c_(a+r)=A^r(c_b−c_a). If this difference vanishes at r=|I| the full state repeats. Otherwise a positive path from the support of the difference reaches a directed cycle in the incidence graph (edges from a coordinate to coordinates using it). Positive paths of every length then exist, so the increments along consecutive steps of length b−a stay nonzero and nonnegative. The total count is unbounded. Unboundedness of the whole vector is equivalent to unboundedness along factorial stages, since a bounded infinite subsequence of full states would contain a repeated state. Call the resulting finite set of unbounded pairs U.

Consider the following simple transfer test. Partition tokens into colors constant on all permanent edges at levels 2,3,4. Some colors may compress a consecutive run to its two endpoints. For a compressible color require the eventual factorial actions m(i)=lim ασh^(n!)(i) within it to satisfy

    x²=x,        xyz=xz       for all x,y,z in that color.

All other colors are atomic and retain every occurrence. Require uniformly bounded numbers of monochromatic compressible runs plus atomic occurrences in each expanded token. This is equivalent to every pair in U having both endpoints in a common compressible color. Indeed there are only finitely many ordered pairs outside U, each contributing boundedly many seams, and the converse is immediate. Hence the coarsest obligations on color membership are obtained by merging the endpoints of all permanent level-2/3/4 edges and all pairs in U. Test the two identities on every resulting component meeting U. Any failed identity remains failed after more mergers. If all pass, leave the other components atomic. This decides existence of the specified scheme. The function `profile` implements it.

For each compressible color the identities imply that the action of a product of length at least two equals that of its first and last letters. The [cut-preserving padding proof](sigma4-rank-limit-j-transfer.md#preserving-every-token-product-cut-by-common-padding) applies with these colors as the runs and atomic occurrences as singleton runs. Equivalently, in the connector version below take e to be any action in that color, take u=v=1, and declare all within-color pairs absorbable. The absorbable relation here is transitive, so the joint level-three and level-four conclusion holds. The whole observer need not be aperiodic.

## Directed connector version

Choose a finite labeling λ of tokens constant on all permanent edges of levels 2,3,4. A component consists of some labels, one idempotent e, and two connector actions u_C,v_C for each of its labels C. Components are disjoint. Give actual finite raw word representatives of the actions. Declare a set of directed **good** label pairs within components, covering every pair of U after labeling. For every token i of any represented label C and each good label pair C,D require

    m(i) u_C e v_C m(i) = m(i),
    e v_C m(i) m(j) u_D e = e       for all i,j with labels C,D.

Tokens at unrepresented labels remain atomic. The function `verify_connectors` checks these hypotheses, raising an exception on failure. Its Boolean return value records the additional transitivity test for the mixed conclusion. A false return after successful verification still permits the level-four transfer. One can decide existence by finite enumeration of partitions, label pairs and representatives in the finite image. The code checks supplied choices for this more general version.

**Theorem.** Under these conditions every finite family of level-four outputs of a zero-offset rank binder admits jointly a substitution of products and ω-powers of its existing seeds and finite raw words, keeping all its token actions, products and these comparisons. This also holds for a family mixing levels three and four if the good relation is transitive. An alternative sufficient condition for mixed transfer is that the full rank proof remains legal after replacing seeds by the single labels λ, including all permanent level-one edges and any growth requirements.

**Boundary checks.** Put β=σh^N for one sufficiently late whole-phase N, as in the [reduced game](sigma4-rank-limit-j-transfer.md#phases-and-the-reduced-game). Every β(i) has action m(i). All expansions of each fixed expression have boundedly many bad seams, since each non-good token pair is outside U. A run is a maximal interval with all adjacencies good. Run membership need not be an equivalence on token names. The number of bad seams up to the uniform bound is detected by BΣ₂ tests for disjoint or overlapping ordered adjacent pairs. For transitive goodness the same count is BΣ₁ by the scattered-pair proof in the earlier note. End labels, including the first and last label of every nonempty exterior, are preserved already by positive Σ₂ tests.

Apply the shifted game with λ as seed, dropping the original level one. Old level four gives the necessary BΣ₂ tests and old level three gives BΣ₁ and the positive endpoint tests. Under the alternative full-label hypothesis one can instead keep all levels. At a sufficiently deep common whole phase t, every matched token of h(A)→h(B) has descendants matched pointwise by permanent paths, with identical labels. Its exterior intervals after t−1 further expansions have the stated rank games and hence the required observations. Extending by equal partial descendant blocks proves the same at each individual descendant cell. Empty blocks have no cells to match. Emptiness of the full endpoint words agrees by the game. Thus every start and end of a run of h^t(A) has a permanent path at the appropriate level to the corresponding start and end of the same ordinal run of h^t(B). The proof applies to every required edge at one depth. The boundary conditions can also be searched for directly through whole phases, since the games guarantee eventual success.

**Padding.** In each component form the finite list of raw seam words

    w = v̄_C β(i) β(j) ū_D

for every good label pair C,D and every such i,j. Bars denote the chosen finite representatives. Let E₁ be the ω-power of the concatenation of all ē w ē and one copy of ē. Its action is e, and E₁ w E₁ agrees with E₁ on BΣ₁ by the full-support scattered language. Inductively put E_l equal to the ω-power of a listing of all E_(l−1) w E_(l−1), including E_(l−1) itself as an extra block. Its action is e by the inner connector equation. The [neutral padding lemma](sigma4-pointlike-substitution.md#padding-a-verified-library-to-raise-its-common-type-by-one-level) gives E_l w E_l ≡_{BΣ_l} E_l exactly as in the earlier proof. The extra block also handles the empty seam list.

Replace each represented cell i by β(i) ū_C E₄ v̄_C β(i). This maintains its action by the outer equation. Leave each unrepresented cell as β(i). Inside a run the two adjacent pads enclose precisely a listed seam word, so the whole run is BΣ₄-equivalent to

    β(first) ū_first E₄ v̄_last β(last).

This includes represented singletons. The two exterior labels prescribe the same connectors and the same component on the matching run. An unrepresented cell is always a singleton and matches an unrepresented singleton. The boundary permanent paths give the actual comparisons between the β factors by expanding the seed proofs N times. Thus products and BΣ₄ bridges give every desired comparison. Assign to each original token its entire padded h^t expansion. This is a simultaneous substitution with the required actions. No internal token cut has been discarded.

## Scope and executable falsifier

For a two-state flip g, take h(A)=ABA and h(B)=BAB with both seed actions g. The only unbounded pairs are AB and BA. Neither eventual action is idempotent. The directed connector check succeeds with e=1, (u_A,v_A)=(1,g) and (u_B,v_B)=(g,1). The good relation consisting of those two pairs is not transitive. This exercises the level-four version on a periodic observer.

For the [recursive strict gate](sigma4-cyclic-rank-lift.md#a-strict-σ₄-instance) used in the tests there are eleven unbounded adjacencies. Among them is UV. The eventual transformations on U,V have ranks 6,5, respectively, where rank is the size of the image of the state set. A good seam there would force the rank of e to be at least 6 by the outer equation on U and at most 5 by the inner equation on UV. This is impossible whatever the labels, representatives, components and connectors. The same argument applies at any unbounded seam whose two eventual transformation ranks are different, using both outer equations. Thus even the full connector method provably cannot compile this diagram by its prescribed substitution. The gate has a separate genuine ω proof. Failure of the connector test is not a scalar counterexample to ω reducibility.

Reproduce from the nested project directory with

```sh
(cd experiments && PYTHONDONTWRITEBYTECODE=1 python -m unittest -q test_sigma4_rank_seams test_sigma4_rank_limits test_sigma4_equation_registers test_sigma4_joint_zones)
```

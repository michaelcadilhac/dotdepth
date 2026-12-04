# Stationary replacement for permuting token histories

The [parallel-component proof](sigma4-parallel-component-transfer.md) treats recurrent trajectories with no internal change of lane. Here the occurrence maps can permute lanes, including around a loop so that no grouping into positive powers restores that condition. The proof uses closed tours of a finite graph. It applies also to finite observers with groups.

## A padding lemma for paths

Let G be a finite strongly connected directed multigraph with at least one edge. Label every edge a:u→v by a raw ground ω-term W_a. At each vertex choose an idempotent ground word D_u. The weight of a walk is its list of edge labels, with the current vertex pad before, between and after the labels. The length-zero walk at u has just its pad.

Define new pads in stages. From the preceding family F, at each u choose any closed walk based at u visiting every edge, and let the new pad be the ω-power of its F-padded weight. Start from D and perform l stages. Then **all parallel walks padded at stage l agree on BΣ_l**. Fix one family of preceding pads at every step. The equivalence allows different choices of the final tours. Under a graph isomorphism we will transport all preceding choices exactly.

At stage one the powered tour realizes the full scattered language on the support of all edge and vertex words. Every padded walk has that same support and a full such pad. Inductively, write F_v for a stage-(l−1) pad. Use a macro alphabet consisting of the genuine edge blocks F_u W_a F_v and idle loops F_v at each v. Every nonempty composable macro word from u to v has the same BΣ_(l−1) type by induction and literal idempotence of the pads.

A level-l test is a finite union of marked products with BΣ_(l−1) gaps. Choose finite representatives of the finitely many blocks preserving the syntactic tests needed for the products and gaps. Prescribe the owner block and internal offset of each marked position, grouping marks with the same owner. Between distinct owners the gap test uses a fixed quotient of the original BΣ_(l−1) test on the intervening whole blocks. On composable words its truth for nonempty intervals is determined by the end vertex of the first owner and the start vertex of the next. The empty interval is checked separately. The two exterior gaps use the fixed endpoints of the whole walk. Thus the inverse test on this path domain uses only the ordered owner labels, whether consecutive owners are adjacent or separated, and whether the outermost owners are at the endpoints.

Replace every incidence of an F_v pad by arbitrarily many copies of the corresponding idle macro loop, which does not alter its raw product. Equivalently place arbitrarily long idle runs at the start and end and between the active edge blocks. A prescribed finite cluster of adjacent owners can contain at most one genuine edge. A cluster pinned to the start or end contains only idle loops at the specified vertex. Each unpinned cluster with a genuine edge can be realized at any occurrence of that edge if its adjacent loop labels fit the incident vertices. A cluster of idle loops must use just one vertex. These choices always have the required intervening spaces when made in separate tour copies; every vertex and edge occurs in a tour. A fully anchored word of bounded length is too short to match such a padded expansion. A test without owners is handled by the preceding-level hypothesis. Hence every parallel pair of new padded walks, each containing an arbitrarily large number of complete tours, has equal truth on the test. Use factorial approximations to each new pad and closedness to obtain the claim with fixed preceding pads.


## A class with nontrivial permutation around a loop

Use the [rank verifier](sigma4-rank-limit-implementation.md) with arbitrary previous permanent edges, finite or ground ω seeds and a nonerasing h. Group powers and advance seeds to β for the intended stationary observer m as in the [component reduction](sigma4-scc-rank-elimination.md). Denote the grouped expansion by g. The ordinary contextual checks transport to g by following owners and expanding their selected matches pointwise. Include the permanent edges at every level in an undirected equivalence on tokens. This defines classes C. On a class, all g-images have the same length and their letters at each offset belong to a common next class D. The offset gives a function f:C→D preserving each directed permanent relation, after taking its transitive closure.

Assume the following.

* The directed occurrence graph of the classes is strongly connected. Each g(i) starts and ends with i, has length at least two and all the offset functions are bijections.

**Theorem.** The full token diagram, including all its permanent comparisons, has a ground replacement preserving the finite actions and every product and comparison. The recurrence may permute the variants inside a class.

A history from C to D is a composition of offset maps, including the identity at C. Histories form a finite groupoid. For any history f:C→D there is a return g':D→C by strong connectivity, and g'f is a permutation. Composing the return with a suitable power of g'f gives the inverse of f. In particular all histories, including these inverses, preserve every directed permanent relation.

For base C use a column for every history f starting at C. The entries are β(f(i)) for i∈C. Write M_f for its action tuple. Take N_C to be the finite monoid generated by these columns of actions. Expanding any column by g gives a string of history columns, of product M_f by stationarity. The new histories are postcompositions of f with the individual offsets. Any history f' out of C can consequently occur in a sufficiently chosen expansion of f, by using f'f⁻¹. All M_f belong to one J-class in N_C. This class is regular since a product of at least two class elements lies in it.

Make a directed graph G_C whose vertices are these histories. For each one-step expansion of a vertex include an edge for every adjacent pair u,v in that expansion, directed u→v and labeled by the entire column β(u), namely the action-bearing word of the departing cell. Each expanded list starts and ends at its original vertex. Therefore the adjacency graph is strongly connected: it gives paths to and from every one-step descendant, which suffices by reachability of histories. Every adjacent product M_u M_v stays in the common J-class, since the whole expansion does.

At the identity vertex of each G_D choose an inverse n of M_id in the column monoid, so M_id n M_id=M_id. Use a word of history columns for n. The idempotent e_id=M_id n has a representative D_id given by the ω-power of the corresponding product word, evaluated coordinatewise. For a history f:C→D, precomposition with f sends G_D isomorphically onto G_C. It takes id_D to f, preserving the expansion lists including all edge occurrences. On action columns it is the bijective coordinate reindexing from D to C. Transport the selected inverse and pad to f, so e_f M_f=M_f and e_f is R-equivalent to M_f.

The padded transition from u to v has action e_u M_u e_v=M_u e_v in the common J-class, by R-equivalence and the adjacency product check. Any padded walk has product still in J. Indeed, after arriving at v the prefix product is L-equivalent to e_v by stability, so it accepts the next transition. A closed padded walk at v thus has action in the local group of e_v. Its ω-power has action e_v, at every stage of the tour construction.

At each stage choose a tour at each id_D and use its **literal transport** at every f:C→D. This is consistent under all further precompositions by associativity. It requires no invariant ordering of independently chosen tours. In particular a precomposition fixing the whole history f is necessarily identity by bijectivity. By induction on stages all pads at f are exactly the reindexed pads at id_D, as raw words in each coordinate. Write E_f for the four-stage pad.

For a token i in C put ρ(i)=E_id(i) β(i), using the i-th coordinate of G_C. Its action is m(i). Within each class, every column used to build a pad compares along all prior permanent edges by the pointwise property, so the resulting ρ still satisfies the permanent comparisons. For a growth token i, every column entry used in its coordinate is a descendant reached through a path of offsets. It stays in the invariant growth alphabet and has its common support. Thus the growth test on new seeds holds.

Expand id_C to f₁,…,f_k with f₁=f_k=id_C. Exact transport shows that ρ(g(i)) is the i-th coordinate of

    E_f₁ β(f₁) E_f₂ β(f₂) ⋯ E_fₖ β(fₖ).

All but the final β(fₖ) form the padded weight of a closed walk from id_C back to itself. By the path lemma it agrees on BΣ₄ with the length-zero padded walk E_id. Thus ρ(g(i))≡_{BΣ₄}ρ(i) for every i. The [stationary-seed criterion](sigma4-neutral-reset-rank.md#a-general-sufficient-certificate) proves all the ordinary comparisons at once.

This does not fit the fixed-lane assumption in general. Take one class with four tokens A₀,A₁,B₀,B₁, a permutation π flipping the subscript and all permanent edges from an A token to a B token at the chosen level. Set h(i)=i π(i) i. Pointwise compatibility holds. Every positive power of h contains both i and π(i) for every i. There is no choice of parallel lane names preserved at all positions of a grouped power. Prior comparisons can be supplied by two copies of each side of a strict ground inequality. The proof above treats the permutation without assuming their actions coincide.

The groupoid hypothesis is substantive. For a noninjective history, precomposition may have a proper image in the history graph. A transported tour can fail to visit all the edges needed by the path lemma. The [neutral reset family](sigma4-neutral-reset-rank.md) addresses some such cases by a different argument.

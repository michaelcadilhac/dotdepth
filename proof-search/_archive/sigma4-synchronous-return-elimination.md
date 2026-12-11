# Synchronous return elimination for arbitrary permanent token matches

The input is a finite [ranked token certificate](sigma4-ranked-token-matching.md) with one endomorphism h and one family of actual seed words β₀. Seeds here are ground ω-terms. In particular they may be finite. Permanent edges have genuine directed seed comparisons at the indicated levels, and their expansions compare by products and transitivity of permanent one-letter edges. The initial finite action is arbitrary and may have a transient and a period. We use the normalized zero-offset rule; the [offset-removal argument](sigma4-ranked-token-matching.md#eliminating-the-finite-rank-offsets) preserves the relevant factorial limits.

**Theorem.** For any finite observing morphism α, there is a single substitution ρ by ground ω-terms with the simultaneous factorial-limit actions of all the tokens and all their certified comparisons through level four. Consequently every token product uses literally the newly assigned factors, and all ordinary downstream product, power, polynomial and same-port inference steps can be retained. There is no restriction on crossing between components, noninjective variant maps, or the number of strata.

The construction replaces the points. It makes no assertion about additional equations specifying the old morphic points or their behavior under some other morphism. In particular a prescribed equation on a common prefix may prohibit every ground replacement. The endpoint theorem applies to the ranked rule specified above, not to arbitrary systems of equations. It gives no upper bound on the complexity of formulas separating regular languages, and does not assert that arbitrary genuine scalar pairs have such certificates.

## 1. What it is enough to construct

Use a finite observer synchronized with literal content, and take transitive reflexive closures of permanent edges at their respective levels. Each such edge expands to two strings of equal length, with corresponding tokens related by permanent paths. This follows because contextual products and transitivity of single-letter edges preserve that property. Take the undirected components of all these edges together as **variant classes**. On every class the expansion has a common length and at each offset all the children lie in a single variant class. Following the same address in every member of an initial class therefore gives a finite vector of tokens, one coordinate per initial member. We call this vector a column. All members of a column can be expanded together again.

Erase mortal tokens first, after advancing the seeds far enough to kill their entire contribution. In detail, choose N beyond the mortality threshold and the transients of both the observer tuple and the Boolean occurrence matrices of positive powers of h, divisible by their periods. Put β=β₀ h^N, and on the surviving tokens let g be the projection of h^N erasing mortal letters. An erased token will receive ε at the end. Permanent partners disappear together since all iterated lengths agree. Projection commutes with the induced expansions. The surviving g is nonerasing, and m=αβ has the intended limiting values with m g=m. The occurrence relation of g is transitive, and idempotent under composition. Enlarge the common grouping further if needed in the next paragraph. The advanced seeds still obey all permanent comparisons and growth hypotheses. In an invariant growth alphabet every advanced seed uses the same original raw support.

On the directed occurrence graph of **individual surviving tokens**, use strongly connected components. Call letters reachable from a component but outside it lower. A recurrent component S is one with a positive return. Its every member occurs in the expansion of every member of S. In such a component let f(i) and b(i) be the first and last S letters of g(i). By further grouping make both maps idempotent, simultaneously for all components: taking another power iterates these maps. Take the grouping large enough that a branching component has at least two S occurrences in every image. Indeed a component with two distinct members already has this property by Boolean stabilization. A nonbranching recurrent component is a singleton with one occurrence of itself. A nonrecurrent component is a singleton sent entirely to lower letters.

The original proof gives a valid rank proof on the projected, grouped expansion. Projection carries all ordinary matches on retained occurrences and their context rewrites, and the full-support growth alphabet has no mortal tokens. For grouping, an occurrence at a greater depth is matched by following its owner at the original step, then the identical offset through the pointwise comparable descendants. Exterior proofs can be expanded as well: one ordinary nonempty left expansion is compared by joining the two exterior derivations and the matched token; use ε→i at level one for empty sources if necessary. At higher levels a nonerasing proof cannot compare ε to a nonempty word because of the lower reverse. Products and transitivity preserve expansion compatibility. The growth rule persists. These are also the expansion checks of the offset normalization.

It now suffices to find ground ρ with

    αρ=m,       ρ(g(i)) ≡_{BΣ₄} ρ(i)  for every i,                      (1)

preserving the previous permanent edges and growth hypotheses. Run the grouped rank induction with ρ as seeds. Congruence makes every iterate equivalent on all represented tests to the unexpanded words. Thus the rank conclusions imply the ordinary comparisons on ρ itself. This is the [stationary-seed criterion](sigma4-neutral-reset-rank.md#a-general-sufficient-certificate). We will construct ρ by a common finite iteration of a modified expansion. The modification is made **on columns**, whereas its convergence is proved **on individual token components**.

## 2. A modified expansion synchronized on every variant class

For every token i belonging to a recurrent component S, trace its first-S ray in the expansion tree of g, each time taking the first child in S. Also trace the last-S ray. Trace these choices in the full column rooted at the variant class of i, using the same child offsets in its other coordinates. Each ray visits only finitely many distinct columns. Choose two occurrences of an identical column on that ray at distinct positive depths r and r+d. Do this once per indicated ray in the finite list, choosing the depth intervals strictly one after another. This is possible by taking a repeat sufficiently far out on the next infinite ray. Choose K larger than all selected depths by at least two.

Start with the full depth-K expansion forest on each class. At a selected ancestor the expansion through d additional steps has the form

    L · c · R

on columns, where c is exactly the ancestor column, at the selected descendant address. L and R are lists of columns. After expanding the subtrees below those lists to the common final depth, replace their concatenation about that descendant by

    (expanded L)^ω · (expanded c) · (expanded R)^ω.                   (2)

All selected operations are interpreted from the bottom up. The disjoint depth bands ensure that the lists at a marked band have no intervening marked ancestor in that band. Lower operations lie in subtrees of its depth-(r+d) columns. Thus the specification is unambiguous even if rays overlap, split or are identical. Write U(i) for the resulting ω-expression over the original tokens in coordinate i.

Two properties are immediate but important.

* The construction is pointwise along every permanent edge. On the two coordinates the same product and power syntax is used, and the leaves are permanently related by expansion. Thus if a raw tuple P respects the permanent comparisons then P U does as well. No identification of tokens merely agreeing in a column coordinate is required. Every permitted growth alphabet remains invariant at the level of the supports of these expressions.
* Each subtree at a letter i has m-value m(i). At a marked return this follows from x=a x b where x=m(i) and a,b are the values of the left and right lists. Indeed x=a^n x b^n for every n≥1, hence x=a^ω x b^ω. Bottom-up induction proves m U=m. The implication from x=a x b to x=a^ω x b^ω holds in any finite quotient in which the premise holds. At this point the premise is required only in m. It has not been established for β in other observers.

Define P⁰=β and Pⁿ⁺¹=Pⁿ U. All Pⁿ preserve the desired actions and the prescribed permanent edges. In particular all their supports are stationary. It remains to prove that the BΣ₄ types eventually stabilize under both U and the original g.

## 3. Induction on the actual occurrence graph

For each component we prove that Pⁿ(i) has eventually constant BΣ₄ type and that Pⁿ(g(i)) has that same type. Work from lower to higher components. At a given component choose a common depth after stabilization below, and write θ for the substitution of those fixed lower terms. Equalities in the rest of the proof concerning lower labels mean BΣ₄ equivalence. Such equivalence is a congruence for products and ω because every fixed level test is regular and its quotients remain at that level.

**Lower subtrees.** At this stage any full subtree rooted at a lower letter a, evaluated using θ on its leaves, has the type of θ(a), even when it contains any of the selected return operations. For an unmodified level this is the lower induction hypothesis θg≡θ. At a selected return use θ(a)≡θ(L) θ(a) θ(R) after evaluating the descendant subtrees, and use the identity from (2) in every relevant finite syntactic quotient. This proves the claim by induction on the finite subtree. In particular a transient singleton i already stabilizes: U(i) is built below its root from lower subtrees, and its type is θ(g(i)). There is no marked operation at depth zero.

**Exterior labels.** For a recurrent S write L_i,R_i for the lower-only prefix and suffix of g(i) before the first and after the last S letter. The corresponding prefix and suffix of U(i), evaluated on lower words by θ, are

    l_i = θ(L_i) θ(L_{f(i)})^ω,       r_i = θ(R_{b(i)})^ω θ(R_i).     (3)

The first and last S letters of U(i) are f(i), b(i). Interpret first, last and exterior parts of an ω-expression by its sufficiently large positive-power approximants. All that is used here is the fixed first and last S letter and the limit of the lower prefixes and suffixes.

Here are details of (3). Along the original first-S ray the successive lower left fringes have types θ(L_i), θ(L_{f(i)}), θ(L_{f(i)}),… by idempotence of f and evaluation of lower subtrees. A marked return encountered on this ray has a central descendant in S because its column repeats. If the marked left list contains S, the first S still comes through its first copy and the exterior is unchanged by repetition. Otherwise the central descendant is precisely the first S at the bottom of this band, and the whole left list has only lower letters. Its repetition raises the product of that band's fringes to ω. All bands are strictly below the first step, so that product is a positive power of θ(L_{f(i)}). The band selected for this very ray certainly has this second form. Thus at least one positive run of identical fringe types is raised to ω. The other finite powers are absorbed in all aperiodic observers. This gives the first formula, including the empty fringe case. The last ray gives the second one in reverse order. A band lying off the ray inside a lower subtree was already covered by the lower-subtree calculation. In particular

    l_i l_{f(i)} ≡ l_i,      r_{b(i)} r_i ≡ r_i.                     (4)

For a nonbranching singleton there is exactly one occurrence of i even after the operations. A return at a node of its ray can only repeat exterior lower lists. Therefore Pⁿ⁺¹(i)≡l_i Pⁿ(i) r_i, where both exterior types are idempotent. Their defining finite fringes are absorbed by (3), so Pⁿ⁺¹ is stable under further U and also under g. This proves the nonbranching case.

## 4. The finite edge graph in a branching component

Fix a branching S. A weighted path is a list of S vertices with a lower word on each edge. At resolution V=(V_i) substitute V_i at the vertices and the specified raw words at edges, using the shared vertex just once at a join. Lower labels may be given up to BΣ₄ equivalence. Use the following finite graph.

* Take all consecutive S-letter pairs in the expressions U(i), with their intervening lower words evaluated at θ. Include adjacencies across the repeated copies of every powered subexpression containing S. Denote this list by E.
* For an edge (u,w,v) in E also include

      D(u,w,v) = (b(u), r_u w l_v, f(v)).

This gives a finite list up to BΣ₄ equivalence. In an expression built by products and powers there are finitely many internal adjacency types: a product adds at most one seam, and a powered expression containing S adds its last-to-first seam. A powered lower-only expression is simply one lower label. These descriptions can be formalized by approximating the powers containing S by large positive integers, retaining all lower-only powers. The first and last exterior labels of an expression containing S then do not depend on the chosen positive repetition counts. By (4) and idempotence of f,b we have D²=D on labels up to the stated equivalence.

Every consecutive S pair in g(i) with its intervening label also occurs in E. Indeed g^(K−1)(i) contains i by recurrence. The last expansion step at such a node is unmodified. Its entire g(i) survives as a contiguous block even if some ancestor repeats a larger block, since every marked operation retains at least one copy in positive approximants. The spare final levels ensure no operation changes the layout within the last step.

Replacing each vertex of a path by its U expression leaves internal edges in E and changes an old boundary to exactly its D image. Lower labels persist by the lower induction. Thus the finite enlarged list E∪D(E) suffices at every further resolution. A vertex i then has first and last S labels f(i), b(i), and exterior factors l_i,r_i. Every U(i) still contains every letter in S, by grouped incidence and the fact that no occurrence is deleted from positive approximants.

**An interior pad at each vertex.** Each U(i) has a displayed powered subexpression with an S occurrence in its body. In the return band selected along the first-S ray, the selected central descendant is first in S. The opposite, right list contains at least one further S occurrence by branching. It is raised to ω in (2). Such a power remains present inside any earlier outer repetition: one may expose one chosen copy of a repeated expression using Z^ω≡FO Z Z^ω, or Z^ω≡FO Z^ω Z. This exposure is only a comparison bridge, not an action calculation. It introduces only already allowed seams. Consequently with vertex values V and lower θ each next vertex can be written through BΣ₄ as

    A_i F_i B_i,        F_i=Q_i^ω,

where Q_i contains at least one S vertex at the V resolution. Use one such cut for each vertex. In particular its raw support is the full support of S, since that support is common by content stability and mutual reachability.

## 5. Raising the comparison level

We prove that for l=1,…,4, at some finite common resolution V_i=Pⁿ(i) beyond lower stabilization, all weighted paths with the same initial and final vertices in E∪D(E) have the same BΣ_l type. A single vertex is the zero-edge path. The assertion extends by continuity to limits of such paths. For l=1 use the interior power just proved: every next vertex has all scattered words over the common support. Every edge and every vertex uses only that support.

For the induction step choose one fixed representative for each lower edge label up to BΣ₄. This is legal by congruence before making any finite expansions for a marked-product test. Choose the displayed cuts A_i F_i B_i above at the current resolution. The new macro alphabet has an idle loop F_i at i and an active block

    F_i B_i w A_k F_k

for every allowed edge (i,w,k). Every **nonempty** composable macro string from i to k has the same BΣ_l type. Indeed by expanding the pads and applying idempotence, its expression is a limit of legal V paths, preceded by the fixed lower-only prefix of Q_i and followed by the fixed lower-only suffix of Q_k. Its first and last V vertices are the first one in Q_i and the last one in Q_k. The idle-only case follows from the same argument. All successive seams are legal: inside the displayed U expression they are in E; across a former edge they are in D(E); inside a repeated pad the wrap seam is in E. One can take positive approximants exposing the chosen cuts with large, possibly different, multiplicities. The previous path assertion and the common exterior labels prove the claim.

At resolution V'=Pⁿ⁺¹, a path from i to k can be expressed as the fixed A_i, a macro path from i to k with all visited vertices padded by arbitrarily many idle loops, and the fixed B_k. This is a literal calculation on the chosen representatives since F_v²=F_v. The [marked-product path argument](sigma4-history-tour-transfer.md#a-padding-lemma-for-paths) applies. For completeness, group the marks of a level-(l+1) product test by their owner blocks and prescribe their offsets on finite representatives. An intervening nonempty sequence of whole blocks is tested only by its two endpoint vertices, by the preceding paragraph and quotients of the lower gaps. An empty sequence is treated separately. Hence it suffices to record owner labels and whether consecutive owners are adjacent or separated, including the two exteriors. Insert arbitrarily many idle copies at every visited vertex. A forced cluster of adjacent owners can contain at most one active edge. At a pinned endpoint it contains only the corresponding idle loops. A free cluster can be placed at the required edge or vertex whenever the adjacent idle labels are compatible. Different free clusters can be put in separate successive pieces each visiting every edge and vertex. Thus two such rich paths with the same endpoints agree on this test once there are sufficiently many such pieces and long enough idle pads. The zero-owner case uses the lower assertion. The alphabet and the previous pads are fixed throughout this comparison.

To see richness, expand one more time from the V' resolution. Each U(i) contains its own internal edges. With two rounds every expanded vertex contains all E edges, because the outer expansion contains every S letter. With three rounds every expanded vertex contains all E and D(E) edges, by expanding those boundaries once and retaining the internal edges. With four rounds use the powered S-containing subexpression in the outermost U(i): each of its copies contains a vertex which after the other three rounds visits every edge and every vertex. Thus there are arbitrarily many successive complete pieces, also for a single expanded vertex. This reasoning uses approximants with all the indicated powers sufficiently large. The same conclusion holds for any path on these final vertex weights.

The exterior labels at the V' resolution are fixed by the initial and final vertices of the original path. Indeed repeated expansion preserves f and b after their first use, and the added exterior factors stabilize by (4). The macro cuts then add the fixed A and B of those two boundary vertices. Apply the preceding marked-product comparison and take limits. This proves the path assertion at level l+1. Only finitely many rounds are needed per level and component.

## 6. Stationarity

Apply the level-four path assertion at a sufficiently late resolution V. The expansion U(i) evaluated at V has first and last vertices f(i),b(i) and exterior factors l_i,r_i. A second U expansion has the same endpoints, the same exterior types by (4), and only allowed edges. Thus the two have the same BΣ₄ type. Also expand g(i) at the one-step new weights Pⁿ⁺¹. Its interior edges at V resolution are allowed because the g edges are in E and their D images were included. Its exterior factors are θ(L_i) l_{f(i)} and r_{b(i)} θ(R_i), equal to l_i,r_i by (3). Its first and last vertices are again f(i),b(i). The path assertion proves the same type as Pⁿ⁺¹(i). Congruence propagates these two equalities to all later iterations. This completes the induction over the occurrence graph.

Choose any common final iteration after stabilization as ρ and restore ε for the mortal letters. The synchronized construction guarantees the permanent comparisons on the actual new words. Applying the ranked proof with these new seeds and (1) proves all the designated edges. In particular, if previous seeds themselves came from an acyclic diagram with a simultaneous ω replacement, this rank step preserves that property. To preserve required support observations on earlier seeds include the content morphism in their finite observer. Syntactic requirements on the original points beyond the displayed comparisons and constructed products require separate arguments.

## Finite construction and checks

The [reference compiler](../../experiments/sigma4_synchronous_returns.py) consumes an already verified zero-offset [rank system](../../experiments/sigma4_rank_limits.py). It constructs the new actual ground ports and checks the full finite actions and literal contents during the iteration. It never adds a comparison premise to the register table. The theorem proves stationarity for those terms; the implementation does not attempt unrestricted semantic comparison on the resulting large DAGs.

* A finite-vector iteration chooses the common exponent using actions, content and token incidence. A second finite iteration groups the first/last maps. Finite words are represented as shared concatenation diagrams with length and support, so the sampler finds an extreme component letter without spelling every descendant.
* For each class the marked depth intervals are scheduled one after another. Different classes have disjoint trees and can reuse depths. A marked return gives two half-open intervals of terminal addresses, one on either side of the repeated column. These intervals are nested or disjoint, so the compiler can insert the ω-powers by slicing the original shared word diagram. Repeated identical intervals may be collapsed by literal idempotence of taking ω twice.
* Above the maximum lower-component stabilization stage, allocate one round for a transient component and two for a nonbranching one. For a branching component take one step for level one, five per further level (one pad resolution and four richness rounds), and two concluding steps. This gives 18 rounds above the lower stage for level four. At a fixed other maximum level j the same argument uses 5j−2 rounds per branching component, with the corresponding rank proof and polynomial hierarchy. These are bounds on **replacement of a given finite proof**. They do not bound the size of the input proof required for any pair.

[Regression tests](../../experiments/test_sigma4_synchronous_returns.py) include a recursive gate, a three-crossing mixed diagram, and genuinely different boundary positions in permanently paired coordinates with a transient and a mortal token. A fixed random seed supplies 35 more endomorphisms over three tokens. An independent observation, unused when choosing the grouping, checks the final types under both g and U by recording the bounded prefix, suffix and set of all factors of the chosen length. This is a finite BΣ₂ check, separate from the general proof.

| Diagram | Grouping | Marked depth including spare levels | Bands | Modified grammar nodes | Iterations | All allocated register ports |
|---|---:|---:|---:|---:|---:|---:|
| Recursive gate | 1 | 6 | 12 | 63 | 56 | 59,090 |
| Shared crossings and growth | 1 | 18 | 14 | 386 | 20 | 9,225 |

The gate outputs still send state 0 to 5 and 6. The shared crossing output retains four distinct actions and the same U in all three incident comparisons. Run the fixture-free suites from the nested project directory.

```sh
(cd experiments && PYTHONDONTWRITEBYTECODE=1 python -m unittest -q test_sigma4_synchronous_returns test_sigma4_neutral_reset test_sigma4_hierarchical_rank test_sigma4_rank_seams test_sigma4_rank_limits test_sigma4_equation_registers test_sigma4_joint_zones)
```

The seven suites ran 30 tests. Resource use can still grow rapidly on large systems, since even a compact expansion grammar can produce many ports or deep nested slices. This is a construction from proof data, not a search for arbitrary missing comparisons.

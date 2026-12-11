# An exact completeness test for the Σ₄ pair graph

The [joint-table test](sigma4-transferred-local-U-repair.md#exact-general-boundary-via-single-idempotent-sandwiches) can be adapted to a graph that records only individual pairs. The pair test uses at most `|M|⁴` conditions, each with two upper targets.

Let `α:A*→M` be a finite morphism. Work in the free profinite monoid on `A` and use the extension of `α`. Write `C=Σ₃[<]`, `W=Σ₄[<]` and `B=Bool(C)`. Use the preorder `u≤_L v` in which every `L` language true at `u` is true at `v`. Put `J(u)={α(v):u≤_W v}`. Let `G⊆M²` be a sound, reflexive graph closed under componentwise products, and write `G[e]={a:(e,a)∈G}`.

For `e²=e` and `a,b∈G[e]`, let

    A(e,a,b) = {u : u²=u, α(u)=e, a,b∈J(u)}.

This is compact. Idempotence is a closed equation, and realization of the two targets is a projection of a closed set of triples from a compact product space. Call `(e,a,b,r)` a missing sandwich if `(e,a r b)∉G`. Here `r` ranges over `M`.

**Theorem.** The following conditions are equivalent.

1. `G` is the exact directed `W` pair graph.
2. No missing sandwich has `z∈α⁻¹(r)` and `u∈A(e,a,b)` with the same complete `B` type.
3. No missing sandwich has `z∈α⁻¹(r)` and `u∈A(e,a,b)` with `z≤_C u`.

## Necessity

For an actual idempotent `u` with `z≤_C u`, the polynomial inequality for `W=Pol(co-C)` gives `u≤_W u z u`. Replace the two outside occurrences by `W` upper witnesses of `u` with scalars `a` and `b`, respectively. Multiplicativity gives a genuine pair `(e,a r b)`. Thus exactness implies condition 3, which implies condition 2.

## Sufficiency

Under condition 2, the compact images of the two sets for each missing sandwich are disjoint in the Stone space of `B`. Separate each such pair of sets by a clopen. The corresponding `B` languages have a common finite syntactic product `η` with `B` fibers, since `B` is a quotienting Boolean algebra. No fiber of `η` meets both sets of a missing sandwich.

For clarity, use the upper forest proof of the [independent finite forest argument](sigma3-nested-variant-profinite-proof.md#5-upper-completeness-by-a-second-finite-forest) with the table

    S_G = {(s,F) : s∈F⊆G[s]}

and factorization morphism `(α,η)`. The table `S_G` has the diagonals and is closed under products and pointed subratings. For this use of the forest proof, the conclusion is that every actual item `(αu,J(u))` belongs to `S_G`. The table may contain additional items whose targets lack a common source.

The lower-idempotent-depth induction gives, at an idempotent root, good actual child witnesses with `W` neighborhoods of exactly their upper scalar images. Products of such children give a witness `w` for each retained block, with upper image its setwise product rating. Consider matching flanks of full idempotent item `(e,F)`, at the common idempotent `η` value `p`. The witness `w` has `α(w)=e`, `η(w)=p` and `J(w)=F`. Every member of `F` is an upper scalar of `u=w^ω`. To see this, express the member as a product of factorially many members of `F` using `F²=F`, then multiply upper witnesses and pass to a limit. The limit source `u` is idempotent and keeps both `e` and `p`.

For every `r∈α(η⁻¹(p))` and `a,b∈F`, the fiber of `p` meets both `α⁻¹(r)` and `A(e,a,b)`. The latter contains `u`. Hence `(e,a r b)∈G`. This puts the entire rating `F∪F α(η⁻¹(p)) F` in `S_G` at anchor `e`. The root cover can replace the intervening factors by the `B` language `η⁻¹(p)`, exactly as in the upper forest proof. All cover expressions are in `W`. The bounded-block selection, binary and leaf cases, profinite infix trimming and final finite forest height bound now give every actual upper image in `S_G`. This proves condition 1.

## Recognizable positive certificate

Take increasing finite quotients `qₘ` cofinal among all finite recognition morphisms, and an increasing exhaustion of `W` tests by finite lists. Define `Aₘ(e,a,b)` by the following finite conditions.

- The source scalar is `e` and its `qₘ` image is idempotent.
- For each of `a,b` there is a point of that scalar satisfying all listed `W` tests true at the source.

The conditions use just finite membership profiles and recognition morphisms, so each `Aₘ` is clopen with an effectively computable regular language of finite words. The sets decrease to `A(e,a,b)`. Cofinality tests the idempotent equation and compactness supplies actual witnesses for the two upper targets.

For increasing `m`, use ordinary `Σ₃` separation to ask whether each missing sandwich's `r`-fiber can be separated from its `Aₘ(e,a,b)`. A simultaneous positive answer certifies exactness. Conversely, when the graph is exact, compactness and condition 3 give a `Σ₃` separator from each actual compact set. For fixed source point, intersect finitely many tests excluding the compact target set. Then take a finite union of these intersections to cover the source fiber. The clopen closure of each separator already excludes a finite-stage approximant, and a single sufficiently large stage works for all quadruples.

The test semidecides exactness of a supplied sound graph. For a graph that is incomplete, a witness for condition 2's failure is directly a missed scalar pair.

## The cutoff is immediate for a class of one-sided sandwiches

Let `e²=e` and suppose each of the three scalars `a,b,r` is fixed by multiplication by `e` on at least one side. Count occurrences as separate conditions, even when two of the scalars coincide. Assume that at most one condition is fixed *only* on the right, and at most one is fixed *only* on the left. For this class the sandwich has a witness exactly when the three independent directed pairs `(e,a)` and `(e,b)` for `W`, and `(r,e)` for `C`, all hold.

Necessity follows by projecting an actual witness of the sandwich. For sufficiency choose three source points `w_a,w_b,w_r` of scalar `e`, with `W` upper points of scalars `a,b` above the first two sources and a `C` lower point of scalar `r` below the third. Multiply the three sources into one word `w`, placing a condition fixed only on the right first, and a condition fixed only on the left last. In a long factorial power of `w`, handle each condition separately by replacing just its designated factor by its chosen upper or lower point. Choose the very first factor for the right-only condition and the very last for the left-only condition. A condition fixed on both sides can use any occurrence of its designated factor. All other factor scalars remain `e`, so the resulting scalar is exactly `a`, `b`, or `r` as required. The comparisons are preserved by multiplication. Compactness gives a simultaneous limit relative to the single idempotent source `w^ω`.

In the missing-sandwich test, both upper pairs are already certified by `G`. Thus in this class the ordinary `Σ₃` test of `(r,e)` decides the compact predicate exactly. It also decides the regular-approximant test at its first stage. If there is a separator from the whole `e`-fiber, it works for every approximant. If there is none, the constructed witness belongs to every approximant, so none can be separated.

In particular, when `a,b,r∈eMe` and the upper pairs have yet to be certified, all three conditions can be tested using `Σ₃` alone. By the [regular-local theorem](sigma4-regular-local-pairs.md), the two upper tests equal the reverse `Σ₃` tests `(a,e)` and `(b,e)`. If either reverse comparison fails, the complement of its `Σ₃` separator is a `W) test accepting the whole `e`-fiber and rejecting the corresponding target fiber. Including it makes the joint-source approximant empty. Thus finitely many ordinary `Σ₃` separators give an effective cutoff for this region even without a supplied lower graph.

## An effective bound would give a uniform algorithm

For each idempotent e and each triple a,b,r of scalars, consider ordinary Σ₃ separation of the r-fiber from the regular approximants above. A sufficient uniform bound is a computable m(α) such that whenever there is a Σ₃ separator from the actual compact set A(e,a,b), there is already one from Aₘ₍α₎(e,a,b).

With such a bound, test every quadruple at that stage. For each negative separation answer add (e,a r b) to the diagonal pair graph, and take componentwise product closure. The bound makes each negative answer a witness-existence test for z≤_C u with u∈A(e,a,b). Each added edge is therefore sound by the polynomial inequality. The resulting graph has all witnessed sandwiches, so the theorem proves it exact. The bound is open for this approach. It concerns a fixed set of scalar-indexed tests and is independent of the form of a particular witness. The [aperiodic hardness reduction](sigma4-sandwich-bound-hardness.md) shows that even classifying a single missing sandwich with certified flank pairs contains unrestricted Σ₄ separation.

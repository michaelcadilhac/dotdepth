# Recursive extraction at sparse markers using one-sided Σ₂ tests

This extends [the capped ruler argument](sigma4-capped-gap-extraction.md) to arbitrary nested gaps. It gives ground scalar witnesses even for **all** Σ₂ predecessors of a distinguished point, one finite observation at a time. It is not a general extraction theorem.

Write x≼y for the pure-order Σ₂ preorder on profinite words. Call a point y rigid in this note if both conditions hold.

1. Every x≼y agrees with y on all first-order tests.
2. For each finite observer α the whole set S_α(y)={α(x):x≼y} has simultaneous ground ω representatives agreeing with one another on all first-order tests.

The second condition does not require agreement with y. By the first condition the predecessor set is exactly its FO class. Finite words are rigid, since each singleton and its complement are Σ₂. Every infinite point whose finite factors belong to one uniformly recurrent factorial language is rigid. Indeed all predecessors are infinite with the same literal end windows, and each of their factors is a factor of the given point. Existence of such windows, factors and length lower bounds are enriched existential tests, expressible in Σ₂. To exclude a bounded predecessor use its singleton test. Thus in each finite observer all predecessor actions lie in one H-class of a regular J-class by the [finite-window argument](sigma4-morphic-address-credits.md#what-survives-after-forgetting-literal-image-equations). In an aperiodic monoid an H-class is trivial. In a general monoid the same argument supplies simultaneous ground representatives agreeing on every FO test. Only a finite subfamily is needed, one per action.

## Marker theorem

Fix a fresh marker # and an alphabet D disjoint from it. Let y be in the closure of words

    # u₁ # u₂ # … # u_N #,        N≥1, u_i∈D*.

Assume the set K of its actual complete gap points is made of rigid points. Here K consists of u in the profinite closure of D* with y=l # u # r, and is compact by projection of the closed cut relation. For each finite family of Σ₂ tests on D, color each gap by its truth vector. Assume the resulting skeleton of y is infinite and has all finite factors in a uniformly recurrent infinite word, which can depend on the family. Then **y is rigid**.

The skeleton is well defined on profinite points, since grouped finite observers for the tests between markers give a sequential scan. Neither the number of tests nor their ranks are bounded in the hypothesis.

### All possible lower gaps

Let x≼y. It also has the stated syntax. A wrong initial or final letter, too few markers, or an outside symbol is detected in Σ₂. More precisely, y has infinitely many markers, and a finite upper bound on the marker count is a universal test. Each actual gap v in x satisfies v≼u for some u∈K. Otherwise a finite intersection of Σ₂ neighborhoods of v avoids K by compactness. Existence of a complete gap in this intersection is a Σ₂ test by marked products and restriction to D*. That test would go from x to y. Thus every such gap belongs to the compact set

    P = {v : v≼u for some u∈K}.

Every point of P agrees on all FO tests with its upper point in K. Moreover if v,v'∈P and v≼v', then v≼v'≼u' for u'∈K, so v and v' agree on all FO tests. In particular their Σ₂ profiles coincide. This is the key one-sided feature of the hypothesis.

### A finite set of positive colors

Fix any finite morphism α, restricted to D on the gaps. For each u∈K choose a clopen neighborhood of its Σ₂ truth profile on P such that every element of P in this neighborhood has action in S_α(u). Such a neighborhood exists. The compact subset of P with action outside S_α(u) has a compact image in the product of finite truth coordinates missing u's profile. A finite cylinder excludes this image. The profiles of K cover those of P, so choose finitely many such cylinders and refine them to a partition by the finitely many tests used. Each occurring color c thus has a set T_c of all actions on its cell in P contained in one S_α(u). Those actions have joint FO-equivalent ground representatives. If α is aperiodic then each T_c is a singleton.

A color need not have a positive definition globally, but it has one on P. Its compact cell has no ≼ edge to the compact union of the other cells by the previous paragraph. Intersect finitely many Σ₂ separating tests at each source point and union finitely many of the results. This gives a Σ₂ language agreeing with that color throughout P. Use these positive tests for transfer, keeping the original truth-vector scan as the definition of the skeleton.

### Transferring every needed skeleton test

For any fixed skeleton factor, its occurrence lifts on x and y to a marked product naming successive # delimiters and using the positive color tests on the intervening D-only gaps. A prefix or suffix uses the appropriate empty exterior. These are Σ₂ tests. The equivalence with the lifted tests on profinite points follows by compact factorization and the finite scan. In detail all actual gaps belong to P, so a difference between the two color predicates at any gap is impossible. The regular language of streams having some discrepancy therefore misses the point, and the two evaluations agree on a clopen neighborhood of it. This avoids requiring the predicates to agree on all finite inputs.

Consequently the skeleton of every x≼y has all its finite factors in the stipulated recurrent language. Its finite prefixes and suffixes agree with those of y and its length is infinite. Apply the common regular H-class argument to these skeletons with observer

    β(c) = T_c {α(#)}

in the finite powerset monoid. For each x its raw action lies in {α(#)}β(skeleton(x)), by finite approximation. Indeed every actual gap has its allowed action, so no finite approximant sufficiently close can have an offending gap, a regular occurrence test.

In an aperiodic α the singletons T_c ensure β has aperiodic image. Thus all raw actions agree, proving condition 1 by ranging over all aperiodic α. In general choose one x for each required raw action and use the common H-class theorem to give FO-equivalent ground skeleton terms preserving their β-values. Each desired member of a product lifts by selecting constituent actions. Each desired member of a powerset ω-power lifts by choosing an arbitrarily long contributing product and pumping one loop between equal prefix actions. Substitute the chosen ground gap representatives followed by #, and prepend #. At each color the representatives are FO-equivalent. In each finite aperiodic observer the loop construction therefore has the same value as ordinary ω evaluation on that observer's fixed choice of representative for each color. This proves condition 2. The argument needs no uniform choice of a ground term having the exact FO type of an infinite gap.

## Iterated sparse examples

Start with any finite sequence of levels of fresh markers. At the bottom take B_n=a^{2^n}. At each new level define A₀=# and

    A_{n+1} = A_n B_n A_n,

where B_n is the entire nth word of the preceding level and # is fresh for the new level. Every profinite limit of a subsequence with n tending to infinity is rigid. At the bottom this is uniform recurrence of the unary word. At the step every complete gap of a limit is a finite B_i or a limit along indices tending to infinity. This follows on marked finite approximants, since all complete gaps there are B_i and the closure of their set contains all actual gaps. They are rigid by induction or finiteness. For **any** finite truth-vector coloring of these gaps the finite skeleton is the prefix of length 2ⁿ−1 of

    i ↦ color(B_{ν₂(i)}),         i≥1.

Each fixed finite window repeats at translates by a sufficiently high power of two. Thus the skeleton hypothesis holds for every coloring, even though actual gap lengths are unbounded and the original words need not be uniformly recurrent. For example this treats the iterates of A↦ABA, B↦BCB, C↦CC starting at A. Arbitrarily many successive levels are allowed at the same comparison level.

If one role in a connected diagram of levels at least three has such a limit, all roles agree on Boolean Σ₂ and are its Σ₂ predecessors. The theorem therefore replaces them simultaneously while retaining all their finite actions. The same holds under the weaker requirement that every role be a Σ₂ predecessor of that one role. No restrictions on the other spellings are imposed.

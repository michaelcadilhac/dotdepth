# Aperiodic Σ₄ pairs requiring infinitely many filled cuts

The [nested-model formulation](sigma4-nested-model-sandwich.md) represents a directed comparison by a chain of induced word-model inclusions. The first inclusion cannot in general be obtained by filling finitely many cuts of the source order. This obstruction already occurs for two idempotent scalars of an aperiodic recognizer.

## Two independent comparisons

Use the fixed `Σ₄` gate comparison `p₀≤p₁` from the [sandwich-hardness construction](sigma4-sandwich-bound-hardness.md). Its regular first-order language `K` rejects `p₀` and accepts `p₁`. In fact it belongs to `Σ₄`, as checked in the [marked-cut example](sigma4-marked-cut-pointwise-obstruction.md). Take two disjoint copies of that alphabet, `B` for skeleton letters and `D` for payload letters. In the first copy use profinite skeletons `ξ≤Σ₄η` equal to `p₀,p₁` in that copy. Write `L_s` for the complement of the copy of `K` on `B` and `L_t` for that copy of `K`. Then `ξ∈cl(L_s)` and `η∈cl(L_t)`. In the second copy use payloads `x≤Σ₄y` equal to `p₀,p₁` there and call a payload good if it belongs to the complement of the copy of `K` on `D`. Thus `x` is good and `y` is bad.

Adjoin fresh literal delimiters `#,$`. A valid token is `# b v $` with `b∈B` and `v∈D*`. In a stream of such tokens the skeleton is the sequence of its literal `B` letters. Let `E` consist of nonempty valid streams with skeleton in `L_s` and every payload good. Let `F` consist of nonempty valid streams with skeleton in `L_t` and every payload bad. Both languages are first-order definable. Token validity uses literal boundaries and adjacency, the skeleton formula relativizes to the literal `B` positions, and the payload formula relativizes to each complete token interval. Let `α` be the reachable product of the two syntactic morphisms. It is finite and aperiodic.

Define `μ_x(b)=# b x $` and `μ_y(b)=# b y $` for every `b∈B`, with continuous extension. We have

    μ_x(ξ) ≤Σ₄ μ_x(η) ≤Σ₄ μ_y(η).

The first follows by inverse preservation under profinite substitution. For a fixed regular test, each substituted profinite point can be replaced by a finite word having the same syntactic value, and inverse ordinary morphisms preserve the fragment. The second follows by multiplying the individual context comparisons `# b x $≤Σ₄# b y $` on finite approximants, then taking limits. Write `u=μ_x(ξ)` and `v=μ_y(η)^ω`. The point `u` is idempotent since `ξ=p₀` is idempotent. Powering the displayed comparison therefore gives `u≤Σ₄ v`. The point `v` belongs to `cl(F)` since all its tokens are bad and its skeleton `η^ω` still has a factor witnessing membership in `L_t`. The point `u` belongs to `cl(E)` by the token construction. Thus `s=α(u)` and `t=α(v)` are distinct idempotents giving a genuine directed `Σ₄` pair.

## Every diagram fills infinitely many source cuts

Consider any first inclusion `U⊆V` in a comparison diagram for this scalar pair. The models `U,V` satisfy the ordinary first-order theories of the `s,t` fibers, respectively. In particular `U` has only good tokens and a skeleton in `L_s`; `V` has only bad tokens and a skeleton in `L_t`. The diagram entails `U≤Σ₄ V` on sentences. If one skeleton had a finite number of positions, tests in `Bool(Σ₁)` would force the other to have exactly the same literal skeleton. Such a test requires the specified sequence as a scattered subword and excludes any longer sequence of literal skeleton letters. This contradicts disjointness of `L_s,L_t`. Both models consequently have infinitely many tokens.

The complete old token intervals in `U` are disjoint. A cut into which positions are inserted can change the interior of at most one such interval. Any token whose interior is untouched retains its old positions, their full payload order and its good status. It remains a complete token in `V`, since delimiters and the token label within that interval are unchanged. This is impossible in `V`. Hence the inserted points must occupy infinitely many distinct cuts of `U`. The same argument excludes any finite sequence of induced single-cut insertions between the two models: finitely many such insertions leave infinitely many original good-token interiors untouched.

The obstruction concerns the number of source cuts in a model of a genuine scalar pair. It permits an infinite family of repeated or regularly described insertions, and does not establish an impossibility for a decision procedure using such families.

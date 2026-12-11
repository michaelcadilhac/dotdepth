# Distributed insertions in nonuniform dyadic spacers

Reproduce with `PYTHONDONTWRITEBYTECODE=1 python proof-search/check_sigma4_dyadic_insertions.py`. The run evaluates full transition actions, including on states other than the initial state.

Use distinct letters `a,b,c,#`, a common base `D≥2`, and the finite blocks

    L_j = c(ab)^(D^j)
    R_j = c(ab)^(D^j) a (ab)^(D^j)
    P_j = R_j^(D^j).

For each `n`, start both words at `#`. At level `j≤n` duplicate the existing word and place a spacer between its two copies. In the source the spacer is `P_j`. In the target it is `P_j` for `j<ceil(n/2)` and `P_j L_j P_j` otherwise. Each fixed kind of spacer between consecutive `#` occurrences recurs on both sides of arbitrarily large spacers. The `#` occurrences have unbounded gaps. This demonstrates nonuniformity on the raw alphabet. The construction still has an outer marker skeleton, and the test does not establish that further compression fails.

The pairs have a simultaneous comparison at level three along every jointly convergent subsequence. For any fixed rank, the inner comparison `L_j ≤₂ R_j` holds at that rank uniformly for sufficiently large `j`, by the alternating-word insertion comparison. The outer level-three insertion holds at any fixed requested rank when that inner rank is sufficiently large and the number of repeated copies tends to infinity. This is the ordinary insertion strategy, which charges the smaller of the inner credit and the number of copies. The modified levels all satisfy `j≥ceil(n/2)`. The product strategy over the partition by markers and spacers has the same rank as the component strategies, independently of the finite number of components. This gives the transferred comparison in the limit.

For each finite observer take `D` divisible by all eventual periods with `D` large enough that the powered actions have stabilized on those residues. Replace every modified spacer's source by `p^ω` and target by `p^ω q p^ω`, where `q=c(ab)^ω` and `p=c(ab)^ω a(ab)^ω`. Keep each unmodified spacer literally. This preserves the two actions of the finite pair. It also gives a ground level-three proof by first deriving `q≤₂p` and then applying one insertion at each modified spacer and multiplying. Hence any actions of a joint profinite limit in this construction have a ground pair. The proof does not identify the actual limit with the chosen ground witness.

The aperiodic observer detects a complete clean block `c(ab)^+(c|#)` and rejects the reversed ground pair by an independent upper bound. Its upper estimate starts at the scalar images of all finite scattered subword pairs and closes the projected polynomial generators under products, powers, and scalar transitivity. The ground deduction theorem makes this an upper bound for the aperiodic observer. Presence in the upper bound is not a positive proof. The modular count observers retain the positive ground replay with the count of `c` read modulo a fixed modulus. This upper calculation is used only for the aperiodic observer.

The run passed the 63 finite/replay comparisons for each modulus 1, 2, 3, and 5. The remaining moduli 7, 11, and 13 were checked separately, computing large powers by the exact finite cycle of each transformation. They also passed all 63 comparisons, with 3, 10, and 12 distinct endpoint pairs respectively. The aperiodic upper bound had 22 actions and 399, 362, and 38 pairs at levels 1, 2, and 3. It excluded every reversed endpoint in the aperiodic case.

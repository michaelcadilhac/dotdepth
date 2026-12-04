# A fixed finite observer forbids simultaneous positive-window padding

Consider the enriched positive existential base U from the [ordered two-color trace](sigma4-two-color-library-trace.md), with order, successor and endpoints. On a finite partially ordered alphabet allow an arbitrary upward label predicate at a selected position. In particular every finite principal upset is available. The following obstruction applies even when the intended replacement is profinite, has no specified length ratio and must respect comparison only at this first positive level.

Use the alphabet {a,b,t}, with a,b incomparable and both below t. Fix a finite observation α recognizing each of the languages

    a⁺,    b⁺,    {a,b}⁺,    {a,b}* t {a,b}*.

One can take the product of their syntactic morphisms, satisfying x²=x³. For any n≥1 put

    xᵢ = bⁱ aⁿ⁻ⁱ     (0≤i≤n),
    yᵢ = bⁱ t aⁿ⁻ⁱ⁻¹ (0≤i<n).

These form a path of upward forks xᵢ≤yᵢ≥xᵢ₊₁ in the pointwise letter order. Suppose replacements Xᵢ,Yᵢ have the corresponding α-values and satisfy the U comparisons on these same edges. Then **every replacement is finite and has length at most n**.

Indeed all replacements must have the same length if one has any fixed finite length. The tests for exact length and its complement are enriched existential, using endpoint and successor chains or sufficiently many selected positions. Otherwise all lengths diverge. In either case fix an available prefix of length m. For each position j≤m in that prefix, an enriched existential formula tests that the j-th symbol is in any given principal upset. Consequently the prefixes of the replacements satisfy the pointwise comparisons. Each Yᵢ has at most one t in that prefix by the fourth observation, and each Xᵢ uses only a,b by the third. The prefixes of two successive X words therefore differ at most once. But X₀ starts with m copies of a and Xₙ with m copies of b. The Hamming distance triangle inequality gives m≤n. This excludes infinite length and proves the bound. The same argument needs only the length and prefix tests through n+1, so taking divergent finite unfoldings at increasing test bounds does not help.

## The same obstruction on binary ordered windows

Code each letter by one fixed-width binary cell. For example, write a common prefix 1110 and append d₁0d₂0, with d₁d₂ equal to 10, 01 or 11 for a,b or t respectively. This preserves and reflects the letter order. Observe the four displayed languages after this coding, using the joint syntactic observation. The observer is aperiodic. Indeed a cell start is recognized by 111, which can occur only at the designated offsets in a legal code. Correct syntax can be specified in FO by the first start, the three allowed fixed cell words, and requiring each start to be followed at the fixed cell width by another start or the end. The remaining four requirements use the fixed cell labels. Thus all the observed languages are FO.

Use the binary codes of the displayed inputs and require comparisons in U with only the positive one predicate. All replacements are in the closures of the corresponding coded languages. Each finite prefix consisting of whole cells decodes unambiguously. At each fixed offset a positive one must transfer to the same bit in the upper prefix. The decoded prefixes therefore satisfy the original pointwise comparisons, and the same bound of n whole cells follows. The argument also works if the middle cells on both sides are surrounded by fixed equal contexts, provided the first bit of the coded data has a fixed offset from the left endpoint or a positively recognizable anchor.

## Scope for ordered successor transfer

In particular there is no choice of a sufficiently large fixed block length admitting a simultaneous, action-preserving expansion of **all** blocks into diverging padded blocks that carries every coordinatewise order comparison into U. The same fixed observer defeats all choices of the length. Even if the expansion may depend on the full family of requested comparisons, the single finite path at that length suffices. The argument applies to a proposal to pad all ordered tags by synchronized idempotent powers whenever it entails that expansion property.

This result concerns preservation of a prescribed family of lower comparisons while increasing block lengths. The original finite path is already a joint ground realization. The argument by itself excludes neither alternate tag constructions nor a scalar-level staged proof.

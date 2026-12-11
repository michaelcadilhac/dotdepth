# A first/last occurrence bound for adding one letter

Let α map words over B∪{c} onto a finite monoid M, with c outside B. The old monoid N=α(B*) is a submonoid. Let A⊆M² contain the Σ₃ pairs for the old morphism on B*, and k=(α(c),α(c)). Write products componentwise in M². From any independently sound pair upper bound X on the whole alphabet, one can retain just

    X ∩ (A ∪ A k A ∪ A k X k A).

Iterating this operation to equality on finite M² remains a pair upper bound. The initial X in the experiments is the intersection of the Σ₂ and Π₂ pair relations. That initial bound follows because both classes of languages are included in Σ₃.

## Why the reduction works

Choose witnesses u≤Σ₃v. The regular tests for zero c's, exactly one c, and at least two c's are in Δ₂, so u and v belong to the same case. With no c they lie on the old alphabet. With exactly one c write each witness as its two old-alphabet factors separated by c. With at least two c's factor it at its first and last c as prefix, c, middle, c, suffix. The two outside factors lie on the old alphabet and the middle is unrestricted.

In each case corresponding factors satisfy the Σ₃ preorder. For instance, for a Σ₃ test K on the middle, its preimage under the factor extraction is B* c K c B*. For an outside prefix test K the preimage on words having at least two c's is (B*∩K) c (B∪{c})* c B*. The suffix test is symmetric, and the one-occurrence case uses just one marker. All these languages are Σ₃ by intersection and marked concatenation closure. These extraction maps extend from the indicated regular domains to profinite words because preimages of *all regular tests* are regular. Concatenation reconstructs the original word on the dense finite domain and hence on its closure. The old-alphabet test K may be read over the extended alphabet by intersecting with B*. This proves each membership in the displayed expression. Any number of finite iterations is therefore sound.

In particular, one can test just the surviving terms among a candidate's primitive or joint defects against this upper. This argument uses the one added letter as a distinguished marker. It does not require the old submonoid to be separated from words using the new letter.

## Transfer of an old second expansion

Suppose an injective monoid inclusion θ:N→M induces a literal submonoid inclusion of the old E₁ in new E₁, mapping a rating (s,F) to (θs,θF). Every old Π₂ pair between E₁ elements is a Π₂ pair of their images in new E₁. Indeed choose a word on the new generating alphabet spelling the image of each old letter; inverse morphisms preserve Π₂, so the old profinite witnesses map to valid new witnesses. Literal inclusion preserves idempotence as well as products. Each translated old update is dominated by the corresponding new update, and therefore every old E₂ element maps below new E₂. The graph of new E₂ contains both the mapped old E₂ graph and the new first graph, and therefore contains the submonoid of M² that they generate.

The thirty inputs in proof-search/_archive/research-cache/211-rank-two-extensions extend M211 with one rank-at-most-two generator. Twenty-nine retain all 32 inherited pairs missing from the first graph. In each of these, all 763 old E₁ elements literally embed, so those inherited pairs are repaired in the second expansion. The independent checker reconstructs each base table and first graph, validates both directions of the base Σ₂ oracle, checks the exact embedded input multiplication and old first ratings, closes the two graph contributions, and tests the joint-base defects against the iterated marker upper. Its M211 dependency is the previously established 731-pair upper, together with the saved old second graph of 731 pairs. Per-case reports are in extension-verification.json. A zero residual count certifies the exact resulting graph. These cases do not prove a general transfer theorem without the embedding hypothesis.

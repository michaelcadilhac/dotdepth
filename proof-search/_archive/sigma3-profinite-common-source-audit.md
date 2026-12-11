# Independent audit of the profinite linked middle

The common-source reduction holds for every finite alphabet and every finite monoid in the stated hypotheses. The closed-set argument below was derived before reading the proposed cofinal-sequence proof. Both arguments use the [finite linked-middle lemma](sigma3-linked-middle-reduction.md).

Let `P` be the free profinite monoid. In `P⁶` take coordinates `(u₁,u₂,u₃,L,Y,R)` and impose the three Σ₃ inequalities `u₁≤L`, `u₂≤Y`, `u₃≤R`. These constraints are closed because a regular language has clopen profinite closure. Also impose `(αu₁,αL),(αu₃,αR)∈G` and `(αu₂,αY)∉G`, which are clopen conditions. For each finite quotient β over α further require the three source β-images to agree at an idempotent and require

    β(L²)=β(L),   β(R²)=β(R),   β(LY)=β(Y)=β(YR).

Every finite collection of these conditions has a witness. Apply the finite lemma to the image of the product of the selected quotients together with α, choose representatives independently for the three original-alphabet comparisons, and project. Compactness supplies a point satisfying every condition. Every finite quotient γ factors through the image of `(α,γ)`, so the conditions hold in every finite quotient. Finite quotients separate points of `P`. The three sources therefore coincide at an idempotent `u`, the targets `L,R` are idempotent, and `LY=Y=YR` holds in `P`.

The proposed proof makes the same passage by a convergent subsequence in `P⁶`. Finite generation makes the system of finite quotients countable up to relabeling. Each fixed quotient factors through every sufficiently late synchronized quotient, including along the extracted subsequence. The scalar conditions and the Σ₃ inequalities pass to the limits. This proves the claimed identities and comparisons without choosing compatible witnesses at successive stages. [Proposed cofinal proof](sigma3-profinite-common-source-linked-middle.md)

The set `{αv | u≤v}` is closed under multiplication by compatibility of Σ₃ with product and `u²=u`. A finite Σ₃ cover of the `αu`-fiber rules out simultaneous upper targets `a,b` if each cover member is disjoint from the entire `a`-fiber or the entire `b`-fiber. Its finite union covers the profinite source fiber after taking closures. Any member whose closure contains `u` must then contain both upper witnesses in its closure, which contradicts the stated disjointness.

The first open implication concerns an ordinary stopped expansion. A sufficient repair would place `αL,αR` in one available full idempotent rating `(αu,S)` with `αY∈P_E((αu,S))`. The profinite witnesses establish simultaneous semantic comparisons, while this internal rating and its projected Π₂ premise still require a construction. The general completeness question remains open.

# One profinite idempotent source for all three linked comparisons

Fix an onto morphism α:A*→M on a finite alphabet and G⊆M² containing the diagonal and closed under componentwise product. Write W=Σ₃. If G misses a W-pair, there exist original-alphabet profinite words u,L,Y,R such that

    u²=u, L²=L, R²=R,  LY=Y=YR,
    u≤_W L,  u≤_W Y,  u≤_W R,
    (αu,αL),(αu,αR)∈G,     (αu,αY)∉G.

The three inequalities have literally the same source. The stabilizer equations are identities in the free profinite monoid, before taking any finite image. The isolated omitted pair can differ from the original one.

**Proof.** Enumerate all finite A-generated quotient morphisms up to finite relabeling, and let βₖ be the image of their first k synchronized with α. Apply the finite linked-middle lemma of sigma3-linked-middle-reduction.md to βₖ. Choose witnesses

    uₖᴸ ≤_W Lₖ,     uₖʸ ≤_W Yₖ,     uₖᴿ ≤_W Rₖ.

At stage k the three sources have the same idempotent βₖ-image nₖ. The target images fₖ,yₖ,gₖ satisfy fₖ²=fₖ, gₖ²=gₖ, fₖyₖ=yₖ=yₖgₖ. Pass to an increasing subsequence with the scalar tuple (αuₖᴸ,αLₖ,αYₖ,αRₖ) constant. Its two outside pairs belong to G and its middle pair is missing. Compact metrizability of the free profinite monoid on finite A allows a further subsequence on which all six words converge.

Fix any finite quotient morphism γ. For sufficiently large k it factors through βₖ, so the three γ-images of the sources are equal and idempotent. Their limiting images have the same property. This holds for every γ, which implies literal equality of the three limit sources and idempotence of their common value u. Applying the same argument to the target products gives the profinite identities in the statement, by continuity of multiplication. The preorder ≤_W is closed, since each individual W-language gives a clopen implication on pairs. The limits supply the three asserted comparisons and the constant scalar tuple supplies the graph statements. No quotient at stage k has to project to the particular tuple selected at stage k−1. No ω-term reducibility or upper-level saturation-completeness theorem is used.

The full W-upper image set U_W(u)={αv:u≤_W v} in this conclusion is a multiplicatively closed joint rating: products of upper witnesses have source u²=u. In particular it contains e=αu,a=αL,t=αY,b=αR simultaneously, and at=t=tb. This does not put those elements in a rating of E.

**Consequences for screening.** It is sufficient to separate all missing idempotent-anchored t with the two idempotent stabilizers from the finite linked test, except where every candidate pair a,b can be excluded jointly. One way to exclude a,b is a finite Σ₃ cover of the e-fiber in which every piece omits one of their fibers. Each profinite e-word belongs to a piece closure; its upper witnesses must lie in that same closure. Joint exclusion is stronger than separately checking the two true pairs and can be verified without knowing whether t is itself a true pair. More generally the same test can work on any fixed finite lift, with e,a,t,b replaced by their typed images: apply the argument with that lift included in every βₖ.

**First open inference.** At an actual stop, one must show that a genuinely jointly comparable tuple of this form yields an ordinary graph repair for t. Common upper targets can exceed the rating of any internal state that carries all their Π₂ premises. The profinite identification removes the earlier freedom to combine incompatible original sources. It does not construct an internal E-letter or move the Π₂ comparison backwards through a choice of new representatives.

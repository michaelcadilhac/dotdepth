# Removing source idempotence from the pair stopping test

Let α:A*→M be a finite morphism, C=Σ₃[<] and W=Σ₄[<]. All word variables may be profinite. Set Rₛ=α⁻¹(s) and J(w)={αv:w≤Wv}. For the [original single-sandwich criterion](sigma4-pair-completeness-sandwich-criterion.md), the source must be an actual profinite idempotent and its two upper scalars may be arbitrary. Here is an equivalent criterion for **pair graph completeness** which imposes no idempotence test on a profinite word. Only three finite scalars must be idempotents. Every remaining test is an ordinary W-covering instance with three regular target languages of a specified form.

## A mixed comparison and one ordinary three-target covering instance

For regular languages E,L₁,L₂,R on A let H(E;L₁,L₂;R) mean existence of

    w∈cl(E),  v₁∈cl(L₁),  v₂∈cl(L₂),  z∈cl(R)
    with z≤Cw,  w≤Wv₁ and w≤Wv₂.

There is no equation on w. Write T(K)=# K $ using two fresh literal markers. On the enlarged alphabet H is equivalent to **noncoverability** of the source T(E)⁺ against the three targets

    T(L₁)⁺,     T(L₂)⁺,     T(E)* T(R) T(E)*.

Here a W cover must cover the source by finitely many W languages, each disjoint from at least one target. Noncoverability is the usual common-source W comparison with an upper member of each target. This follows directly by compactness: for a source point having no W-upper in one target, intersect finitely many W neighborhoods to exclude that compact target; if every source point has such a neighborhood finitely many cover its whole compact fiber.

For the forward direction put s=#w$, t=#z$, x=s^ω. Literal contexts give t≤Cs. The W polynomial sandwich gives x≤W x t x: indeed x t x≤C x s x≡C x, and one may use x t x as the middle of the polynomial inequality at x. The other two upper points are (#v₁$)^ω and (#v₂$)^ω. They belong to the two all-block targets.

For the converse take one common W-source x in cl(T(E)⁺) and one upper point from each target. Let B(x) be the set of all payloads w over A of actual factorizations x=l # w $ r on the enlarged alphabet. This set is compact by projection of the compact cut relation. Every such w is in cl(E): if a regular payload neighborhood avoided E, the whole source would have a forbidden complete-token factor. Conversely x belongs to the clopen closure of words with a token(K) factor exactly when some w∈B(x) lies in cl(K), for regular K. This follows by regular products and compact factorization; the two fresh delimiters and the restriction to A* make the displayed factor an entire token. There is at least one such payload.

Every w∈B(x) has a W-upper in each cl(Lᵢ). For every W-neighborhood K of w the whole source belongs to the W test “has a T(K) factor.” Its i-th upper belongs to that test too, and all its tokens are in cl(Lᵢ). Hence cl(K) meets cl(Lᵢ). Apply this also to finite intersections of W neighborhoods and use compactness. This proves both conclusions for **every** payload, so we may choose one after imposing the lower condition.

If there were no z≤Cw from cl(R) to B(x), a single C language K would contain cl(R) in its closure and exclude B(x). For each z and w choose a separating C test, intersect finitely many at fixed z by compactness of B(x), then take a finite union by compactness of cl(R). The source x satisfies “has no T(K) factor,” a Π₃ language in W. Its third upper has an actual R token, hence cannot satisfy this test. This contradiction proves H. Tests over A may be regarded on the enlarged alphabet by inverse erasure followed by intersection with A*. Both relevant positive classes are closed under these operations and marked products. The proof works with any finite number of all-block targets.

## A bounded-arity criterion with idempotent target scalars

Assume G⊆M² is sound, reflexive and product-closed. Then **G is the exact W pair graph if and only if** for every e,i,j with e²=e, i²=i and j²=j, and every r∈M, one has

    H(Rₑ;Rᵢ,Rⱼ;Rᵣ)  ⇒  (e,i r j)∈G.                    (1)

For testing a supplied G one may further restrict to i,j∈G[e]. To construct a graph directly use all the quadruples, add all allowed conclusions to the diagonals and take componentwise products. The operations are sound and (1) then holds, giving the entire pair graph.

**Necessity and soundness.** From z≤Cw the polynomial inequality gives w^ω≤W w^ω z w^ω (equivalently sandwich z first between w^ω flanks to obtain a C-predecessor of w^ω). If i,j are upper scalars at w, their idempotence gives upper points of those same scalars at w^ω by powering. Inserting the two upper flanks around z witnesses (e,i r j). This argument does not require z to be C-below w^ω itself.

**Sufficiency.** We spell out the use of the upper forest, since its intermediate joint rating matters. For each missing (e,i r j) with i,j∈G[e] idempotents, consider the compact set

    B(e,i,j)={w:αw=e, i,j∈J(w)}.

By (1) the r-fiber and B(e,i,j) have no C comparison in the stated direction. In particular their images in the Stone space of BΣ₃ are disjoint compact sets. A finite quotient η with BΣ₃ fibers separates all the finitely many offending pairs of sets, as in the [original criterion](sigma4-pair-completeness-sandwich-criterion.md). Thus no η-cell meeting the r-fiber contains a point of B(e,i,j) for its missing tuple.

Use the [upper finite forest proof](sigma3-nested-variant-profinite-proof.md) on (α,η) with the pointed table of all (s,F) such that s∈F⊆G[s]. At a repeated root a pair of idempotent flanks has e²=e, F²=F and one actual good witness w of the flank rating, of idempotent η-image p. The induction gives F⊆G[e] and F⊆J(w); this inclusion in the **already admitted graph** is essential. For a middle scalar r∈α(η⁻¹(p)) we must show (e,a r b)∈G for every a,b∈F.

For any a∈F write a=x i y, where i is an idempotent in F and the exterior factors belong to F or are omitted. Indeed F=Fᴺ for arbitrarily large N, and in a sufficiently long product in the finite semigroup F some nonempty interval has idempotent product, by finite Ramsey applied to interval products. Use x,y for the prefix and suffix when nonempty. Likewise write b=x′ j y′. Take r′=y r x′, omitting the optional factors. A representative of r′ in the cell p is obtained by concatenating W upper representatives from w for y,x′ and any point of scalar r in that cell. Those upper representatives keep the η-image p since BΣ₃⊆W, and p²=p. Yet w itself is in B(e,i,j) in that cell. Our choice of η rules out a missing (e,i r′ j). Finally multiply this admitted pair on the left by (e,x) and on the right by (e,y′) whenever these factors were present. They are admitted because x,y′∈F⊆G[e]. This gives (e,a r b), as needed.

The resulting whole flank rating F∪F α(η⁻¹(p)) F is therefore admitted in the pointed graph table. The usual finite cover can replace the intervening factors by the BΣ₃ cell, and all other forest steps are unchanged. This establishes every true pair. This is the upper forest argument only, with the finite-semigroup factorization giving the idempotent target restriction. It does not invoke saturation-completeness as an external theorem.

## What this does to the cutoff

There are at most |E(M)|³|M| tests in (1). For each define Bₘ(e,i,j) using only αw=e and the two upper tests up to stage m of an effective W-test exhaustion. Their regular languages decrease to B(e,i,j) by compactness. Ordinary decidable C separation of Rᵣ from Bₘ(e,i,j) semidecides failure of H. No cofinal recognizing morphisms or approximate source equations w²=w occur. The exact predicate H for every instance is the ordinary three-target W noncoverability above. Consequently an effective cutoff for these tests is equivalent, by effective Turing reductions, to decision of this restricted family of three-target W-covering instances (with contractually idempotent e,i,j): a decision procedure marks all negative H instances, and then one enumerates m until their C separators are all confirmed. Positive H instances never separate. The converse calls separation at the proposed cutoff. A decision procedure for unrestricted W covering would supply a cutoff by this argument; none is assumed in the construction. The general effective stage for the mixed tests is still open.

For the original exact question on A(e,a,b) with an **actual idempotent source**, if all four scalars e,a,b,r are idempotents then H(Rₑ;Rₐ,R_b;Rᵣ) is already equivalent to that question, individually: power the entire witnessing tuple componentwise. More generally the same works when r can be obtained from arbitrarily long products of the scalar choices {e,r}, and a,b from arbitrarily long products of {e,a,b} along all sufficiently large factorial lengths; this is a finite setwise-power test. Choose lower witnesses independently in each of the repeated slots from w and z, and upper witnesses from w,v₁,v₂. At arbitrary nonidempotent scalars a decision of the original quadruple predicate does not follow from (1). The equivalent **graph** test changes which tuples must be decided, with no change to the requested pair graph.

The [two-target hardness reduction](sigma4-sandwich-bound-hardness.md) uses three idempotent endpoint/flank scalars and an idempotent middle. Hence the exact mixed predicates above inherit ordinary pointed W two-target-covering hardness even on a missing sandwich with independently certified flank edges. The three-target upper reduction is for the simultaneous test; it does not assert that testing its individual arms separately suffices.

## A graph-safe cutoff and a bound from an actual separator

A weaker uniform cutoff requires only that the stage-m C tests have separated **every tuple whose proposed endpoint edge is false**. A tuple with a true endpoint and an infeasible joint premise need never be resolved by this condition. This graph-safe cutoff is equivalent in computability to ordinary binary W separation. One direction computes the graph by admitting all nonseparated conclusions at that stage, taking products, and applying the completeness criterion. The cutoff guarantees soundness while every genuine premise survives the approximants. In the other direction, a hypothetical binary W separation procedure identifies all false scalar edges; wait only for the corresponding finitely many successful C separations. This works both for the original approximants and the three-idempotent variant. It does not use a binary oracle to decide exact mixed covering.

There is a direct quantitative conversion which avoids this last waiting step when actual separators are supplied. Let K∈W separate Rₑ from R_{a r b} and let γ be its syntactic morphism, of image size n. Add the at most n² **two-sided word quotients of K** to the W test list. For the original test also demand that the source's γ-image be idempotent. These choices already force a successful C separation of Rᵣ from this regular approximant of A(e,a,b). For the modified test with a=i and b=j idempotent, the same finite W tests suffice with no condition on the source's γ-image.

To prove the assertion, use the syntactic order ≤ on γ-images which preserves acceptance upwards in every two-sided context. The quotient tests give γ(w)≤γ(vₐ),γ(v_b) from the approximate upper witnesses at w. If separation failed, the compactness characterization for this regular approximant would give z≤Cw with α(z)=r. The polynomial inequality gives, in the stable syntactic order,

    γ(w)^ω ≤ γ(w)^ω γ(z) γ(w)^ω.

Indeed the genuine W comparison holds with arbitrary literal contexts also. In the original test γ(w)=γ(w)^ω, so replace the two flank factors on the right upwards by γ(vₐ) and γ(v_b). In the modified test use γ(vᵢ)^ω and γ(vⱼ)^ω instead, by monotonicity of powers; α(vᵢ^ω)=i and α(vⱼ^ω)=j. In either case γ(w)^ω accepts because α(w^ω)=e, and the final right-hand product must therefore accept. That product represents a word of scalar a r b, disjoint from K. This contradiction proves the finite-test claim. A C separator can now be computed by the ordinary lower separation algorithm.

Thus a library containing one separator per false endpoint pair gives a graph-safe stage explicitly: take all their two-sided quotients, and in the original formulation take the product of their syntactic morphisms for the source equation. The latter condition can equivalently be checked by comparing w and w² on those same quotient tests, which characterize syntactic equality. For a prescribed effective exhaustive sequence, any stage refining these finite choices suffices. All the quotients are computed from the finite syntactic tables. An oracle that only answers yes/no for W separation can be used *in the reduction* to identify the false edges before enumerating formulas for their separators. The missing general bound is an effective way to control the necessary upper-level separators, or another way to establish graph safety without such a library.

At graph level there is also a weaker **binary** test using the regular factorized target Rᵢ Rᵣ Rⱼ in place of exact H. If Rₑ is W-nonseparable from this target, (e,i r j) is a true pair. Conversely a positive H witness gives a comparison of w^ω with vᵢ^ω z vⱼ^ω at those respective languages. Thus allowing every such nonseparable conclusion and taking products again yields the exact graph. This is a structural restriction on the witnesses sufficient for pair completeness. It is not a reduction to a decidable lower level.

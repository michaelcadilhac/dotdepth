# Which upper arms must share a pivot?

Fix a finite morphism α on a finite alphabet, extended to the free profinite monoid. Write C=Σₖ₋₁ and W=Σₖ for pure order, k≥2. Say that a pair s→t is true if some W-comparison has these two α-actions. Let G be a sound reflexive product-closed graph. Write H(e;i,j;r) for a simultaneous diagram

    α(w)=e,   z ≤C w ≤W vᵢ,vⱼ,   α(z)=r,   α(vᵢ)=i,   α(vⱼ)=j.

Write D(e;g;x) for a single mixed arm, one w of action e with a C-predecessor of action x and a W-upper of action g. No profinite source idempotence is imposed in either diagram. The [pair stopping criterion](sigma4-sandwich-mixed-covering.md) uses H only to obtain the scalar conclusion e→i r j, with e,i,j idempotent and e→i,e→j already in G. The following reductions concern this implication. They need not reconstruct H.

## Discarding a shared comparison

Assume e²=e, i²=i and j²=j. If **i e i=i**, replace H by D(e;j;i r) and the independent pair e→i. Indeed H gives this D on w², with lower point vᵢ z and upper point vⱼ², by lower reversal. Conversely the polynomial inequality and the reflexive left flank release e→e i r j from D. Multiplication by e→i on the left gives e→i e i r j, as required. Symmetrically, if **j e j=j**, use D(e;i;r j) and e→j. In each direction it suffices that the final product after the extra multiplication equals i r j.

If **both** equations hold, the mixed arm can even be independent of r. Use D(e;i;j), e→j and the ordinary directed C pair r→e. H implies all three. For the converse take independent pivots A for D and Z for the C pair. The product Z A has a C-predecessor of action r j and a W-upper of action e i. Since (e i)²=e i, release with this upper on the left and the reflexive e on the right. Multiply externally by e→i and e→j. The result is

    i (e i) r j e j = i r j.

The independent e→i is available from D. This particular argument, suggested by the audit desk, also works without i²=i or j²=j, given e²=e and the two loop equations. The reflected argument uses D(e;j;i). These are one-way proof rules with an extraction guarantee from H.

A finite generalization keeps the same source length on the lower and upper sides. Compute the positive semigroup

    P = ({e,i,j,r} × {e,i,j})⁺ ⊆ M².

For any (x,g) in P, H supplies D(e;g;x) on wⁿ, using the two synchronized products of length n. For **an arbitrary witness of this D**, put F={e,g}^ω in the finite powerset monoid. Every f in F is an upper action of the powered pivot, by choosing products of factorial length and passing to a limit. Equivalently one can give a finite loop description of each such choice. The sandwich thus realizes e→f x h for all f,h in F. Multiply on either side by any already certified pair at e, or omit that factor. If one of these finite products has target i r j, only the corresponding D needs to be sought. No test of H, D or W is supplied by this finite routing calculation. The actual mixed parameter must be drawn from a sound proof, for example a [staged address diagram](sigma4-staged-address-search.md). Lower and upper endpoints of D must still use the same pivot.

## The published index-two example

In the [14,694-action example](sigma4-index-two-opaque-stars.md#a-true-ordered-pair), each complete frame of a given class A,B,G has the same action. Its first gate p must be read on a frame boundary, resets the data bit and starts the frame. Else the gate sequence is irreparably invalid. On a legal boundary only the frame class matters for both output languages. Repeating an A or B frame has the same effect as one copy, by the language descriptions. The displayed outer release uses e=i=A and j=B. It therefore already has only one nonreflexive upper arm. The second loop equation fails, since a preceding G distinguishes B from B A B in the second output language. This explains why that example alone cannot test the necessity of two simultaneous upper arms.

## A limit of all one-arm releases, even with exact premises

Fix k≥3. Consider the following scalar graph on an arbitrary finite observer. Seed every diagonal. For **every true** D(s;g;x), with no idempotence requirement on s, admit

    s^ω → f x h,          f,h ∈ {s,g}^ω.

Take arbitrary componentwise products. This grants a semantic oracle even for the one-arm premises. A member of a stable set power need not be a power of a single action. The rule is sound by the factorial-limit argument above, with independently chosen traversals on its two sides. It also allows the choice s→g at idempotent s whenever g is idempotent and g s g=g, by choosing a reflexive lower. The obstruction below concerns this graph. It does not cover a proof system with shared equations on live ports, a second simultaneous upper, or a separate arbitrary W rule.

**Claim.** For each k there is an observer satisfying t²=t³ for every action t, and a single two-arm H release with idempotent e,i,j,r, whose endpoint is absent from this whole scalar graph.

### Four payload classes

Use three pairwise disjoint copies of the [strict gates](../sigma4-square-stable-rank-counterexamples.md#strict-comparisons-at-every-level) at levels k,k,k−1. At level d the construction gives q_d ≤_d p_d with a Σ_d test false at q_d and true at p_d, whose syntactic actions satisfy the square identity. In brief start at d=2 with (ab)^ω and (ab)^ω a (ab)^ω, testing for aa. For the next level take the ω-power of fresh-marker p_d, and the same power on both sides of one fresh-marker q_d. The polynomial inequality gives the comparison. Test for the existence of a complete marked payload failing the preceding test, allowing the final payload. When the repeated word contains a marker, the extra copy adds no new complete-gap types, and when it contains no marker, the preceding identity applies in the one affected gap.

On the union data alphabet read the three tests after projection to their respective private alphabets. Use these four disjoint regular truth vectors, with K denoting the third positive test.

    A = 001,      I = 101,      J = 011,      G = 000.

The letter G here names a payload class. There is no graph denoted by G in the rest of this section. Concatenating the prescribed q or p in track order gives respective points a,i₀,j₀,z in the four closures with

    a ≤W i₀,       a ≤W j₀,       z ≤C a.

The test K is in C, holds on A and fails on G. The four class languages and K satisfy the square identity by inverse projection and Boolean closure.

### Two observed languages

Take fresh markers # and $. Words start with a marker and the marker projection is in (#$)⁺. Each marker starts one data payload ending at the next marker or at the end. Define E by requiring every payload to be in A. Define F by requiring the full sequence of individual payload labels to be in

    I⁺ G⁺ J⁺.

In particular a G in F always has both delimiting markers. Two consecutive payloads of a frame need not have the same label.

Use the joint finite syntactic observer α of E,F, marker support, and two extra tests, one for a complete internal gap in G and one for a complete internal gap in K. Internal means between two consecutive markers of either type. The K-gap test belongs to W by marked products, restricting the intervening word to the data alphabet. All these tests satisfy t²=t³. For E,F, changing two to three copies preserves the marker syntax by first and last marker and adjacency on the projection, and the initial-symbol test. With no marker in the repeated factor, only one data gap can change and its class is preserved. Otherwise in a legal repetition the factor contains both markers. The affected interior payload list changes from U t U to U t U t U, where U consists of internal gaps in one copy and t is the seam gap. Exterior gaps are unchanged. The two lists have the same set of labels and the same adjacent label pairs, since U is nonempty. Thus the three required labels and their nondecreasing order are preserved. For each extra complete-gap test only the set of gap types matters. These contextual identity proofs establish the identity on all actions of α.

Put W_b = # b $ b for a payload point b. Take the pivot W_a^ω, the two uppers W_{i₀}^ω and W_{j₀}^ω and the lower W_z^ω. Their actions e,i,j,r are idempotent. The release e→i r j goes from E to F.

### Why no product crosses

Suppose a product goes from E to F. Choose actual W witnesses for each leaf, taking identical points at a diagonal. Their concatenations are respectively in the two clopen languages. We first exclude a complete internal G gap wholly inside **one** leaf of the upper concatenation.

For a diagonal this follows immediately from E. For a release s^ω→f x h containing such a gap, its source and target both contain markers, by W comparison and marker support. Every representative of s contains both markers. Indeed the source leaf can be spelled in its E context by an arbitrarily long factorial repetition of any s representative, and the legal alternating projection forbids a nonempty repeated marker sequence using just one marker type. The same support holds for g by W comparison. In particular every literal s representative contains an internal complete A gap, because each copy in that repetition has such an internal gap.

Use arbitrary finite representatives of all context actions and of x and fixed finite representatives of s,g. Realize each flank f,h by a sufficiently long factorial product over s,g. The resulting word is in F, and the release factor still contains a complete internal G gap by the extra observation. No s block can occur in either flank, since it would supply an A gap. Thus f=h=g^ω, and both flanks have the same spelling Vᴺ for a fixed g representative V and arbitrarily large common factorial N.

The comparison witnessing D gives a W comparison from action s to action g. Its source contains a complete K gap, so V contains such a gap by the extra observation. In F this gap has label I or J. Between corresponding occurrences in the first and last V of the whole release, every complete intervening gap must have that same label by monotonicity. A complete G gap outside this stretch but still inside the release would lie wholly inside the first or last V. It would recur in one of the inner copies of V, also impossible. This excludes every whole-leaf occurrence.

Finally a complete internal G gap in the target must cross at least one boundary of the product. Take the leaf containing its left marker and the later leaf containing its right marker. These are respectively the last and first markers of those leaves, and all intervening leaves are marker-free. The same statements, including the marker types, hold in the source. Indeed absence of markers and the first and last marker types are Boolean Σ₂ observations, preserved both ways by W for k≥3. The data suffix following the first leaf's last marker compares in W to the corresponding target suffix. For any W test on it use the whole-leaf test that some marker of the specified type is followed by that test on a data-only suffix. This is a marked product in W, and the marker is unique under the suffix guard. The corresponding data prefix before the second leaf's first marker works in the same way. Product with the intervening leaf comparisons gives a W comparison from a complete A payload to the G payload, contradicting K.

These cuts on profinite words can equally be obtained on simultaneous finite approximants. Choose a subsequence with the same two boundary leaves for a G gap, then take limits of the corresponding marked factorizations. All needed gap memberships are clopen, and the two exterior cuts are unique by the marker-free guard. This proves the claim for arbitrary products and arbitrary one-arm premises.

For this specific exclusion one could also seed every pair realizable by an actual W comparison whose upper contains no complete G gap, provided the source and target contexts are still tested by the same α. The split argument uses only that leaf invariant and truth of the leaf comparison. It does not justify any unrestricted scalar transitivity step, which can lose the shared profinite middle.

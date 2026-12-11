# A terminal obstruction to bounded-arity Σ₄ substitutions

Put W=Σ₄[<]. For every k there is a finite aperiodic monoid with a genuine W pair missed by the following rule, even at its terminal graph. Start with the diagonal, close under products, and repeatedly choose at most k certified scalar pairs as macroletters. Use **any** valid directed W comparison of profinite words over that macroalphabet, evaluating its left word using the left coordinates and its right word using the right coordinates. Allowing scalar powers or even adding projected transitivity cannot supply the specified missing pair. In particular every fixed finite catalogue of such symbolic comparisons is incomplete.

The proof gives a language Kₖ outside W whose ordered syntactic monoid has every k-generated ordered submonoid in W. Here an ordered monoid is in W if the languages recognized by it using upward sets all belong to W.

## A track with two hidden colors

On a binary data alphabet define the color of a word to be 1 when its first adjacent equal pair is aa and 0 otherwise. The 1 test is alternating words ending a, followed immediately by a marked a and any suffix. The alternating prefix condition is BΣ₂. The analogous bb test and the case with no equal pair give the complementary color test. Thus both colors are in Σ₃.

There are opposite-color profinite points v₀,v₁ with the same full BΣ₂ type. Use t=(ab)^ω, i=t aa t, j=t bb t, v₁=(ij)^ω and v₀=(ji)^ω. The color follows from the first equal pair. The common BΣ₂ type follows from the common piecewise-testable type of t,i,j and the neutral-padding substitution t, as in the [clock decoder](sigma4-clocked-terminal-counterexample.md). In detail, substituting t,i,j for three macroletters sends inverse Σ₂ tests into dot-depth 1/2. Before that substitution pad the two active macroletters on both sides by the ω-power of the neutral macroletter. Inverse tests in the Boolean closure of dot-depth 1/2 then land in BΣ₁, since a fixed literal cluster can contain at most one active macroletter across the unbounded padding. The neutral image t absorbs the extra padding on i,j. The active alternating powers (ij)^ω and (ji)^ω thus agree on every BΣ₂ test.

## A redundant encoding of a higher macro language

For an explicit binary macro language J in dot-depth 5/2 outside dot-depth 3/2, start on three auxiliary letters a,b,c. Put

    g = c a^ω,       d = c a^ω b a^ω,
    u = d^ω,         v = d^ω g d^ω.

The polynomial inequality at the empty-word basis gives g≤DD₁/₂d, since b and a^ω are both nonempty. The next polynomial inequality gives u≤DD₃/₂v. The language J₀ of words with no c a* c factor is Π₂[<] and thus in dot-depth 5/2. Its closure contains u and excludes v. Every c-to-c gap of u is spoiled by b, while v has a clean gap after the c contributed by g.

Encode a,b,c by 01, 001, 0001 using a morphism h and let J=h(J₀). Bounded-window decoding preserves the enriched Σ₃ level on this code, whose validity is a Boolean combination of local factor and endpoint tests. Since nonerasing inverse substitution preserves dot-depth 3/2, h(u)≤DD₃/₂h(v). This gives J∈DD₅/₂ and J∉DD₃/₂, with an explicit pair of witnesses. [Block decoding](../sigma4-binary-aperiodic-separation.md)

Use m=k+1 disjoint copies Aᵢ of the binary data alphabet, with distinct literal markers dᵢ and $. A token has the form

    d₁ w₁ d₂ w₂ ⋯ dₘ wₘ $,       wᵢ∈Aᵢ*.

The token stream is valid if all tracks of each token have the same color. Its skeleton is the sequence of those colors. Define Kₖ to consist of the valid streams with skeleton in J.

The uncolored token grammar is BΣ₂. Indeed its possible endpoints and permitted adjacent pairs of letters and markers characterize it, with ε handled separately. Existence of a mismatched token is a Σ₃ test by marking its boundaries and using a color test in each of two selected gaps. The remaining gaps use their data alphabet guards. Validity is therefore BΣ₃. All these conditions and the readout of the skeleton are first-order definable, so Kₖ is star-free.

Substitute for each macro bit one complete token with v₀ or v₁ in every data track. The two profinite macroletter images have the same BΣ₂ type by congruence, including their common literal markers. On each finite BΣ₂ quotient they have the same image, and its powers are eventually constant. Consequently each inverse BΣ₂ test is finite or cofinite on the macroalphabet and hence lies in dot-depth 1/2. Pullback commutes with Boolean operations and transports marked products by the usual finite offset expansion. For a fixed test, a profinite macroletter can be replaced by a finite word having the same syntactic value for the test and its gap languages. Two-sided gap quotients then give the same finite marked-product expansion as for finite substitutions. It follows that inverse W=PBPol(BΣ₂) tests lie in PBPol(dot-depth 1/2), which is dot-depth 3/2. The inverse of Kₖ is exactly J. Thus Kₖ∉W.

## Any one bounded track suffices to read the language

Fix a track i and any finite length bound N. There is a W language agreeing with Kₖ on every word whose contiguous Aᵢ-factors have length at most N. On valid streams interpret the macro positions by the literal markers dᵢ. Because the selected track has bounded data length, its color can be checked by listing the finitely many possible words up to N followed by its next marker. Both color predicates have existential-universal two-block definitions in pure order, found by marking the consecutive letters of the bounded segment and its boundary. Complementing on the bounded valid domain interchanges these two finite lists. The macro domain, endpoints and successor likewise have both two-block definitions. Thus, on this domain, every interpreted atom and its negation can be expressed in Σ₂.

Relativize a macro Σ₃ formula with successor and endpoints that defines J. Its Boolean matrix of interpreted tests has a Σ₂ definition, and the leading existential block of that matrix merges with the last existential block of the macro formula. This gives a raw Σ₄ test on the bounded-track domain. Intersect it with stream validity, which belongs to BΣ₃⊆W, and handle ε separately. The resulting language agrees with Kₖ on the required full domain, since malformed streams are rejected.

Now let μ map any at-most-k-letter alphabet into finite raw words. There is some private track i for which none of its nonempty images lies wholly in Aᵢ*. Otherwise at least k+1 nonempty images would be needed, one in each disjoint alphabet. Every contiguous Aᵢ-factor of μ(w) can meet at most two nonempty image blocks, since any wholly internal nonempty block would lie in Aᵢ*. Its length is therefore uniformly bounded by twice the maximum image length. After adding arbitrary fixed left and right contexts x,y the same assertion holds with the extra bound |x|+|y|. Thus

    {w : x μ(w) y ∈ Kₖ} ∈ W

for every pair of contexts. Use the bounded-track representative just constructed, then take its word quotients and inverse ordinary morphism.

## The missed scalar pair

Let α:A*→M be the ordered syntactic morphism of Kₖ, with order s≤t when every two-sided context accepting s also accepts t. Since Kₖ is star-free, M is aperiodic. Choose any k generators of an ordered submonoid S of M, and lift them to finite raw words. The preceding result applies to this substitution and every raw two-sided quotient of Kₖ. For every upward set U in S and s∈U,t∉U, the inherited order gives s≰t and hence some two-sided Kₖ context accepting s and excluding t. The inverse contexts are W languages on the k-generator presentation. Intersect over t and unite over s to define the full inverse of U in W. Any other presentation into S factors through this one by word substitution. This proves that S is in W.

For at most k certified macroletters (sᵢ,tᵢ) belonging to the syntactic order of M, write β_L,β_R for their two coordinate morphisms. If p≤W q over the macroalphabet, the k-generated image of β_L is in W, whence β_L(p)≤β_L(q) by its principal upward set. Also β_L(q)≤β_R(q) by pointwise order on the letters and continuity of multiplication. Thus every macro rule returns a pair in the syntactic order. The diagonal, products and powers are in that order as well, and the order is transitive. This induction covers the whole terminal iteration, with no bound on its number of rounds.

Write ν for the redundant hidden-color substitution. The explicit witness points are νh(u) and νh(v). The inverse-image calculation sends every W test through ν to dot-depth 3/2, so the two points really are W-comparable. Their scalars s=α(νh(u)) and t=α(νh(v)) accept and reject Kₖ respectively. They are outside the syntactic order, as seen in the empty context. The bounded-arity iteration therefore misses this pair. This certifies both the genuine edge and its terminal omission. For a fixed k the regular input can be minimized to obtain a multiplication table, and the two displayed ω-terms then identify the missed scalars directly.

In particular no bounded-variable family of universally valid Σ₄ pseudoinequalities characterizes this ordered pseudovariety, since M satisfies all of them through its small generated submonoids. The terminal graph conclusion starts from diagonals, or from extra seeds already in the stated syntactic order. It does not cover an additional unbounded-arity transfer from a lower separation oracle.

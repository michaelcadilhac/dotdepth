# Independent comparisons suffice when both loop equations hold

Fix k≥2, W=Σₖ[<], C=Σₖ₋₁[<] and a finite morphism α. Suppose e²=e, i e i=i and j e j=j. Assume three **independent** true pairs, witnessed as follows.

    A ≤W I,       B ≤W J,       R ≤C Z,
    α(A)=α(B)=α(Z)=e,     α(I)=i,    α(J)=j,    α(R)=r.

Then **e→i r j is a true W pair**. The points A,B,Z may be completely different. Only products, powers, reversal and polynomial insertion are needed. Thus ground or staged premises give the same kind of certificate. Neither i²=i nor j²=j is needed.

## Put the two upper words in the lower comparison

Reverse the two W comparisons at C, obtaining I≤C A and J≤C B. Consequently

    I R J ≤C A Z B.

Put U=A Z B. Its action is e, and polynomial insertion yields

    U^ω ≤W U^ω I R J U^ω.

Multiply by the two independent W comparisons on the outside. The resulting comparison is

    A U^ω B ≤W I U^ω I R J U^ω J.

The two actions are e and i e i r j e j=(i e i)r(j e j)=i r j. The outer copies of I and J are reused literally. The [failed independent product](staged-proof-search-handoff-addendum.md) put two unwanted e factors next to r. Lower reversal puts i and j at exactly those two places instead.

For the [mixed graph criterion](sigma4-sandwich-mixed-covering.md#a-bounded-arity-criterion-with-idempotent-target-scalars), when both loops hold and the two flank pairs are already admitted, the ordinary lower pair r→e suffices to add this endpoint. Every true simultaneous premise implies the three independent pairs. This replaces the implication used for graph completeness and does not claim that its simultaneous premise holds. At level four the additional test is ordinary Σ₃ separation. This supersedes the linked D(e;i;j) premise in the [two-loop reduction](sigma4-scalar-interface-compression.md#discarding-a-shared-comparison).

## A finite test for more general flanks

Let F be the subsemigroup of admitted W uppers at e, and T the subsemigroup of true C predecessors of e. Both contain e and F is contained in T by reversal. Write F¹,T¹ for adjoining permission to omit a factor. For every r in T the same calculation gives

    e → u e v r w e z,        u,z ∈ F¹,     v,w ∈ T¹.

Use a product of independent C comparisons for the interior v r w, keeping the actual r comparison even when the other factors are omitted. Thus a proposed endpoint i r j follows whenever i belongs to F¹ e T¹ and j belongs to T¹ e F¹. Testing the final product directly can succeed even when the flanks individually fail these conditions. All these tests are finite once the current graph and lower pair graph are available.

For idempotent i in F, the condition i e i J i is also sufficient for either flank. In the local monoid i M i, the element i e i is then a unit by finite stability, so (i e i)^ω=i. A sufficiently long positive power spells i with an internal e and all other factors in F. The same applies to j. This permits nontrivial local groups.

## Exactly one loop

Suppose i e i=i, e²=e and j²=j. Write D(e;j;t) for the existence of one pivot X with α(X)=e, a C-predecessor of action t and a W-upper of action j. Alongside the independent W pair e→i, it suffices to have D(e;j;i) and D(e;j;r) **on separate pivots**. Multiply the two pivots in order. The product has action e, a lower of action i r and an upper of action j. Insert that lower between powers of the product and replace the right flank by the powered upper. Multiplying on the left by e→i gives i e i r j=i r j. In particular a W upper fork at i,j gives the first D by lower reversal. Having the fork and the separate j-arm with lower r therefore suffices. A genuine mixed pivot implies both D premises.

Neither D premise can be suppressed in this test even if the arm D(e;i;r) is granted. The following counterexamples work for every k≥2. Use three disjoint [strict level-k gates](../sigma4-square-stable-rank-counterexamples.md#strict-comparisons-at-every-level) on the data and a token consisting of a literal color 1 or 2, data, and a final dollar marker. Give the labels A,I,J,G the gate bit vectors 001,101,011,000 respectively. The third gate test K is true at A and false at G. At any common allowed color the concrete tokens made by concatenating the indicated low and high gate words satisfy G≤W A≤W I,J when defined.

Use the joint syntactic observer of two regular stream languages

    E = A⁺,         F = I (A* I)* G⁺ J⁺.

Disallow every token whose color and vector are not listed below. Any complete token of an allowed label has the same action as any other of that label, since both boundaries are forced in an accepting context. The respective actions e,i,j,r of A,I,J,G are idempotent by the same substitution argument. The language F accepts arbitrary A runs between consecutive I tokens, so i e i=i. In contrast j e j differs from j in the left context I G. The e-fiber lies in E and the i r j-fiber lies in F.

* In the first instance let A,G have both colors, I only 2 and J only 1. The two actual arms D(e;i;r) and D(e;j;r) use colors 2 and 1 separately. The W separator requires that, if color 2 occurs, the last 2 has a complete K token there and either ends the stream with that token or has another K token immediately after it. All E streams pass. In F the last 2 either belongs to G, or is the final I immediately before G. In both cases the test fails. Hence D(e;j;i) cannot be omitted.
* In the second instance let A,I have both colors, J only 1 and G only 2. There is a common upper fork at color 1, hence D(e;j;i), and D(e;i;r) at color 2. Now every F stream has its last 2 in G, so requiring K at the last 2 when present separates E from F. Hence D(e;j;r) cannot be omitted even with the stronger upper fork.

These separators use literal boundaries, K on the data-only interval, an empty gap between successive tokens, and a suffix with no further 2. These are W predicates by marked products, universal guards and the disjunction with absence of 2. In the first instance the token chosen immediately after the last 2 has color 1. Both observers can be taken in the identity t²=t³. A marker-free repetition in legal syntax affects one data interval and preserves the gate bits. For marker-containing repetitions use the [seam argument](sigma4-covering-to-binary-separation.md#stability-of-the-observer). Membership in F is determined by first label I, last label J, presence of G and allowed adjacencies I→I,A,G, A→A,I, G→G,J and J→J. All self-loops are allowed. Repetition preserves the required information even when the only affected token is duplicated.

The reflected results hold with the two flanks exchanged and the word order reversed. These are exact limits on dropping premises in the stated implication. They do not characterize feasibility of the original mixed pivot for a given observer.

## Exact force of independent data on a finite semigroup

Here is a sharpness result preserving a whole prescribed multiplication table. Let T be a finite semigroup, F a subsemigroup containing the idempotent e, and put

    D = F ∪ F¹ e T e F¹.

In every observation with these action products, independent W arms from e to F and independent C comparisons from T to e force all W arms from e to D. Indeed the second part uses just the insertion e→e t e for t in T and multiplication by optional arms from F. The set D is a subsemigroup. In addition D¹ e T e D¹ is contained in D. Both assertions follow by keeping the first and last displayed e in the expanded product and absorbing all intervening factors into T.

Suppose every t∈T dividing e belongs to D, that is, e∈T¹ t T¹ implies t∈D. Then there exists a finite observer containing an isomorphic copy of the semigroup T in which every t∈T satisfies t→C e and **the W uppers of e inside that copy are exactly D**. The assertion concerns a semigroup embedding, with no requirement that a possible identity of T map to the empty word. Thus, on this class, even knowledge of the entire prescribed multiplication table cannot justify an additional W arm using just the indicated independent premises.

Use complete tokens with two possible start colors, ordinary and special, followed by data and a fresh end marker. On the data take one private strict level-k gate for every ordinary non-e label in D and one for every special non-e label in T outside D. The e vector has every ordinary gate low and every special gate high. At either color it gives label e. At ordinary color, raising exactly one ordinary gate gives its non-e label. At special color, lowering exactly one special gate gives its non-e label. Disallow every remaining color and vector combination. Let K be the conjunction of all special gate tests, allowing the constant true test for an empty family.

For each t in T observe the language of nonempty legal token streams with product t. In the joint syntactic morphism every such stream has one action depending only on t. The two exterior markers force token boundaries in every accepting context, so substitution of a stream of the same product preserves every observation. Distinct products are distinguished by the empty context. Concatenating streams proves the claimed semigroup embedding. Ordinary tokens give e≤W d for d in D by the corresponding gate comparisons. Lower reversal gives d≤C e. Special tokens give t≤W e, hence t≤C e, for every t outside D. These comparisons use explicit ground words on the separate tracks.

Every stream of action e contains only labels in D, since each of its factors divides e. Every special token in it consequently has label e. The W test requiring either no special token, or K at both the first and last special tokens, holds on this whole fiber. The two selected sites use a prefix or suffix without the special color and a literal complete data gap. Transfer forces the same test on any target fiber admitting a W upper. On legal streams, any special token satisfying K has label e. With zero or one special token the whole product lies in D. Otherwise the prefix and suffix outside the two extreme special tokens have products in D¹ and the middle is in T or empty. Thus the product belongs to D¹ e T e D¹ or D¹ e D¹, both contained in D. This proves exactness. In fact the single displayed test separates the e-fiber from every embedded action outside D.

The divisibility hypothesis enters only in proving that this test holds on the entire e-fiber. If some t outside D divides e, its special token can occur in an e spelling. Labeling such an occurrence by the upper-only test K would invalidate the specific construction. No claim of an exact universal closure without that hypothesis is made.

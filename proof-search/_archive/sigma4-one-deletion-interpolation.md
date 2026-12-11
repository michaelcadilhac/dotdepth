# One deletion at a prescribed cut is insufficient

The [directed interpolation lemma](sigma4-rigid-power-descent.md#an-interpolation-lemma-for-directed-comparisons) supplies for x≤_d U V a cut x=a b and points p,s with

    p a prefix of U,      s a suffix of V,      a≤_d p,     b≤_d s.

It does not supply p s≤_d U V. At every d≥3 this strengthening can fail even if the four endpoints x,U,V,U V of the original comparison are allowed to change within fixed regular conditions. Thus an exact lower comparison in a mixed pivot cannot in general be decomposed into two independent comparisons to retained factors and a final comparison justifying removal of the intervening material.

## Witness and domains

Use three disjoint [strict gates of level d](../sigma4-square-stable-rank-counterexamples.md#strict-comparisons-at-every-level). Each has a lower token payload q≤_d p and a Σ_d test false at q and true at p. Use fresh delimiters and tokens # payload $, with payload over the three data tracks. Apply each test to its own erasing projection, calling the positive tests L,J₀,K respectively. The four token languages A,I,J,G are specified by the three truth vectors

    A=001,     I=101,     J=011,     G=000.

Require x in the closure of A⁺, U in the closure of I⁺G (one final G) and V in the closure of J⁺. These are regular tests. They can be imposed in an observer satisfying t²=t³ for A⁺ and J⁺. The singleton final G constraint is only used to guarantee that **every** complete G retained in a prefix ends that whole prefix. No variety assertion for all the tests is needed.

Take one actual token of each label by concatenating the prescribed lower or upper gate points in track order. Write the same letters for these tokens. Then G≤_d A≤_d I,J. In particular G≤_{d−1} A and polynomial insertion gives

    x=A^ω ≤_d I^ω G J^ω=U V.

This is an ordinary ground comparison. The omitted inference is more restrictive than the full comparison calculus.

## Why no replacement works

Assume now any role choices in the indicated regular closures, and a factorization as above with the additional comparison p s≤_d U V. Then x≤_d p s≤_d U V. These three points agree on Boolean Σ₂ by d≥3. In particular p s has complete stream syntax and at least three tokens. Stream syntax uses the first and last symbols and the allowed adjacencies of # and $ on the marker projection. Existence of a forbidden adjacency on that projection is Σ₂. Token count lower bounds are existential.

If p includes the full G token, it ends there, so its last token fails K. But a also ends in $, by preservation of the last symbol. As a prefix of x it then ends with an A token. The test for a final complete K token is Σ_d, contradicting a≤_d p. Hence the complete tokens wholly in p are all I, and those wholly in s are all J.

There can be only one other token, the token split by the cut p|s. If present, its opening marker is the last marker of p and its closing marker is the first marker of s. The same marker facts hold on a and b by Boolean Σ₂ agreement. The data suffix of a after this last # compares at level d to the corresponding suffix of p. Indeed lift each Σ_d test by requiring a # followed by that test on a data-only suffix. Such a # is unique. The analogous prefix test works for b,s. Multiply these comparisons. The crossing payload in x is A, so the crossing payload in p s satisfies K. No assertion that this hybrid belongs to one of the four vector classes is necessary.

Thus the token sequence of p s is an I stretch, possibly one K token, then a J stretch. If it has no pure I stretch, the second token satisfies J₀. This is impossible in U V, whose second token is I or G. If it has no pure J stretch the penultimate token satisfies L, equally impossible. Otherwise p s has either two consecutive tokens satisfying L,J₀ or three consecutive tokens satisfying L,K,J₀. Neither test holds on I⁺GJ⁺. All these are positive Σ_d tests by literal marked products with data-only payloads, empty seams and any required exterior pinned. This contradicts p s≤_d U V.

Every argument about a cut in a regular stream can also be made on finite approximants to that cut. Factorizations with a designated marker or exterior are compact, the permitted token classes are clopen, and the marker-free guards give uniqueness at the split. The obstruction concerns one particular interpolation condition, including its existential scalar-domain version. It does not preclude a proof with intermediate replacements on both retained factors or with a shared mixed binder.

# A phase obstruction for overlapping gap actions

At every k≥3 there is a genuine directed Σₖ comparison with a periodic upper-level anchor whose individual Σₖ₋₁ predecessor action sets are FO-pointlike. Every bounded window of the other role can be matched to an anchor window using these sets, including the two ends. Nevertheless the two **whole actions are FO-separable**. The obstruction applies even to two colors with a single shared action. The directed comparison itself has ground witnesses, so the result rules out a reconstruction by one common FO theory and leaves open unrestricted ground or staged extraction.

## Construction

Put r=k−1. Use two disjoint copies of the [strict level-r gate](../sigma4-square-stable-rank-counterexamples.md#strict-comparisons-at-every-level). Each gives qᵢ≤ᵣpᵢ and a Σᵣ test Fᵢ false at qᵢ and true at pᵢ. Evaluate the tests on the corresponding erasing projections of a data word. Add a fresh padding letter c and frame every data word by literal delimiters # and $. Label a complete token P if its gate bits are 10 and its c count is even, Q if its bits are 01 and its c count is even, and Z otherwise.

Use the joint syntactic observer α of the following two regular stream languages, where expressions describe complete token labels.

    Y = (PQ)⁺
    X = (PQ)⁺ P (ZZ)⁺ P Q (PQ)⁺

Each token of a given label has one fixed action. In an accepting context its two markers force precisely one entire token, and substituting another token of that label preserves both languages. Write P, Q and Z also for the respective actions. They are distinct, as seen by completing a token to PQ on the appropriate side.

Use the following framed ground terms.

    A = # p₁ q₂ c^ω $
    B = # q₁ p₂ c^ω $
    C = # q₁ q₂ c^ω $
    T = (AB)^ω
    D = A C^ω A B
    U = T D T

The token actions of A, B and C are P, Q and Z. Multiplication gives C≤ᵣA,B. In the aperiodic theory C^ω and C^(ω+1) agree. Therefore

    D ≡FO A C^(ω+1) A B ≤ᵣ A (BA)^ω B A B ≡FO T.

The middle comparison uses C^(ω+1) ≡FO (CC)^ω C and the two componentwise comparisons. The final equivalence follows by rotation and absorption. Polynomial insertion at T now gives T≤ₖU. The terms belong to the closures of Y and X respectively, by simultaneous factorial approximation. In particular T and U agree on Boolean Σᵣ.

## Local supports and the global failure

Every Σᵣ predecessor of A is a complete token. A violation of either boundary, the number or order of delimiters, or the data alphabet can be witnessed by a Σ₂ test false at A. No such predecessor can be Q because the positive second gate test would transfer to A. Both P and Z occur by A and C. The exact predecessor action set is thus {P,Z}. It is FO-pointlike even by ground terms, since changing the padding of A to c^(ω+1) preserves its FO theory while giving Z. The analogous set at B is {Q,Z}.

Consider the label streams of the factorial approximants of U. For any fixed window size, eventually no window meets both forced P tokens on opposite sides of the Z stretch. Its visible P and Q tokens alternate in the correct positions on the side it meets. Fill any Z positions by the appropriate phase of the alternating anchor. Every such window therefore admits an anchor placement. Prefixes and suffixes match the actual prescribed ends. In particular, using the two support sets as letters in the powerset monoid, the anchor itself has a uniformly recurrent periodic skeleton.

The actual whole streams give the opposite conclusion. Test whether the first gate bit alternates from token to token, using the data between consecutive markers. This is FO by relativization of F₁ and the FO definition of adjacent complete tokens. Every Y stream passes. Every X stream has two tokens forced to have first gate bit one at odd distance, separated by a positive even number of Z tokens. Whatever bits those tokens carry, alternation fails. Since α recognizes X and Y, this separates the two entire α-fibers. In particular no choice of representatives, even arbitrary profinite ones, can place their actions in a single FO-pointlike set.

The shared Z can be realized at either local FO type, while the same occurrence cannot change phases independently for overlapping windows. The [uniform recurrence argument](sigma4-morphic-address-credits.md#what-survives-after-forgetting-literal-image-equations) requires one consistent lifted stream or another way of proving the common Green relations. Bounded local eligibility by the union of the available types does not supply that hypothesis. A simultaneous scalar construction must be able to retain the directed insertion, or an equivalent global comparison, on this family.

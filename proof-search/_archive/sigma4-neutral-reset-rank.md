# Stationary comparison types for nonparallel reset expansions

[Checker and term construction](../../experiments/sigma4_neutral_reset.py) · [Shared crossing regression](../../experiments/test_sigma4_neutral_reset.py) · [Rank binder](sigma4-rank-limit-implementation.md)

## A general sufficient certificate

Suppose a [normalized ranked proof](sigma4-ranked-token-matching.md) with arbitrary permanent edges has a new substitution ρ by ground ω-terms. Require the intended factorial action on every token, true proofs of all permanent edges on the **new** seeds, and all growth tests on their new supports. If

    ρ(h(i)) ≡_{BΣ₄} ρ(i)      for every token i,

then every level-one through level-four output comparison holds under ρ, with all token products preserved. Rerun the rank proof with these seeds. Every finite unfolding has the same BΣ₄ types as the seeds by congruence. Its rank conclusions therefore imply the claimed full comparisons on the seeds themselves. In detail, for each formula and sufficiently high rank the expanded endpoints satisfy the formula implication, and the two stationarity bridges identify its truth on both sides with the unexpanded endpoints. This is a check on ground terms. It introduces no upper comparison oracle on opaque limits.

## A construction across reset transitions

Let S be an invariant nonempty token subset and suppose each h(s), s∈S, is nonempty. Every other token i has expansion L_i i R_i with L_i,R_i over S, possibly empty. Suppose the actual ground seed actions m_i are the intended eventual factorial actions. The m_s for s∈S lie in one subgroup of identity e, and e m_i e=m_i on every token. No aperiodicity or uniformity of the permanent matches is required. This includes h(A)=AAA and h(B)=ABA whenever these finite action conditions hold.

Take E₁ to be the ω-power of a listing of the seed words β(s), s∈S. It has action e and the universal scattered language over their union of supports. Given F=E_(l−1), take E_l to be the ω-power of a listing of F and all F β(s) F. All listed actions belong to that subgroup, so the resulting action is again e. By the [neutral padding lemma](sigma4-pointlike-substitution.md#padding-a-verified-library-to-raise-its-common-type-by-one-level) and induction,

    E_l β(s) E_l ≡_{BΣ_l} E_l.

Indeed F and the displayed blocks have one BΣ_(l−1) type. Padding by F is absorbed literally by those blocks, and the two macro words before and after insertion have equal scattered languages. Set E=E₄ and ρ(i)=E β(i) E for **every** token.

Every action is correct. Permanent comparisons hold by common contexts. Growth still has one nonempty support on its indicated alphabet since the same E has been added everywhere. All neutral letters now agree with E on BΣ₄. Their nonempty products do too. Therefore ρ(h(i)) agrees with ρ(i) on BΣ₄: the unique surviving i keeps its two E flanks and all intervening neutral factors are absorbed. This proves the general sufficient certificate. The verifier constructs the terms, checks the finite hypotheses and leaves derivation through this lemma separate from the smaller register table.

## A common nonperiodic prefix and three simultaneous strict crossings

The regression uses three disjoint seven-state gates, each acting only on its own alphabet, and two neutral tag letters 0,1. The common observer stores the full transformation on all 21 states. In the first gate use the strict level-three pair p₃≤₃q₃. In each of the other two use the strict level-four pair p₄≤₄q₄. These are formed from the [polynomial gate calculation](sigma4-equation-register-experiment.md#theorem-on-historical-power-ports) in their own alphabets. In order of gates form

    β(a) = 0 p₃ p₄ p₄,     β(b) = 1 p₃ p₄ p₄,
    β(U) = 0 q₃ p₄ p₄,     β(X) = 0 q₃ q₄ p₄,     β(Y) = 0 q₃ p₄ q₄.

Use h(i)=ab i ba on these five tokens. The prior permanent edges a→U at level three and U→X,Y at level four are pointwise expansion compatible, and have four different endpoint actions. The neutral a,b component and each of U,X,Y are in different recurrent components. At every positive grouping depth both U and its permanent partners have only one occurrence of themselves in addition to the same neutral alphabet. They cannot be made parallel lanes of the [parallel-component presentation](sigma4-parallel-component-transfer.md) by grouping its powers. On the same observer the test includes a separate ordinary level-two reset proof C↔CC and C→V, with h(C)=CCC and h(V)=CCCVCCC, seeded by β(a),β(U), and growth on C,V. The neutral set is a,b,C.

The test constructs the common replacement and checks, among other things, the actual product comparisons

    ρ(aa) ≤₃ ρ(UU),        ρ(UU) ≤₄ ρ(XU), ρ(UY).

The same two U occurrences are used on both arms. The ordered pair on C,V is also verified in the ordinary proof table. Removing a necessary neutral letter fails the shape test, and adding U to the neutral group fails the action test.

The original five expansions give genuinely non-ω witnesses. Erase the three data alphabets and retain only 0,1. Every sufficiently high expansion starts with the preceding iterate of a. Its limiting tag prefix is the fixed infinite sequence for 0→01010, 1→01110 starting in 0. The bit in position n, starting at zero, is determined by the least significant base-five digit other than 2, using leading zero digits as needed. It is zero for 0 or 4 and one for 1 or 3. This follows directly from the five offsets: only offset 2 preserves the input bit.

For a proposed period p=5^v q, 5 not dividing q, take arbitrarily large n with the first v low digits all 2. In position v choose digit 0,4,0,1 when q mod 5 is 1,2,3,4 respectively. The decisive digits for n and n+p give different bits. There is no eventual period. Every infinite ground ω-term has ultimately periodic finite prefixes, by induction on product and power, and erasing a fixed set of letters maps a ground term to a ground term. Thus these original limit terms are non-ω. The simultaneous ground replacement nevertheless preserves the requested finite actions, comparisons and products. The tag-prefix condition is a diagnostic on the original terms, never an imposed equation on the replacements.

Run from the nested project directory

```sh
(cd experiments && PYTHONDONTWRITEBYTECODE=1 python -m unittest -q test_sigma4_neutral_reset)
```

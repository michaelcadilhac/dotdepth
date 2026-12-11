# A regular address match lost by every choice of return bands

The [synchronous-return construction](sigma4-synchronous-return-elimination.md) preserves its verified token comparisons. Applying that construction to the emitting automata of an [automatic-address proof](sigma4-automatic-address-credits.md) need not preserve even an exact regular order isomorphism of the two root words. This holds on a unary tape with one digit track, no imposed raw equations and an idempotent scalar observer. All states emit at every positive expansion height. Independent choices of the return bands cannot fix the example.

## The two roots

Write τ(a)=ab, τ(b)=ba. For every binary word W of length 1, 2 or 3, make a state with output W. Split τ²(W) into four consecutive blocks of length |W| to obtain its four ordered children. Add a fresh state R with output ab and children

    a, bb, ab, aab.

Retain the part reachable from A=ab and R. In particular A has children A,B,B,A with B=ba. The concatenated output of R's children is abbabaab = τ²(ab). No child ever returns to R. With h the child expansion and β the output, induction gives

    β h^n(A) = β h^n(R) = τ^{2n}(ab).

All seed words here are nonempty. The first children of A and R have lengths in ratio 2 at every height. For any common grouping h^N, N≥1, the leftmost descendants still have this ratio. An expansion-compatible permanent comparison between the roots at level ≥2 would force comparisons of those first descendants at every future height, by the pointwise token condition. Distinct finite lengths preclude that in either direction by scattered length tests and their negations. This remains true after any common finite advancement of the seeds.

To use a literal one-letter-or-ε emitter, take states (W,c) where c is the preceding output symbol or ε. Emit c and on digit j in {0,1,2,3} enter

    (child_j(W), symbol j of β(W) if present, else ε),

using zero-based indices. Start at (A,a) and (R,a). On n+1 digits this emits exactly the preceding n-step words, since the last digit reads out one symbol. Every state has nonempty output after one or more expansion steps. The first descendants again have unequal positive-height lengths. The two ordinary first-ray states (A,a) and (a,a) are fixed on digit zero.

Ordinary minimization as a deterministic output automaton makes no further identifications here. Different carried outputs differ on the empty input. Different ordinary W with the same carried output differ on some one-digit input, since the four readout symbols recover W. Only R and A spell the same word, and input 01 distinguishes them because the first children have different readouts on digit 1.

**Regular matching.** For n≥1, let i be the first digit, v the integer given by the remaining n−1 expansion digits and j the readout digit. Put m_i equal to the length of child i's spelling, with s_i the sum of earlier child lengths. On the A side the lengths are (2,2,2,2), and on the R side they are (1,2,2,3). The emitting condition is j<m_i and the raw position is

    s_i 4^{n−1} + m_i v + j.

Equality of these positions on the two sides is synchronous regular. Guess the finite choice of first and last digits and check the constant-coefficient digit sum by bounded carries from the right. The two shorter tape cases use finite tables. This is an order-preserving bijection with equal letters by the word identity. Restrict it to interval pairs on which it is onto in both directions, a regular check by projection and complement. Giving these pairs infinite credit at every level and zero elsewhere meets both cut and switch promises. No morphic identity is imposed on the eventual output ports.

## Independent schedules still disagree

Use the unaltered return rule on this presentation with singleton permanent classes. Group by g=h^N, N≥1, and set L=4^N. Use depth K, advance the seeds by g, and wrap the two fringes of each chosen return by ω as in the construction. Allow any disjoint positive depth bands on the two extreme rays, with the first-ray band [r,r+d], r,d≥1 and r+d≤K. The bands may be chosen independently at different states. The argument also permits extra common seed advancement by any fixed number of h steps. We compare the first modified expansions of W=A and W=a, or their literal emitter versions.

Both rays stay within their ordinary length class. The leftmost branch is W all the way down, while the last component child already lies in a different first-level subtree. For the emitter, the last child on the final digit can carry ε, but it returns to (W,a) on the next zero. Thus the last-ray wrap does not modify the first-ray subtree. At depth r+d the center is untouched. Its raw length is

    q = |W| L^{K−r−d+1}

in the word version, divided by 4 in the literal emitter version (the advanced seed always supplies the readout digit). Extra advancement by t steps multiplies this by 4^t. In each case q is a power of two.

Let T be the right-infinite Thue–Morse word starting with a. The unwrapped root words are prefixes of T. The first-ray wrap has empty left fringe. Its marked ancestor starts at position zero, so the modified word has initial segment

    T[0:q] · (T[q:L^d q])^ω.

For any finite prefix calculation the power of this nonempty finite word supplies arbitrarily many copies. Write H=L^d. The modified prefix first disagrees with T at exactly

    p(W) = (H+1) q.                                               (1)

Indeed, the first Hq letters are unchanged. The next q letters copy block 1 instead of block H, both indexed by a number with one binary 1. The following letter copies the first letter of block 2 instead of block H+1. These indices have respectively one and two binary 1s. Here blocks are of length q, and the letter of T at position u is b exactly when u has odd binary digit sum, directly by τ. Since H≥4, the copied block 2 lies within the repeated fringe.

The 2-adic valuation of (1) is odd for A and even for a. In fact H+1 is odd, and q is |W| times an integral power of 4. Hence the two errors cannot coincide for any of the allowed schedules. At the earlier error one modified word reads b and the other still reads a.

Subsequent rounds preserve these finite prefixes because the first token of the modified expansion of each of A and a is itself, already supplying an infinite initial word. R is transient and its grouped expansion starts with a, so after two or more rounds it has the same indicated prefix as the modified a. This also holds in the literal emitter, where the first descendant of (R,a) is (a,a). Consequently the two compiled roots disagree on a finite prefix. Each exact nonempty prefix is a Σ₂[&lt;] test by existentially naming its positions and universally excluding other positions up through the last one. Neither directed comparison holds at any level from two onward.

## Scope and regression

The observer sending both letters to the zero of {1,0} has x²=x³. All nonempty root words have value zero before and after compilation. The [regression](../../experiments/test_sigma4_one_limb_stationary.py) checks both presentations using the actual compiler and computes the separating letter by capped lengths and indexing in the ground DAG. From the repository root run

    cd dotdepth/experiments
    PYTHONDONTWRITEBYTECODE=1 python -m unittest -q test_sigma4_one_limb_stationary

This is a failure to transport a given guard through the fixed construction, including arbitrary choices of its depth bands. A new presentation that first identifies the two role words by their regular isomorphism can avoid the failure. The scalar pair itself has the common ground witness a. The example does not decide whether every one-limb scalar conclusion admits some ω replacement.

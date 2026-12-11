# Periods invisible to every positive unary selector

Fix j≥2 and m≥j−1. There is an explicit ground power T=H^ω of rank m+2 such that

1. every ground term with the same Σⱼ theory as T has rank at least m+2,
2. no unary Σⱼ predicate has a bounded number of marks per copy and a nonzero mark in deep interior copies of **any** periodic presentation of that theory.

The second conclusion also covers every unary Σ_{j−1} predicate. The predicate may inspect the entire unannotated word with its actual free position. It may depend on the term and the proposed presentation. It cannot use an extra given predicate for copy boundaries. The bound may be any fixed finite constant. For j=3,m=2 the example has a rank-three period and a rank-four target. No rank reduction modulo Σ₃ can bring it into the rank-three [powered-anchor calculation](sigma4-powered-anchor-actions.md).

More precisely, let G be any ground term with G^ω and T agreeing on all Σⱼ sentences. Replace every ω in G^ω by a common factorial exponent n and mark raw positions by a fixed unary Σⱼ formula φ. If the number of marks in **each** G copy is bounded by K for all large n, then no mark can occur in a copy having a full G copy on both sides, for all sufficiently large n. The proof actually gives a bound on the number of literal token starts between every mark and at least one global end. This is a statement on whole Σⱼ theories and all such selectors. It does not assert that lower actions are uncomputable or rule out splitting an anchor by other means.

## A fork of comparable colors

Use the [strict tower](sigma4-ground-anchor-rank.md#failure-of-finite-theory-lists-one-rank-later-at-level-three)

    q₁=a,    p₁=ab,
    q_{i+1}=(hᵢ pᵢ)^ω,           p_{i+1}=q_{i+1} hᵢ qᵢ q_{i+1},

with a new literal hᵢ each time. Scattered inclusion followed by polynomial sandwiches gives qᵢ ≤ᵢ pᵢ. Their ranks are i−1. Let K₁ mean that b occurs, and let K_{i+1} mean that two successive hᵢ positions have a gap failing Kᵢ. This is Σ_{i+1}: existentially mark the positions, exclude intervening hᵢ universally and use the relativized Πᵢ test. On sufficiently large common factorial approximants Kᵢ holds on pᵢ and fails on qᵢ. For i≥2 the two points agree on BΣ_{i−1}.

On disjoint new letters d₁,…,d_m put

    W₁=d₁^ω,       W_{i+1}=(d_{i+1} Wᵢ)^ω.

Use four fresh literal symbols #, !, |, $ and three macroletters A,B,C with substitution

    μ(A) = # W_m ! qⱼ | qⱼ $,
    μ(B) = # W_m ! pⱼ | qⱼ $,
    μ(C) = # W_m ! qⱼ | pⱼ $.

The same pieces are used everywhere. Thus μ(A) ≤ⱼ μ(B), μ(C), and all three tokens have one BΣ_{j−1} type. The two positive colors at a # position test Kⱼ in the left and right slots respectively. They are Σⱼ unary predicates: mark the literal boundaries, enforce their order and the payload alphabets by universal guards, and relativize Kⱼ. Explicitly one can require the full segment from this # through its $ to be of form # D* ! L* | L* $, where D consists of the d letters and L is the tower alphabet. No position after the closing $ is needed. On the three displayed tokens these predicates detect exactly B and C, respectively.

Set

    H=μ(B)^ω μ(A)^ω μ(C)^ω μ(A)^ω,       T=H^ω.

Each fixed number of alternately B- and C-colored positions in increasing order is a positive Σⱼ test that holds in T. For every fixed r the positive test for a B and a C, in either order, with at most r intervening # positions fails in T. It suffices to exclude r+1 intervening # positions universally. Simultaneous colors at one position are absent as well. Each separating A plateau diverges in length. These facts therefore hold in every Σⱼ-equivalent presentation.

## A marked-token pullback

Fix any unary Σⱼ formula φ(x). On a finite word of macroletters with exactly one designated token, ask whether φ holds at some position of that token, with the initial # included. On finite macro words interpret substitution into profinite points by clopen membership of this test. The answer is expressible by a finite union of existential tests on the macro positions, using order, successor and endpoints and their signs, the designated position, and **only positive** B and C color requirements. Positions may also have no color requirement. In this statement φ itself has no access to the designation.

To prove it, replace just the designated # by a fresh #'. In evaluating φ relabel #' as #. Existentially choose a position at or after #' with no later token start up to it, and require φ there. The resulting raw sentence is Σⱼ, since j≥2. Write it as a finite union of marked products with BΣ_{j−1} gaps. Choose finite token representatives by taking a common sufficiently large factorial exponent in the raw terms. Include in the finite observer the syntactic morphism of the sentence and of every gap language, for ordinary and designated spellings. All sufficiently large choices now work simultaneously for **every finite macro word**. In each gap morphism the three unmarked tokens have one common value because the gap language and its word quotients are in BΣ_{j−1}. The same is true of the three designated tokens, by the common prefix change.

Choose the owners and offsets of the finitely many product marks, grouping marks in the same token. Include the designated owner as a named position even if it has no product mark. Guess their colors. Within a named token all consumed fragments are fixed finite words. Between owners the action of the intervening unmarked tokens depends only on their number truncated at a constant, since the common action has eventually constant powers in the aperiodic gap morphisms. The same statement applies at the two ends and with no product marks. Exact bounded counts use successor chains and endpoints; a lower bound uses ordered witnesses. This gives an enriched existential test with initially signed letter requirements. Resolve equalities, order and color choices of all named variables, including the designated position.

The test is upward closed for changing any A to B or C, including the designated position. This follows from the two actual Σⱼ comparisons of the raw tokens, also after changing their common prefix to #'. In each consistent existential clause replace demands for A by a wildcard. Given a witness for a relaxed clause, first change only the former A positions to A. All remaining letter demands, order relations and the designation stay fixed. The original test holds and upward closure restores the relaxed word. This proves the positive form. The finite-representative argument also shows that the answer is the actual marked-token answer on finite raw approximants whenever the common exponent is sufficiently large, independently of the number and locations of tokens.

## Deep occurrences give consecutive clusters of every size

Let M be large enough that the marked-token existential test can be put into the following form. Choose an ordered list of at most M positions containing the designated position. Each gap between successive positions and each exterior gap specifies an exact count less than M or a lower bound, at most M. Each position requires B, C, or no color. This follows by enumerating order types and the finitely many truncated gap counts. Empty and very short exceptional word cases can be included by enlarging M.

Suppose a marked token occurs far from both exterior ends of a sufficiently large canonical approximant

    (B^n A^n C^n A^n)^n.

Here and below a marked token means that some raw position in it satisfies φ. Take a witnessing list and group consecutive chosen positions into clusters joined by exact-count gaps. Every cluster has bounded span, at most (M+1)^2. The cluster containing the designated token is free of any exact-count constraint to a global end as soon as its two exterior distances exceed (M+1)^2. For n sufficiently large no cluster can have both a B demand and a C demand, because the two plateaus are always separated by n A's.

Keep any cluster attached to an exterior by exact gaps at its original offsets. Every other cluster can be translated rigidly into the interior of a B or C plateau matching all its positive requirements, using B if there is no requirement. Place them in order in separate interior periods, with at least M unused positions at each separating gap. Only finitely many periods are needed. Thus for any fixed k and sufficiently large n the **designated** cluster can be translated an additional 0,…,k−1 positions inside its plateau. These k distinct choices prove that k consecutive tokens each contain a mark in the same canonical raw word. Existence of the witnesses on different tokens is simultaneous since the designation was invisible to φ. If the premise holds on arbitrarily late approximants, then this conclusion holds for every fixed k in the limit.

Both the premise at a specified finite distance and the conclusion for each k are positive Σⱼ tests on raw words. For the former require a position satisfying φ with sufficiently many token starts strictly before and after it. For the latter existentially mark k consecutive token starts, their individual φ positions and the next start if needed, universally excluding intervening starts and bounding each position within its own token. The constructed plateau lies in the interior, so a following start can always be required. This transfer uses exactly the indicated level, without negating φ.

## Changing the presentation does not restore the selector

On any G^ω with the same Σⱼ theory, the number of # positions per approximating G copy tends to infinity. If bounded along a subsequence by b, on a word of repeated identical copies every token color is determined by the actual token from its # through its $. This local test cannot cross a further #. Hence all complete tokens except for a possibly unfinished last one repeat with a period of at most b token starts. The two required colors then occur at bounded # distance, contradicting the preceding positive tests. More directly any successful color witness inside the repeated copies also occurs at the same offset beginning in the first copy, since the test uses only its segment through the closing $. This argument includes b=0, which would have no colors at all.

If there is a mark with unboundedly many # positions on both sides along a subsequence, every fixed exterior-distance test holds on G^ω and hence on T. These are FO tests, so their truth stabilizes on factorial approximants. Use the threshold from the preceding cluster argument to obtain the k-consecutive-marked-token test on T and hence on G^ω for every k. Choose k>2K. In sufficiently large G copies each contains more than k+1 token starts. The interval from the first of k consecutive starts through the next start after those k can intersect at most two copies. Its k different marked positions contradict the bound K on each copy. Thus every mark stays within a bounded token distance of some global end. In particular deep interior copies receive none. Finite disjunctions of proposed selectors, or grouping a fixed number of adjacent copies into one period, are already included.

## Minimum rank holds for all ground representatives of the theory

For every r the following bad pairs are absent in T:

* two # positions with fewer than r intervening d_m positions;
* two d_i positions with fewer than r intervening d_{i−1} positions, for each 2≤i≤m.

Each occurrence is a Σ₂ test by marking the endpoints and universally excluding a sufficiently large intervening tuple. In the common approximants, after every # there is a full W_m before the next #, and after each d_i a full W_{i−1} before the next d_i. The same absences therefore hold eventually for each r in the approximants of any Σⱼ-equivalent ground term S.

If an ω-body of S contains #, two successive copies of that body force arbitrarily many d_m between their designated # positions. Thus the body contains a nested ω-body containing d_m. Otherwise its count of d_m is bounded syntactically. Repeating the argument for d_m,…,d₂ forces nested ω-bodies containing d_{m−1},…,d₁. Hence each power whose body contains # has rank at least m+1. In this argument it is enough to take the displayed two successive copies inside any larger factorial expansion of S.

Suppose S has rank at most m+1. Every power containing # is then top-level and its body has a fixed bounded number of # positions, since no nested power can contain #. Outside these finitely many top-level powers there are only boundedly many # positions. In a repeated body with b starts, every color test whose full token ends inside the repeated region has the same result at the corresponding start in its first copy. If both colors occurred among such tests they would have at most b intervening starts, eventually impossible. At most the last start can have a successful full-token test crossing the end of the region. Thus each repeated region contributes a single color to an alternating subsequence, with at most one more exterior exception. The total alternation length is bounded over the whole term. This contradicts the positive tests for arbitrarily many alternations. Since the displayed T has rank m+2, that is its exact minimum rank modulo Σⱼ.

The fillers W_m enforce the rank lower bound. The selector obstruction itself uses the two incomparable positive colors, their common lower color and the unbounded neutral gaps. Deleting the filler field leaves the argument about selectors valid. The result addresses extracting marks by one positive predicate on the raw unannotated order. It leaves open algorithms using richer comparisons, external annotations or a different decomposition of the lower actions.

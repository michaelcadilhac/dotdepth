# Chosen visible headers: disjoint synthesis and an undecidable overlap test

Consider the [interior visibility test](sigma4-staged-visible-array-synthesis.md#detection-in-the-interior-by-finite-neighborhoods) for an array indexed by a fixed number of synchronous address limbs ordered track-major. Let the visible header now be part of the chosen label. Keep any other automatic colors private to the guard. Let d(x,y) be the distance between two event ordinals, and let h(x,y) diverge exactly for agreement of every fixed-radius padded visible header window around them. With growing tape length n one may use the largest b≤n with agreement at all signed offsets of absolute value less than 2ᵇ, or zero for no such b.

The full test for one edge is

    min(f, h(x,y), s(x,y))  ≤  correction(s(x,x))

on all assignments and centers, with f including tape growth. Here s compares the actual source body at x to the actual target body at y. The following concerns **deciding this test**, not deciding existence of semantic comparisons.

## Exact treatment of far centers

Assume dense ordinal arithmetic and the [materialized menu interface](sigma4-staged-materialized-menu-synthesis.md), including arbitrary regular costs on the ordered annotated blocks or on subsequent outputs. For a counterexample with d(x,y) diverging one can equivalently require agreement on disjoint windows of a common diverging radius, recording the portions outside the array as padding. Indeed shrink the radius to at most one third of d(x,y). This preserves divergence. Conversely agreement on such windows gives divergence of h.

Guess the centers, a radius and the two chosen central profiles and tracks on the original tape. Use automatic signed addition and comparisons to delimit the two windows. For a common offset, require both addresses valid or both padded. Enumerate corresponding real events in one new block per offset. Emit **two synchronous copies of the original column data**, one with each computed address, in that block. This uses the offset limb tuple first and a singleton column last. A synchronous functional address operation can be read at the singleton by regular projection of the computed address tracks. Emit the untouched exterior and intervening events in separate ordered fields. These are all ordinary automatic transformations with finitely many tags.

Choose the two annotations simultaneously on the paired block and check equality of the two visible headers there, leaving other annotations independent. Pin the two centers to the guessed data. By fixed projection of the two data tracks into two separate stretches and concatenation with the unchanged stretches, restore the full chosen record in original event order. This is a new automatic output. No event occurs in two different blocks of the choice record. Hence the choices yield exactly the original assignments with the needed window agreement. Check all original objectives on the restored record by pullback. In particular the global run is still one run, regardless of the order in which the paired data were generated.

Pull the best joint cost, including the digit lengths of the radius and distance and the cross score, back to the marked base. Test domination by the marked diagonal score. This decides exactly whether there is a failing sequence with unbounded separations after subselection.

A sufficient test for the other case is domination of min(f,s(x,y)) by max(d(x,y),s(x,x)), where distance may be replaced by its digit length. One may include any necessary label-independent or fixed-radius window conditions in the numerator. This is decidable by the [two pinned events calculation](sigma4-staged-materialized-menu-synthesis.md#effective-semantic-visibility-at-this-boundary). Each individual fixed shift can also use the exact full agreement condition. On the annotated event stream the equality at that shift is regular on every marked interval by storing a fixed queue of recent headers. Count how far on both sides it holds, checking padding at the ends. This gives a regular cost with the same divergence as h for that shift. The next result explains why this does not give a finite search over all fixed shifts.

## The unrestricted test is undecidable

Reduce acceptance on a blank one-sided tape by a deterministic Turing machine. Use a persistent accepting state, so a finite accepting computation can be padded with stationary accepting configurations. A finite tape window may be chosen as large as necessary. Crossing its right edge is forbidden. Use the ordinary left-end convention with an explicit boundary. Acceptance with some finite space and time bounds is exactly acceptance of the original machine.

Use n-column tapes with two nested marked suffixes of lengths l and m, where 2≤l<m≤n−2. Only this order, not a numerical relation between the suffix lengths, is tested. Put

    L = 2ˡ,    D = 2ᵐ,    H = D/L.

Take the ordered two-limb events (q,p) with 0≤q<2ⁿ and 0≤p<D, using n-bit limbs with leading zeros as needed. Thus there are 2ⁿ rows of D events. These form a dense ordinal stream by concatenating q with the active m digits of p. If using a full second limb, suppress the other events. A row header word is intended to encode an entire H-by-L computation tableau in time-major order. Its individual letters are tape symbols with an optional head and machine state. The chosen visible headers are exactly these letters. There are no visible row tags.

The following is a single finite guard on private automatic colors and the chosen letters.

* In every q row, each consecutive L-letter configuration has exactly one head. Check the initial blank configuration and the final accepting configuration. Reject any forbidden boundary move. The configuration boundaries, first and last configurations and row ends are regular colors of p with the two suffix masks.
* In row q set j to its low m bits. If j is in the last configuration, no transition check is required there. Otherwise check that the letter at j+L is the legal next-time value of the cell at j, determined by the three old letters at j−1,j,j+1 with boundary symbols instead of neighbors outside that configuration. The selected indices, boundary flags and whether to perform the check are private synchronous colors of q,p. Equality to the low m bits is synchronous. Addition of one and addition of the weight 2ˡ are regular with these masks. The scan stores just the selected finite letters and compares the predicted letter later in that same row.

This guard does not require successive q rows to be equal. If D consecutive q rows are equal, each value of j has been used once on that identical tableau. All the local transition constraints then hold on one word, so the machine accepts. Conversely if the machine accepts, choose l and m−l large enough for its space and time and take the same padded tableau on every q row.

It remains to make the visibility test itself enforce just the needed repetition. Put

    x₀ = (2ⁿ⁻¹,0),      y₀ = (2ⁿ⁻¹+1,0),

where the first coordinates are 2 to the power n−1 and that number plus one. These are regular colors. Use bodies consisting solely of a positive repetition of the same fixed marked child, for example (d a) raised to the count below, with the usual fresh structural symbols. Use count D for the source at x₀ and y₀ and for the target at y₀. Everywhere else use D+1. These are synchronous n-bit functions. Use the ordinary aligned or cross count score from the [typed array construction](sigma4-staged-visible-array-synthesis.md#local-criterion-computed-from-the-input), at any fixed level at least two. Equal counts score n and unequal counts score m+1. Take the trivial observer and f=n on legal assignments.

A failure of the proposed domination has, on a subsequence, bounded diagonal score and diverging n, cross score and window agreement. Thus x=x₀, m is bounded, and the only possible high reply is y=y₀. Fix m and l on a further subsequence. The shift is exactly D. Both centers are arbitrarily far from the ends of the array. A sufficiently large agreeing window gives equality at shift D throughout at least D whole consecutive rows, hence the required identical tableau in D consecutive rows. The machine accepts.

Conversely, for any accepting machine fix the two suffix lengths giving a legal padded tableau. Let n grow and repeat it in every row. The two distinguished centers have identical windows of every fixed radius eventually, cross score n and fixed diagonal score m+1. This violates domination. Thus deciding full chosen-header visibility would decide the blank-tape acceptance problem.

The example uses only a finite-state stream guard, one chosen header symbol per event and the simplest variable repetition body. Every failing sequence has bounded center separation after subselection. The obstruction applies to the unrestricted visibility test even though each particular fixed separation is decidable. It does not show undecidability of the underlying semantic realization problem or of unrestricted scalar separation.

## One address limb suffices

A rotation removes the extra limb from the reduction. Keep the two suffix masks and notation L=2ˡ. Write B=2ᵐ, H=B/L, and now put D=B+1. Take one n-bit address over the full interval of length 2ⁿ. Use the two distinguished addresses

    x₀ = 2^(n−1),      y₀ = x₀ + D.

All required colors are synchronous regular functions. In particular B is a single masked weight, x₀ is aligned to B, and y₀ is a fixed sum of marked weights and one. Take n≥m+3. Use the same two body counts B and B+1 as in the preceding argument, with B on the source at x₀,y₀ and on the target only at y₀. The *shift*, as opposed to the smaller body count, is B+1.

Augment the header symbols with flags for the two configuration boundaries and the first and last configurations, and one exceptional sentinel symbol. The following checks use just a fixed finite-state scan with private automatic colors.

1. On the single interval [x₀,x₀+B), verify all the horizontal tableau conditions of the earlier construction, including initial and accepting configurations. Check the header flags against the actual L-wide layout and forbid sentinels there. Require one sentinel at x₀+B. The low m and low l bits give all these private colors, with the high bits locating this one block.
2. On **every** ordinary aligned B-block, inspect the letters at offsets 0,1,2 and L+1. These are regular colors, with 2<L and L+1<B. The test concerns the letter at offset 1. If it is a sentinel or flagged as belonging to the last configuration, do nothing. Otherwise test its successor cell at offset L+1 using its two neighbors at offsets 0 and 2, replacing a neighbor by a boundary symbol when its column flag so requires. Use the column flags of the central cell. This is just the fixed local transition table read from the chosen symbols. The flags need only have been verified on the anchored tableau for the argument below.

A violation of domination still forces x=x₀, y=y₀ and fixed m,l on a subsequence. Agreement of diverging windows therefore supplies a D-periodic interval of unbounded radius around the anchored tableau and its sentinel. On that interval the test at offset 1 in consecutive aligned B-blocks inspects positions whose residues modulo D advance by B≡−1. Any D consecutive complete blocks there inspect every residue. The neighboring cells and the tested successor at offset L from the central cell are exactly their intended periodic copies. For nonfinal configurations the successor is still within the anchored tableau. Thus the single anchored tableau satisfies every transition and the machine accepts.

Conversely repeat a genuine padded tableau with its one sentinel at period D over the full array, aligned at x₀. Step 2 succeeds at every block, regardless of its phase. The distinguished windows agree at every fixed radius for all sufficiently large n. This proves undecidability for one full binary address track, with no sparse indexing or comparison across independently guessed tapes.

## Exact semantic necessity also becomes undecidable

A closely related variant concerns the **actual semantic comparison**, independently of the particular sufficient visibility test. Keep precisely the one-limb guard and positions, but use the body of count B only at x₀ in the source and only at y₀ in the target. All other counts in both roles are B+1. Keep the chosen header at each index common to the two roles. Use a fresh delimiter at each event boundary and the body (d a) raised to its count. All alphabets of flags, delimiters and body letters are disjoint.

Fix any level j≥2. It is undecidable whether, on every converging assignment sequence with n tending to infinity and a true directed level-j comparison, the worst aligned count score tends to infinity.

Indeed failure requires a subsequence of bounded m. Fix m and l on this subsequence. For each fixed radius, the source has the literal window of chosen header symbols around its unique event of body count B. This window, including the central count, can be tested by a Σ₂ sentence. For example take the full finite spelling between its exterior delimiters and require its literal occurrence by a successor chain. For a fixed radius and fixed m there are only finitely many such spellings, so transfer holds uniformly for the particular window seen on each sufficiently late source. The target has only one possible center, y₀, because all other bodies have count B+1. Its chosen headers around y₀ agree with those around x₀. The rotation argument proves acceptance.

For the converse use the everywhere D-periodic headers of an accepting tableau as above. With default body count B+1 the whole event sequence is periodic, taking one event to include its leading delimiter and putting a final delimiter after all events. Let P be the block of D default events starting at phase x₀ and Q the same block with the first body changed to B. On both sides the partial exterior phases agree. Between them the two streams have the forms

    P^a Q P^(b+1)      and      P^(a+1) Q P^b,

where a and b tend to infinity. The two words agree eventually in every fixed aperiodic observer by stabilization of the powers of P. The same holds after restoring the identical exterior pieces. Take a common convergent subsequence. The limiting words agree on all first-order tests, and their aligned score remains m+1. This proves the claim for the directed comparison and even for requiring both directions.

One can alternatively express bounded m by adding a negative semantic requirement on two auxiliary unary words, aᴮ and aᴮ⁺¹. Their directed comparison fails for fixed B by a Σ₂ singleton test, and holds for B tending to infinity by aperiodicity. After convergence any failure therefore supplies a bounded subsequence. The same reduction shows undecidability for these presentation-constrained diagrams with one positive and one negative comparison. The auxiliary words can be generated by the same suffix mask. No such negative requirement is used in the preceding necessity statement. Neither reduction settles existence for diagrams asking only for positive comparisons with freely chosen finite actions.

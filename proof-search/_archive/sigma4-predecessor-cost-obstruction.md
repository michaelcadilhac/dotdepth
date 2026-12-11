# Lower predecessors detect common substrings across an arbitrary cut

For each k≥2 there is a fixed regular language R with aperiodic syntactic monoid and ground ω-words Pᵢ,Qⱼ, indexed by positive integers, such that

    some y in cl(R) satisfies y ≤ₖ Pᵢ Qⱼ      iff      i=j.

Consequently even on ground inputs, **no finite multiplicative observation** determines existence of a lower predecessor in this fixed regular language. Nor can any regular cost on finite words recognize this property of a convergent input by divergence. The latter statement allows an arbitrary uniform correction on finite bounds.

This distinguishes two directions of the [attachment method](sigma4-tree-attachment.md). The outgoing level-two attachments there have a regular cost. The lower-predecessor test already fails to have one for a single edge, and in particular at the level-three edge used inside a level-four sandwich. This result concerns retaining a specified point or its compositional profile. It does not exclude staged proofs that choose the point.

## A deletion criterion at the macro level

Use the macro alphabet A={a,b,ℓ,z,r} with five distinct letters. Let U be ordinary existential logic with order, successor, endpoints, emptiness and signed letters. Put

    T = ℓ {a,b}* r,         X(u,v) = ℓ u z v r      for u,v over {a,b}.

Let d(u,v) be the longest common **contiguous** substring length, including zero. For any sequence X(uₙ,vₙ) converging to X, one has

    some Y in cl(T) satisfies Y ≤ᵁ X      iff      d(uₙ,vₙ) → ∞.

For necessity fix m≥1. Use the finite list of tests for occurrence of every literal factor of lengths at most m+1, all in U by successor chains. A sufficiently late finite word Y′ in T approximating Y has the same list of answers as Y. Every positive test on this list for Y′ holds in all sufficiently late X(uₙ,vₙ). Write Y′=ℓw r. If |w|<m then Y′ itself has length at most m+1. It cannot occur as a factor, since ℓ and r enclose z in X(uₙ,vₙ). Otherwise slide a window of length m+1 across Y′. Each window has an occurrence on one side of z, since the window avoids z. Choose one side for each window. The first window is on the left and the last on the right. At the first change from left to right, the overlap of the consecutive windows gives a common substring of uₙ,vₙ of length m. This holds for every m.

For sufficiency write uₙ=u′ h u″ and vₙ=v′ h v″ with |h| tending to infinity. Take Yₙ=ℓ u′ h v″ r. Given a fixed number of existentially selected positions in Yₙ, cut strictly inside h at a pair of unselected consecutive positions. This is possible uniformly once |h| is large enough. Map the part before the cut to the corresponding prefix of X(uₙ,vₙ) and the part after it to the corresponding suffix. The omitted intervening interval includes z. All signed atomic properties of the selected tuple are unchanged, including successor and both endpoints. Thus every fixed U test true in Yₙ transfers eventually to X(uₙ,vₙ). Take a convergent subsequence of the Yₙ to get the comparison.

In particular, put uₙ=(aⁱb)ⁿ! and vₙ=(aʲb)ⁿ!, where the exponents denote n-factorial. If i=j the common length diverges. If i≠j, a common substring cannot contain two b's because their consecutive spacing would have to be both i+1 and j+1. Its length is bounded. The macro comparison matrix is exactly the diagonal.

## Transfer to pure order

Here is an elementary level-two code. Fix a literal list D of all five macroletters, and send c to the fixed-width cell #cD with # fresh. Every cell has the same alphabet. The trace of pure Σ₂ on this code is exactly U. For inclusion, write a Σ₂ test as a marked product with alphabet-testable gaps, using finite unions. Group the marks by cell, guessing owner letters and offsets. Inside an owner the gaps are fixed. Across two owners the alphabet of a gap is determined by the suffix and prefix and whether at least one complete cell intervenes. The two exterior gaps are handled by endpoint tests. This gives an enriched existential formula. Conversely name a selected cell by its # and inspect its next letter. Fixed distances, successor and endpoint tests and their negations have pure Σ₂ expressions by existential witnesses and universal absence tests. This translates the entire enriched existential test. On coded inputs use the regular R equal to the code image of T. The comparison criterion follows from the two translations by continuity. The code and R are FO-definable by their fixed cells with fresh starts, so the observer can be aperiodic.

For all k≥2 one can instead use the [canonical comparison observer and its exact traces](sigma4-universal-comparison-observer.md#the-exact-logical-trace-and-a-level-drop). Use universal relations at every level below k and the identity relation at k. Keep a private level-k gate for each of the five names. Its high bit singles out that name. The lower gates may be kept constant, and no residue padding is needed because the names are already distinguished. Write η for the designated ground substitution. Take R to consist of the legal streams decoding to T. It is regular and FO-definable. The complete token syntax, the gate tests on each delimited payload, and the initial, final and interior label requirements are all FO. An erasing projection of a gate is implemented by restricting the quantified variables to the retained alphabet.

The lower Boolean trace at level k−1 consists exactly of finite and cofinite length tests. At k the marker labels are unrestricted, so the trace is exactly U. Indeed a marked product with those gaps is an existential enriched test, using successor chains for fixed distances and additional ordered positions for lower bounds. Conversely split any existential tuple by order, equality, signed labels, adjacency and endpoint requirements. Its consecutive distinct marks then have gaps of length zero or positive, with analogous end conditions. The empty-word case is separate. This gives the marked products. Every U test lifts at level k on all legal streams, and every raw level-k test pulls back along η to U.

Thus when the upper word is η(X), any R-predecessor decodes to a T-predecessor of X, and a T-predecessor maps by η to an R-predecessor. The same direction is used for the level-two fixed code. Taking

    Pᵢ = η(ℓ (aⁱb)^ω z),      Qⱼ = η((aʲb)^ω r)

proves the asserted diagonal matrix at each level.

## No regular divergence test

A finite multiplicative observation cannot produce the diagonal matrix, since two of the left inputs would have equal observations. For the stronger assertion suppose a regular cost f satisfies, for every convergent sequence wₙ→w,

    f(wₙ) → ∞    iff    some y in cl(R) satisfies y ≤ₖ w.

Use a nondeterministic B-automaton representative of f, allowing several counters and arbitrary reset/check annotations. One may take simple counters, with every increment checked. The representative has exactly the same divergent sequences. For each state q let g_q(u) be the minimum cost from an initial state to q, and h_q(v) the minimum cost from q to acceptance with counters initially zero. A missing path has cost ∞. The cost of uv is between

    min_q max(g_q(u), h_q(v))

and twice this quantity. A reset-free segment lies on one side or is the union of a suffix segment and a prefix segment. An optimal run splits at its actual boundary state, and conversely one can concatenate minimizing runs there. This proof uses simple counters so each partial segment is charged. See the [regular cost model and references](sigma4-staged-regular-pullback.md#a-finite-game-on-the-tape).

Choose more positive indices than subsets of the finite state set. For each take any finite approximants Pᵢ,ₙ→Pᵢ and Qᵢ,ₙ→Qᵢ. Pass to one subsequence on which each of the finitely many g_q(Pᵢ,ₙ) and h_q(Qᵢ,ₙ) is bounded or tends to infinity. Two distinct left indices i,i′ have the same subset of states of bounded g cost. The split formula then yields identical divergence answers against every right index, contradicting the distinct answers against j=i. In fact no test depending on finitely many bounded/divergent regular cost values can give the required answer, by taking the joint signatures.

A canonical example of the impossible cost is the minimum rank at which no point in R transfers all its positive Σₖ tests of that rank to the input. Set it to infinity if there is no such rank. At any fixed rank there are only finitely many test types. Along a convergent sequence the minimum rank tends to infinity exactly when each rank has some matching finite point, equivalently by compactness a profinite predecessor in cl(R). Hence this numerical cost has no regular representative, even up to corrections.

## Why the outgoing level-two test is different

Fix a finite attachment shape D and its finite set G_D of admitted ground tuples, as in the [tree attachment calculation](sigma4-tree-attachment.md). Given t, minimize the number of marks in a bad level-two pattern for t in a finite input, with infinity for no bad pattern. This is a distance-automaton cost. Guess marks online, retaining the content since the last mark and the set of possible partial tuple products. At a mark multiply by all tuples in G_D of the accumulated gap content and then by the literal diagonal tuple of the mark, and restart the gap. Treat the final gap the same way, without a literal. Accept precisely when t is absent, charging one per mark. Along a convergent sequence this cost diverges exactly when t belongs to L_D of the limit. Indeed a bounded witness yields one fixed bad pattern along a subsequence, and every fixed pattern at the limit persists. The statement assumes the finite table as data, without asserting its computability.

Consequently replacing these outgoing tests by a single opposite-direction level-two comparison changes the cost question fundamentally. The obstruction also applies if a proposed general regular pullback asks for the best possible lower predecessor while retaining the other input word. It leaves intact a verifier that is given both concrete words and a sufficient strategy.

## Exact finite threshold

Count the number of existentially selected positions, with unrestricted quantifier-free matrices in the enriched signature. On the finite macro input X(u,v), the largest q for which **some** Y′ in T passes upward to X(u,v) on every test with at most q variables is exactly

    q = d(u,v) + 1.

For the upper bound apply the same sliding-window argument with m=d(u,v)+1, using at most m+1 positions, including the short-word case. For the lower bound take a longest overlap h as above. There are |h|+1 possible cuts in the chosen copy of h, including the two cuts immediately outside it. They are all interior cuts of the whole Y′ because of the two exterior letters. A selected tuple with at most |h|+1 distinct positions can block at most |h| of these cuts by selecting **both** members of an adjacent pair. Insert the omitted interval at any unblocked cut. All atomic relations of the tuple are preserved, including signed adjacency. This works also for h empty, using one available cut. Consequently the minimum refuting number of variables equals d(u,v)+2.

The [finite checker](../check_sigma4_predecessor_overlap.py) tests both bounds independently on binary interiors. It checks that the constructed Y′ transfers all signed existential patterns of the indicated size by a positional dynamic program. For the upper bound it rules out every candidate length by reachability in the finite graph of consecutive overlapping windows of X that avoid z.

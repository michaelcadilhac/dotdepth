# One positive comparison of two projections of a shared regular word is undecidable

Fix any j ≥ 2. The following existence problem is undecidable. Given a regular language K and two letter morphisms f,g, each input letter emitting one letter or nothing, ask whether there is a sequence wₙ∈K with converging outputs satisfying

    lim f(wₙ) ≤ⱼ lim g(wₙ).

One can require that every input letter emit on **exactly one** side. Equivalently, take a regular two-track interleaving with letters tagged by their destination, erase the other tag class and read the underlying output letters. No growth condition, negative edge, arbitrary cost objective, or second comparison is required.

This concerns one actual shared word and its two specified outputs. It does not reduce to prescribing separate finite actions of the two endpoints. In particular it gives no obstruction to an algorithm that is free to replace the endpoints independently subject only to finite observations.

## A regular list of locally valid transitions

Use the undecidability of nonhalting for a deterministic machine started on a blank one-sided tape. Fix the usual left-end convention. Represent a configuration by

    # d % ρᵖ,

where d is a nonempty string of tape symbols with exactly one letter carrying the state and head, p≥1, and # and % are fresh. The finite output alphabet Γ consists of the data symbols and these two delimiters. Let ρ list every letter of Γ once, starting with %. In particular a new period starts differently from a new configuration. The occurrences of # and % **inside** a period cause no ambiguity: after the data delimiter read a whole fixed period at a time, and test for a new configuration only at a period boundary.

The initial configuration Cinit uses a single blank cell with the initial head and one padding period. The partial function F on configurations makes one machine step and appends one fresh cell to the represented tape window, allowing a move onto that cell. Increase p by one. Undefined or halting steps have no successor. This is an exact simulation, since at most one new cell can be visited in one step. Each step increases the total word length by precisely 1+|ρ|.

The pair language (C,F(C)) is synchronous regular in convolution with end padding. A finite scan checks configuration format and the local one-step update, retaining the old neighboring letters and the pending new letter. It checks the extra cell, the two data delimiters displaced by one position, and then the fixed periodic suffixes displaced by one position with exactly one extra period on the successor. Equivalently a one-letter delay aligns their common parts, followed by a fixed tail. No test relates the number of data cells to the number of periods within an individual configuration. Their synchronization in a genuine history will follow from the initial condition and the repeated step rule.

Take an arbitrary nonempty list of independently valid pairs (Cᵢ,Dᵢ) for 0≤i<t, where Dᵢ=F(Cᵢ). The two outputs are

    S = C₀ C₁ ⋯ C_{t−1},
    T = Cinit D₀ D₁ ⋯ D_{t−1}.

This is a regular shared presentation. Emit the fixed initial word on the right, then concatenate arbitrary valid convolutions. Replace each convolution column by its left and right tagged letters in that order, omitting end padding. Regularity is preserved by this finite substitution. Each resulting input letter contributes to exactly one of the two outputs. The guard tests no equality between Dᵢ and Cᵢ₊₁.

## What prefix transfer forces

For every list,

    |T| − |S| = |Cinit| + t(1+|ρ|) > 0.

At level two individual singleton words and literal prefixes have positive tests. Name the positions in the prefix, require the first position and successive adjacency by universal absence, and for a singleton also require the last position. The empty case is immediate. The same tests belong to the enriched existential macro logic U with order, adjacency, endpoints and signed letters.

Suppose a converging sequence of pairs transfers these tests. The lengths of S must tend to infinity. Otherwise a subsequence has constant S and its singleton test would force T to be the same word eventually, contradicting the displayed strict inequality. For every fixed length b, the length-b prefixes of S and T eventually agree, since there are only finitely many possible prefixes of that length.

This forces the actual machine to have every finite initial computation segment. The right word starts with Cinit followed by #. Agreement through that next # forces the first left configuration to be exactly Cinit. Indeed the data end is forced by %, and at the end of its fixed number of periods another period would start with %, whereas the next letter is #. Consequently S has another configuration. Its matching D₀ on the right is the deterministic true successor and is defined by validity of the first pair. Inductively, once the first r left configurations are the actual ones and there is a further left configuration, the right prefix through the next true configuration and the following # is fixed. The following # exists on the right because the further left configuration also has a listed successor. Prefix transfer forces the same next left configuration and yet another one. The induction uses only a fixed finite prefix for each fixed r. Thus the actual computation never halts.

## Nonhalting supplies the comparison

Conversely take longer and longer true initial lists. Then T consists of S followed by the next true configuration. Write p for the exponent in the last configuration of S. It tends to infinity, and the appended configuration ends in ρᵖ⁺¹. Thus for a common P and some V over Γ,

    S = P ρᵖ,          T = P ρᵖ V ρᵖ.

At raw level two this is a valid comparison in the limit. For instance use the [support crossing](sigma4-staged-bounded-source-diagrams.md#mixed-pure-order-comparisons-without-token-coding) on the repeated word. After a switch every letter of the larger interval is available in each complete period of the smaller one. Equivalently, for any fixed finite tuple of existential marks choose an entire unmarked period with at least one further unmarked period on each side inside the final run. Insert the extra material at this gap. The affected unmarked gap already contains every letter, so every alphabet constraint in a level-two marked product is preserved. Other gaps are unchanged. For U only an internal cut free of marked neighbors is needed. Take a common convergent subsequence. This proves the equivalence for raw level two and separately for macro U.

## Every higher level

Use the [exact-trace gates](sigma4-predecessor-cost-obstruction.md#transfer-to-pure-order) for the finite macro alphabet Γ at level j, with universal lower relations and equality at level j. For each tagged letter of the preceding regular language substitute a freely chosen whole legal token for that name, every letter of the token retaining the destination tag. Regular substitution gives another regular interleaving. The two projections are still letterwise.

If a raw comparison exists, pass to convergent decoded macro outputs. Every positive U test lifts to a level-j test on all legal streams. Hence prefix and singleton transfer give nonhalting by the preceding argument. Conversely a true macro history gives limiting macro points ordered by U. Under the designated ground substitution η every level-j test pulls back to U, so their images are ordered. They are simultaneous limits of the regular interleaving just constructed. For each finite macro list choose finite legal approximants of the designated tokens sufficiently accurate for the first finitely many raw observations on both outputs, increasing this list of observations to exhaustion. Multiplication of their finite actions ensures the resulting two words approximate both designated images at once. The macro substitutions are continuous on the free profinite monoid. This gives the required sequence.

The proof applies to literal tagged projection presentations, already available by singleton-marker automatic addresses on a shared tape. Projection from two independently chosen fields would remove the transition coupling central to the reduction. The [bounded-source and scattered diagram results](sigma4-staged-bounded-source-diagrams.md) do not impose such an unrestricted shared higher-level source.

## Exact computability consequence

The positive instances form a co-recursively-enumerable complete set. Enumerate the level-j sentences. For each initial finite list test whether some w∈K satisfies every corresponding implication from f(w) to g(w). This is regular emptiness after inverse morphisms and Boolean operations. If any list fails, there is no limiting solution, by eventual stability of its finitely many tests. Conversely if every list succeeds, choose one witness per list and take a convergent subsequence of the pairs. Each fixed implication then holds in the limit. The nonhalting reduction supplies hardness. The enumeration of sentences can use effective syntactic presentations of Σⱼ[<], or the usual marked products with the lower-level Boolean operations.

In particular no recursively enumerable sound family of sufficient proofs can capture all true retained queries of this form. This conclusion covers arbitrarily many finite stages per proof. It leaves open no issue of finding a more efficient verifier for such a complete family, since even positive semidecision is impossible. It has no such implication for a finite observer alone. One may also fix a universal machine and put the varying input in its explicit initial configuration, starting with enough represented cells. Then the letter alphabets and two projections are fixed, and only the regular input language varies through its prescribed initial output.

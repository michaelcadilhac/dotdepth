# Exact-middle transitivity with fresh opaque lower stars

Write C and W for Σ₃ and Σ₄ on raw words. Here is a finite aperiodic counterexample for a DAG calculus with **unrestricted fresh C stars** and exact-middle transitivity at both levels. The obstruction uses the regular domains of complete runs and permits arbitrarily many live coordinates. The distinction between a fresh target and an existing compound term matters. A level-two polynomial rule introducing C facts on previously built terms lies outside this calculus.

## Terms, premises and scope

The proof alphabet consists of actual input letters and fresh names for profinite words. A fresh lower binder introduces one name r and finitely many new names d with genuine r ≤C d. The alphabet of their underlying words is unrestricted. Any regular constraints consistent with one simultaneous choice are permitted. Additional fresh isolated parameters are allowed. All such binders can be used at once. They form disjoint rooted stars. Copies of one port always refer to that same port. Also allow fresh arbitrary mixed C,W diagrams on one **literal binary raw alphabet** per diagram, with no shared names between independent declarations.

Form terms using product, identity and ω-power. At C and W allow reflexivity, product, simultaneous ω-power and arbitrary transitivity with the identical middle term. A W edge gives both directions at C. Permit any universal FO identity on terms in these names, including both directions of power shift. An identity of the free profinite monoid on these names suffices. Consequently all product and power terms can be reused by their exact definitions, flattened, and shared, including targets later used as sources. Require only that an identity used as such hold for **all** assignments of the names, as opposed to a new constraint selecting correlated assignments in distinct binders. Duplicate or forget arbitrary parts of a diagram. From any proved x ≤C y allow

    y^ω ≤W y^ω x y^ω.

Retain every previous comparison. These rules include the unabsorbed release with arbitrary powered upper arms by ordinary transitivity. They allow all comparisons to be reused, simultaneously, with no width or depth bound. Regular side conditions can discard runs. A binder which can require its fresh targets to be equal to independently constructed terms, a fresh diagram of arbitrary incoming C edges with a common target, or the additional polynomial rule from Σ₂ to C has a different contract.

## An aperiodic regular pair

On the old alphabet abcuvpqho a frame is

    p s o h t o q s' o,     s,s'∈{u,v}*,   t∈{a,b,c}*.

Call a side successful if it is in (uv)*. Let A and B be frames with both sides unsuccessful, split according to whether t lacks (A) or has (B) a contiguous factor in c(ab)*c. Let G be the frames with both sides successful and t in (caab)*. Set

    E = (A ∪ B)*,       F = A* G B*.

Use the [one-bit decoder](../sigma4-terminal-counterexample-lift.md). Raw letters are # and cᵢ for each old symbol i and a silent symbol 0. A # sets a bit and a cᵢ clears it, emitting i only if the old bit was 1 and i is nonsilent. Use initial bit 0. The input languages are the full inverse images of E and F. Each frame and each whole-stream constraint is FO: literal gates delimit the payloads, each fixed alternating or periodic test has a bounded-factor and endpoint description, and the unique G in F separates the required A and B regions. Selecting the emitted positions by their immediate predecessors is FO as well. Thus the product syntactic observer of the two raw languages is a finite aperiodic presentation specified by regular expressions and a two-state transducer.

Use the old terms

    z=(caab)^ω,      l=(ab)^ω,   r=l a l,    d=c r,     g=c l,
    x=z d^ω z,       y=z d^ω g d^ω z,
    L=(uv)^ω,        R=L u L,
    D(t)=p R o h t o q R o,      Z=p L o h z o q L o,
    X=D(x)^ω,                    Y=D(x)^ω Z D(y)^ω.

Here D(x) is in the closure of A, D(y) in that of B, and Z in that of G, by direct reading of their sufficiently large factorial approximants. The scattered-subword sandwich gives l ≤₂ r, L ≤₂ R and z ≤₂ x. From g ≤₂ d follows x ≤₃ y. Thus Z ≤₂ D(x) and D(x) ≤₃ D(y). Sandwich and product give X ≤₃ Y. For T the ω-power of a listing of every cᵢ put ν(i)=# cᵢ T and μ(i)=ν(0)^ω ν(i) ν(0)^ω. The [decoder's marked-product pullbacks](../sigma4-terminal-counterexample-lift.md#shift-of-the-positive-comparisons) give μ(X) ≤W μ(Y). Decoding recovers X and Y. Hence the two regular domains have a genuine directed pair. In their product syntactic observer use the ordered scalars of μ(X) and μ(Y).

## An auxiliary alphabet for a whole alleged proof

Fix *any* finite run. Use disjoint IDs for its fresh stars. Each ID has one root letter and one letter for each child. Each isolated parameter and each literal has a singleton ID. In a binary diagram collapse every connected component of comparisons to one singleton ID for this argument. This last projection is sound for testing the two domains. On two literal raw letters without # at most the first symbol can emit. With # there is at most one repeatable emission, whose number is counted by occurrences of the adjacent pair #cᵢ and a possible first cᵢ from starting bit 1. Every fixed count threshold, the first and last symbols and emptiness belong to BΣ₂. Thus along each edge both starting-bit outputs have the same full old FO theory (unary powers stabilize in every aperiodic image), and bit actions agree. One choice per component suffices throughout every product and power in the two FO observations. It also turns all those primitive comparison edges into identities in the auxiliary alphabet.

Call the finite alphabet of remaining variants D and write γ for erasing variants to IDs. One variant has its fixed actual raw value. Within each ID bit actions agree. For either starting bit, the old output of a root is ≤₂ the old output of each child. Indeed decoding from that bit pulls Σ₂ back to Σ₃ by the [tagged gap calculation](../sigma4-terminal-counterexample-lift.md#reflection-of-finite-projected-lower-certificates-at-every-depth). Equivalently each output position is a raw position with a specified immediate predecessor, or the special first position. Relativizing the existential-universal old formula with these signed Δ₂ tests costs at most one block. This applies to full profinite values.

Define P on D* to consist of finite unions of marked products whose gaps are arbitrary FO tests on the ID word and whose marks specify **nonroot** variants. A mark with only an ID constraint can instead be absorbed into an FO gap, or implemented by admitting a wildcard mark constrained by its ID. Equivalently, existentially choose finitely many positions, require specified nonroot variants on some of them, and impose an arbitrary FO condition on the ID word with these positions named. For this equivalence, an FO language with finitely many distinguished positions is a finite union of products on the open gaps and fixed labels at the positions. Compute these by the finitely many intermediate states of its aperiodic syntactic morphism. These gap languages are FO. The description shows closure under unions, intersections and two-sided quotients. All P tests are FO. Put V = Pol(Bool(P)) with ordinary unrestricted marks.

Every C proof in the run preserves P, and every W proof preserves V, on the **terms over D**. A fresh C edge changes one root to a child at the same ID, preserving P. The binary edges are identities. Both classes are quotienting lattices and FO, so product, power, transitivity, universal FO identities and both lower directions from W are valid. For the sandwich observe that V=Pol(co-P): the latter contains all FO ID gaps and arbitrary literal marks, hence P, and polynomial closure is idempotent. Alternatively distribute the finite intersections by ordering their marks and using two-sided quotients in the gaps. For a direct check, if x ≤P y and a product with co-P gaps accepts y^ω, take a sufficiently high finite power of y. A copy of y arbitrarily far from both ends contains no marked position. Replace it by x. The containing gap still passes by the co-P comparison and closure under contexts. The two remaining exterior powers converge in all FO observations to the two idempotent flanks. This argument on profinite factors follows by choosing representatives in the finitely many syntactic monoids of the product and gaps, or by closed factorization. Thus y^ω ≤V y^ω x y^ω. This proves the invariant by induction on **all** nodes, including transitivity following an arbitrary number of releases.

## Deterministic cuts into units

We construct a V separator on this one auxiliary alphabet. It suffices to do so on finite D-words with their fixed, possibly profinite, raw letter values. The regular preimages and the separator then extend to the closures. Compute each letter's entering bit from the ID prefix: the last nonempty raw value fixes the bit, and empty values act identically. This information is FO on IDs. Each letter now contributes a fixed old output for the actual variant and another for its root, for that same entering bit. The root concatenation is ≤₂ the actual concatenation.

For either valid output in E or F the root output is a valid sequence of frames. Indeed invalidity of the frame grammar is Σ₂: disallow the wrong endpoint gates, incorrect consecutive gates after ignoring data, leading or trailing data, and data of an incorrect alphabet in a gate interval. These are existential tests with universal gap restrictions. The empty word is valid. For example a wrong datum can be named with its preceding gate and no intervening gate. All these tests apply also to profinite points.

Split the output of each letter having at least two p's just before its first and just before its last p. The middle between these cuts is a nonempty sequence of complete frames, called one **cluster**. The remaining portions, and the letters with fewer p's, have only boundedly many gates in a valid stream. Expose those gates and their intervening data pieces. Each remaining frame assembled across these exposed pieces is a **single frame unit**. The clusters and single frames in order partition the stream. A single frame unit may involve arbitrarily many data-only letters.

The cuts give matching root and actual units. Thresholds for the number of p's are BΣ₁. The first and last p cuts preserve ≤₂ on the respective pieces by the marked-product test with a p-free exterior and the appropriate endpoint p. To test a middle include the first p in its tested word, require it to start with p, and place a separate last p followed by a p-free suffix. The other cases use the analogous one-cut tests. In a bounded gate portion the exact gate list agrees by BΣ₁. Each data interval inherits ≤₂ by marking that list with gate-free gaps. All arguments are statements on unambiguous regular factorizations, so follow for profinite points by continuity. The same cuts are valid across consecutive D letters since the initial bit at each letter agrees.

All structural data just described for **root** pieces are FO tests of the ID word with named positions. For clarity, each letter with its entering bit contributes finitely many designated slots for its bounded gates and data pieces and at most one cluster slot. This is a bounded-copy interpretation with order determined by the letter position and slot. A single frame is named by its exposed p, spans to its matching last o, and has no cluster inside. The intervening root data are a concatenation of fixed profinite pieces, taking only finitely many values in each FO syntactic monoid used here. Applying a fixed FO test to such a concatenation is FO on the slots, by the inverse substitution into that aperiodic monoid. Quantification over slots is a finite choice of slot index and an ordinary position quantifier. The same reasoning handles any fixed test on a cluster. Thus validity of the root grammar, the ordering of units and each of the root predicates below depend only on IDs.

## The first positive defect determines the bridge

Call a unit a candidate if its **root** is a G frame for a single frame, or contains at least one G frame for a cluster. Define two marks on candidate units.

* For a cluster let b mean a nonroot variant with the whole actual cluster in B⁺. Let d mean any nonroot variant.
* For a single frame let b mean an actual h piece containing c(ab)*c internally, and d mean an actual p-side data piece internally failing alternation of u and v (having a doubled letter).

For a candidate single frame, b detects exactly the B work condition of the whole frame, and d detects exactly failure of its p side. To check this, each root work piece is a factor of (caab)*. Its actual piece has the same literal first and last four letters, or is identically equal if shorter, by the inherited ≤₂ and the exact fixed prefix/suffix tests in Σ₂. A piece without c is of length at most three. In every other piece the first and last c are within the corresponding four-letter ends. A clean c(ab)*c spanning a seam would therefore already be present in the root: the intermediate c-free pieces are identical, and the suffix and prefix from the nearest c's are identical as well. The root period has no such factor. For the alternating p side, first and last letters and emptiness of every piece agree. Endpoint failure and a new double across a seam are impossible. All these assertions also hold with profinite pieces by the finite regular tests involved.

It follows that b and d are positive marks: for fixed unit and root information, each asks for some specified **nonroot** variant at one position and an FO relation on IDs and the unit and position. A root piece could not already have either defect. This conclusion for a cluster follows directly from the definitions. Existence of a marked candidate with any further ID conditions thus lies in P.

Exclude, as a first test, every word having a **nonroot** cluster with an actual G frame inside. This excluded event lies in P, by the variant and entering-bit test, so its complement is in V. It never excludes an E word. For an F word passing this first test, the unique actual G lies in a candidate. If it lies in a cluster, that letter must be its root. If it is in a single frame, successful alternating sides and periodic h hold in the root as well. Their failures on the stipulated alphabets are Σ₂ tests on the pieces concatenated in that frame (for (caab)* use fixed endpoints and forbidden short factors). Each failure would transfer from the root to the actual G.

In such an F word, every candidate strictly before the G unit lacks b, every candidate strictly after it has b, and the G unit itself has neither b nor d. For clusters before and after, this uses that they consist entirely of A or entirely of B respectively, and a root candidate cluster contains a G, so an all-B variant must be nonroot. Consequently the G unit is selected uniquely by the following test on a candidate j:

    there is no b candidate at or before j,
    and either j is last among candidates or its next candidate has b.

In an E word **every** candidate has d. For a cluster the root would contain a G, impossible for its actual spelling in E. For a single frame the p side is unsuccessful.

Use as separator the conjunction of the first exclusion above with the union of these conditions:

1. There is no candidate.
2. The first candidate has b.
3. There exists a selected candidate j with d.

This covers every E word. When there are candidates and the first lacks b, take the candidate just before the first b, or the last candidate if b never occurs. The separator excludes every F word by the preceding description of its unique selected G unit.

To verify membership in V, conditions 1 and 2 use an ID test and a P test. In condition 3 mark j, its d witness, and, if applicable, the next candidate and its b witness. Their ordering and structural relations are FO on IDs; coincidences of slots are handled by a finite case split. The single negative condition says that no b witness belongs to a candidate at or before j. With the finitely many marks fixed, its negation is existential positive in variant marks with an FO condition on IDs. Split it at those fixed positions by guessing the intervals and order of its additional marks and factoring the FO condition with marked positions. This gives a finite union of rectangles of P tests on the intervening gaps and label tests at fixed marks. Complementing in those gaps gives finite unions of rectangles of Bool(P) tests, with arbitrary signed labels at the fixed marks. The outside existential marking is exactly a V marked product. This proves the separator claim.

The auxiliary alphabet and separator may depend on the alleged finite run. Every W proof on that alphabet preserves the separator. Therefore **no finite run, at any width, reaches any pair from the two stated regular domains**, although the explicit raw ω terms above witness a genuine ordered pair. In particular all alternative representatives of the specified scalar fibers are excluded.

## Where a stronger proof can leave this invariant

Here the initial comparability graph consists of outward stars. On the very same example, introducing incoming lower comparisons to a shared target or proving C comparisons on already constructed compound terms can change the conclusion. In particular the proof of the displayed positive pair uses the *same* μ(D(x)) both as the target of μ(Z) ≤C μ(D(x)) and as the source of μ(D(x)) ≤W μ(D(y)). The first comparison is supported by the level-shifting substitution theorem on the prescribed terms. A fresh comparison on their regular fibers does not make this identification. The proof above makes no claim of a non-ω witness, or of failure for the recursive levels-one-through-four ω calculus.

A concrete change of orientation suffices on these same domains. Add one **incoming** C fork with target μ(x), predecessors μ(z) and μ(y), for the h payload. Its premises hold by the shift of z ≤₂ x and by the reverse lower consequence of μ(x) ≤W μ(y). In a separate outward star take μ(L) ≤C μ(R). Set x'=x^ω and y'=x^ω y x^ω. The incoming fork gives μ(x') ≤W μ(y') by sandwich and μ(z) ≤C μ(x') by powering. With the same fixed gate parameters this gives μ(Z) ≤C μ(D(x')) and μ(D(x')) ≤W μ(D(y')). Release reaches the comparison

    μ(D(x'))^ω ≤W μ(D(x'))^ω μ(Z) μ(D(y'))^ω.

No new clean c(ab)*c spans a seam x|x, because the two adjoining z powers meet on the same periodic phase with gap aab. The existing clean factor of y survives in y'. Thus these witnesses lie in the same E,F inverse images. They give the same two syntactic scalars as before: the raw blocks begin with # and end with a clearing letter, so they ignore the entering bit and reset the exit bit. The decoded whole streams begin at p and finish at o, and in every successful grammatical context they occupy a sequence of complete frames. Their respective frame-category strings are unchanged. This proves equality under all two-sided contexts of each of the two regular languages. The fork witnesses here are explicitly supplied. No general decision procedure for incoming-star constraints is required.

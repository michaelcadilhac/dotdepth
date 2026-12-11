# Directed examples in the identity x²=x³

## Full screens and maximal quotients

The [screen](check_sigma4_index_two.py) enumerates reachable actions by breadth first search, tests powers of every element including the identity, and computes the least two-sided congruence containing every x²,x³ pair. A queue closes each new identification under every left and right generator. These are all forced consequences, and the final verification checks both generator stabilities on every element and every square-cube identification. Thus every morphism into a monoid satisfying x²=x³ factors through this quotient.

| Input | Least stable exponent 1 | 2 | 3 | 4 | 5 | Violations | Quotient size | Original pair | Least BFS representatives in quotient |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| [M33](m33.json) | 23 | 10 | 0 | 0 | 0 | 0 | 33 | 22→25 | 22→25 |
| [M1157](check_sigma4_proper_alphabet.py) | 359 | 729 | 55 | 5 | 9 | 69 | 30 | 326→46 | 4→4 |
| [M8953](check_sigma4_terminal_lift.py) | 1,424 | 7,313 | 215 | 1 | 0 | 216 | 63 | 403→3054 | 17→17 |

The M33 endpoint is the [false positive of the content-only lift](_archive/sigma4-two-table-literal-lift.md#a-false-returned-edge-from-diagonal-seeds). In M1157 the first failing word is #. In M8953 it is # followed by the raw data letter for old a. No quotient satisfying the identity preserves either of those two strict pairs.

## M324, a ternary terminal omission for binary upper substitution

Use the alphabet #,a,b. A token is # followed by any binary data word. Its two bits are the types of the **first** and **last** adjacent identical pairs. For each bit use 0 for aa or no pair, and 1 for bb. Call the four labels A,B,C,D in order 00,01,10,11. Accept the empty stream and all concatenations of tokens whose decoded label string has no factor C A* D. Reject any nonempty word not starting with #. Let α be the syntactic morphism of this language.

The [independent checker](check_sigma4_index_two_gate.py) obtains 24 reachable parser states, 17 minimal states, and **324 transformations**, 175 idempotent and 149 first stabilizing at the square. It checks every x²=x³ directly and prints all generators and the two full ordered endpoints. With input order #,a,b the pair is **130→169**. The former sends initial state 0 to accepting state 6 and the latter is constant at rejecting state 2.

There is also a direct identity proof. The first and last repeat bits are unchanged when a binary factor w² in any context is replaced by w³. The ordered lists of equal-neighbor events already expose the same initial and final events, including any at the seams. For a repeated factor containing # the sequence of decoded letters, apart from equal left and right exteriors, changes from U t U to U t U t U. Here U lists the wholly internal tokens between first and last # and t is the single token at a copy junction. After erasing A, absence of C A* D is absence of adjacent CD. If the projected U is nonempty, both displayed words have the same ends and the same adjacent-letter set. If it is empty, t contributes at most one letter, whose repetition cannot give the distinct-letter pair CD. This proves equivalence in both exterior contexts. The initial grammar guard is unaffected.

### A genuine pair

Put t=(ab)^ω, i=t aa t, j=t bb t and v=(ij)^ω. Spell A,B,C,D by the four profinite tokens # r v s for r,s chosen independently in i,j, in lexicographic order. Denote this substitution by ν. Their colors follow from their first and last defects. They have one BΣ₂ type. Indeed the [neutral padding calculation](_archive/sigma4-bounded-arity-macro-obstruction.md#a-track-with-two-hidden-colors) on t,i,j pulls BΣ₂ back to the scattered-subword Boolean algebra on the two active letters i,j. The neutral padding is absorbed and each r v s contains every scattered word on those letters. Prefixing # preserves equality.

On the four-letter label alphabet set

    g=C A^ω D,      d=C A^ω B A^ω D,      U=d^ω,      V=U g U.

Then g ≤_{DD₁/₂} d by the polynomial inequality over the empty-word basis, since the middle B and the repeated A are nonempty. Consequently U ≤_{DD₃/₂} V. The [one-common-type substitution](_archive/sigma4-pointlike-substitution.md#substituting-words-with-one-common-lower-type) gives ν(U) ≤₄ ν(V). Every C-to-D interval of U is spoiled by B, while V has the inserted clean interval. This proves a genuine directed pair with the two different actions computed above.

### Exclusion at every iteration

For every morphism β from an alphabet of at most two letters into this monoid, all its fibers are BΣ₃. Pick finite representatives of both generators and arbitrary finite raw contexts on both sides. If neither representative contains #, the only variable data interval is in the fixed surrounding frame or in the test for the first raw letter. Each repeat bit has both signs in Σ₃: mark the required adjacent identical pair, forbid an earlier such pair or a later one as appropriate, and include the no-pair case with its default. Quotients and inverse word morphisms preserve the bound. If both representatives contain #, each variable data interval depends on at most two adjacent generator occurrences. If just one does, every cross-image data interval has a fixed suffix, a power of the unique data-only image, and a fixed prefix. The two bits depend on the power exponent truncated at two by the identity on the bit tests. Both exterior contexts are handled as two additional fixed boundary events.

Thus, in the cases with # events, positions of decoded tokens are finitely many copies of the event positions. Either sign of a label is expressible in Σ₂ over the generator word with the two exterior events: guess the next event and the bounded intervening count, enforcing no intermediate event and exact short counts by universal tests. Handle fixed internal intervals inside one event separately. Order on copies is lexicographic and the start-of-stream guard is an endpoint test, including the empty input. This is the [two-generator context interpretation](_archive/sigma4-nonuniversal-proper-alphabets.md#a-ternary-terminal-miss-even-when-the-smaller-graphs-are-known) with the present two-bit decoder. The label language forbidding C A* D is Π₂ over pure order. Signed Σ₂ matrix predicates therefore give a Π₃ interpretation, after which the exterior events are removed by quotients. Taking the signed truth vectors of finitely many distinguishing contexts proves the asserted BΣ₃ fiber bound.

Start with diagonal upper pairs. Permit products, powers, transitivity and any true Σ₄ macro comparison on at most two letters, with each letter assigned any previously proved pair and the left and right morphisms used on the respective endpoints. If each assigned pair is diagonal, the two morphisms coincide, and every Σ₄ comparison preserves their common action by the fiber bound. This proves by induction that the whole terminal graph is diagonal. The pair 130→169 is absent for all derivations. An unrestricted lower Σ₃ comparison is more powerful here: ν(g) ≤₃ ν(d) by the one-layer common-type pullback, so a single ordinary polynomial sandwich returns the pair. There is no claimed omission for recursive ground ω deduction.

## Every fixed mixed generator arity

For each k≥1 an index-two example also defeats the [bounded mixed register calculus](_archive/sigma4-bounded-mixed-register-obstruction.md#exact-calculus-being-bounded), with arbitrary numbers of ports and exact-middle transitivity. Use k+3 private binary tracks per token. Give each its own marker and data alphabet, and close the token with a distinct terminal marker. Every track must have the same two-bit label within its token. On valid streams accept exactly the label language of M324. Use its syntactic morphism.

This language satisfies x²=x³. The bare grammar has fixed initial and final letters and local adjacency constraints. Its validity is unchanged under the identity. In a grammatical word, if the repeated factor contains no token-start marker, it can contain no literal marker at all: a nonempty repeated list of consecutive markers on this cycle must traverse an entire cycle. It therefore changes only the data of one track, where the repeat bits obey the identity. Otherwise split at the first and last start marker in the repeated factor. All whole copies contribute an internal list U of tokens and consecutive copies share the same seam token t. The fixed outer contexts include the initial and terminal partial tokens when present. The set of full tokens tested for track agreement is unchanged by passing from two to three copies. On agreement the label test is preserved by exactly the U t U argument above.

Use the same profinite spelling as for M324 simultaneously in all private tracks, with the appropriate literal punctuation. The common BΣ₂ type and the strict accepting/rejecting comparison persist by products. Every presentation on at most k+2 generators has all fibers in BΣ₃. In any fixed two-sided context some private track contains no entire nonempty generator spelling. Its data intervals are uniformly bounded by the exterior lengths plus twice the maximum generator length. Read both signs of its label by Σ₂ bounded literal tests. A mismatched token is Σ₃ by selecting its boundaries and two disagreeing signed track tests. Validity is hence Π₃, and the Π₂ macro predicate on the bounded track again lifts to Π₃. Signed finite context vectors give the claim. This is precisely the hypothesis of the [contextual lower-order invariant](_archive/sigma4-bounded-mixed-register-obstruction.md#the-contextual-relation-for-lower-ports). The proof there uses two spare generators for the exterior contexts. It gives diagonal W conclusions for the full bounded mixed calculus at every width on this x²=x³ family. As for M324, the unrestricted fresh lower binder can escape.

## Every fixed depth of permanent-token proofs

The [permanent-token hierarchy](_archive/sigma4-permanent-token-depth.md) can also be kept inside x²=x³ without changing its proof contract. The gate base uses the language asking for consecutive h positions whose gap has no factor c(ab)*c. The binary test (ab)* is determined by allowed endpoints and adjacent pairs, with the empty word included. Such a test satisfies the identity. Taking consecutive-delimiter gap existence twice, and a complement, keeps the identity.

In general, if a gap test satisfies the identity, so does the language asking for two consecutive markers of given types with the gap passing that test. A repeated factor without a marker changes at most one gap, in which the identity applies. If the factor has a marker, the same internal and exterior gaps and the same cross-copy gap types already occur at two copies. This works also for multiple marker types. Boolean combinations and inverse letter erasures preserve the identity. In the recursive domains the token syntax uses only endpoints and allowed adjacent pairs. To check every payload, take as markers all fresh skeleton labels and the two new delimiters. A violation has a skeleton label followed by the closing delimiter as its next marker with a failing data gap. The skeleton test is an inverse erasure. Thus the product syntactic monoids of every level pair satisfy x²=x³. The strict bound is on the depth of the specified permanent-proof calls, with no general fixed depth sufficient.

Run both finite screens from the repository root with

    python proof-search/check_sigma4_index_two.py
    python proof-search/check_sigma4_index_two_gate.py

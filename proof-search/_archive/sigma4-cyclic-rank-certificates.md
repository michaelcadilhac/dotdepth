# Finite recursive comparison certificates with a shared source

Let (`α:A*→M`) be a finite morphism. A family of individual comparisons at bounded rank need not have compatible choices of source. Here all the endpoints are words in a *single* finite library; the words simultaneously assigned to its symbols change with rank. This gives a recursively enumerable, sound lower rule for the mixed predicate in [the sandwich test](sigma4-sandwich-mixed-covering.md). It can be used alongside any independently sound lower rule.

## A certificate and its finite checks

Use the ordered-word EF game with at most `k` moves and at most `ℓ−1` changes of side, initially on the left. We allow an initial change of side spending one change. Write `p ≼(ℓ,k) q` for the existence of a Duplicator strategy. Winning these games for all ranks implies the ordinary `Σℓ` formula implications, by the prenex EF induction. The games compose under concatenation, including with literal marked positions already matched. To see the composition, run the two local strategies on moves in their respective intervals. When a local interval receives no move during a change of side, its next local move can spend that change if necessary. The local strategies preserve labels and the internal order, and interval order gives the remaining atomic tests. Relations at fixed parameters are reflexive and transitive by copying and composing strategies.

Data consist of a finite alphabet `I`, a seed morphism `σ:I*→A*`, an endomorphism `h:I*→I*`, and a finite list `Rℓ` of pairs of words over `I`, for levels up to four. Require `ασh=ασ` on the generators. At any level one can use pairs in that level's list inside arbitrary contexts, by transitivity, and by reflexivity. Every such derivation used below is part of the certificate, so no decision procedure for a word-rewriting problem is needed.

For `P→Q` in `Rℓ`, require the following.

1. For each token occurrence `h(P)=L i R` supply a matching occurrence `h(Q)=L′ i R′` and derivations of `L→L′` and `R→R′` at level `ℓ`.
2. If `ℓ>1`, supply a derivation of the reversed `Q→P` at level `ℓ−1`.

There is an optional additional level-one rule: permit a pair of nonempty words `P→Q` when all their letters belong to an `h`-invariant subalphabet `D` on which each seed word has the same nonempty raw alphabet `B` and each `h(i)` has length at least two. Such pairs do not have to pass the occurrence check. They may occur in derivations at level one.

**Soundness.** Simultaneously, `σhᵏ(P) ≼(ℓ,k) σhᵏ(Q)` holds for each listed or derived pair. At rank zero all pairs win. Induct first on rank, and within the new rank on increasing level. For a first move on the designated side, choose its token occurrence in `h(P)`. Use the same position of the identical word `σhᵏ(i)` on the right. The rank-`k` comparisons of the two outer intervals follow from the prefix and suffix derivations. The prefix and suffix *inside* the copied word agree, so concatenation gives the strategies on the two sides of the selected position. An initial switch is covered by the lower-level reverse at the new rank. This argument also allows empty seeds. A move occurs only inside a nonempty instantiated token.

For the optional rule, a nonempty `σhᵏ(Q)` contains at least `2ᵏ` successive factors each containing all of `B`. In a one-sided `k`-move game on any word over `B`, `2ᵏ−1` such factors suffice: match the first chosen symbol in the middle factor, retain at least `2ᵏ⁻¹−1` full factors on either side, and recurse in the chosen interval. No switch is available at level one. This proves the claimed finite test.

For mixed comparisons use the same word `P` in `R₄` obligations `P→Q₁,P→Q₂` and the `R₃` obligation `Z→P` (derived pairs also suffice). All scalar values are constant. Compactness of the tuple of four sequences gives a single tuple of profinite witnesses. For each formula the comparison holds on a tail, so the limit satisfies the full comparisons. Equivalently, one can take factorial exponents of `h` throughout: each finite quotient on `I*` refines to the intersection of kernels of all morphisms from `I*` into the same finite target. This is a finite fully invariant congruence on which `h` acts as an endomorphism of a finite monoid. The factorial powers stabilize there, hence simultaneously give profinite limits for every `P`. Applying `σ` gives the same common-source conclusion.

## A productive non-reflexive cycle

Take `I={X,Y}`, `h(X)=XX`, `h(Y)=XYX`. Let `σ(X)=p` and `σ(Y)=p q p`, where `α(p)=e=e²` and `alph(q)⊆alph(p)≠∅`. Both projections are stable. At level one use the optional rule for `I`. At level two let the complete list be

    X → XX          X → Y.

Every nonempty word over `X,Y` is derivable from `X`: expand to the required number of letters and change the selected letters. For either listed obligation, match the two occurrences of `X` in `h(X)` to the first and last `X` in the right expansion. The two substantive context obligations each start at `X` and have nonempty target, hence they have finite derivations. Both reverse obligations are authorized at level one. Consequently the cycle certifies an actual `Σ₂` comparison of scalars `e→e α(q) e`. It can be strict: take the recognizer for occurrence of the literal factor `aa`, take `p=(ab)ᴺ` with `α(p)` idempotent and take `q=a`. The two sides have distinct acceptance, while the certificate works at every rank. This is a test of productivity, independent of the upper graph approximation.

An unbounded search through finite certificates is a lower enumeration. Equality of its graph with an independently sound decreasing upper graph is a valid test when equality occurs. No completeness or guaranteed halt for this search follows from finite verifiability or from compactness.

The [rank-lift construction](sigma4-cyclic-rank-lift.md) gives explicit productive comparisons through level four. Its substitutions have multiple communicating components. The following restriction explains why one cannot replace the construction by a primitive substitution.

## Primitive substitutions collapse at level three on aperiodic inputs

Suppose `h` is growing and primitive: some power maps every token to a word containing every token. Suppose also that the raw monoid M is finite and aperiodic. Then every level-three or level-four comparison `P→Q` accepted by the finite cyclic rule above has

    ασ(P) = ασ(Q).

First recover comparisons on the *token alphabet*. A nonempty invariant subalphabet of a primitive h is the whole alphabet. Replace the raw seed morphism in the soundness proof by `hᴺ:I*→I*` with N large enough that every seed now contains all of I. All occurrence checks and all authorized level-one alphabet checks still hold. The scalar stability requirement is irrelevant to the EF conclusion (use the trivial recognizing monoid if desired). Thus `hᴺ⁺ᵏ(P) ≼(ℓ,k) hᴺ⁺ᵏ(Q)` on the token alphabet. For any fixed finite collection of Boolean `Σ₂` tests, these words agree at all sufficiently large k when `ℓ≥3`: each test and its complement have equivalent `Σ₃` sentences.

Put `mᵢ=ασ(i)`. All these values lie in one 𝓙-class J, since each `hᴺ(i)` contains each j and has product `mᵢ`. The two-letter product of some generator factors lies in J: take a sufficiently long expansion of a generator; its whole product and all its letters are in J, and the 𝓙-order bounds each consecutive subproduct from above and below by J. Thus J is regular. Here are the finite-semigroup facts used below. In the regular principal factor of an aperiodic finite semigroup every nonzero element is specified by its 𝓡-row and 𝓛-column; the structure group in the Rees representation is trivial. Two elements multiply inside J precisely when the column of the first and row of the second are compatible. In that case the result has the first row and last column. A product of any number of J elements therefore stays in J precisely when all consecutive pairs are compatible; this assertion concerns the product in J, and does not compute a product that has already left J.

Call the seam between consecutive tokens i,j bad if `mᵢmⱼ∉J`. Each expanded variable `hᵈ(i)` has no bad internal seam. Accordingly `hᵈ(P)` has at most `|P|−1` bad seams when P is nonempty, and likewise for Q. The scalar of any nonempty word with finitely many bad seams is determined by its first and last token and the ordered list of its bad *token pairs*. Cut at all the bad seams. Each nonempty intervening run is in J and its value is given by the indicated first row and last column. Multiply these run values in the original monoid, which includes the lower classes.

For words with at most `max(|P|,|Q|)` bad seams, a fixed finite collection of Boolean `Σ₂` tests determines this record. The first and last tokens can be tested at level two. To test an ordered sublist of specified bad pairs, existentially mark their starts and ends, require strictly increasing starts and prescribed token labels, and universally forbid any point between each start and its end. Overlapping seams are allowed. The finite upper bound on the number means this information determines the entire list, including multiplicities. Emptiness is tested separately. The preceding token-alphabet comparison gives equal records for the two high expansions. Their raw scalar evaluations are exactly `ασ(P),ασ(Q)` by stability. This proves the claimed collapse, even when P and Q are words of several tokens and their values themselves fall below J.

The hypothesis concerns the precise occurrence-based rule above, including its stated bottom rule. It does not assert that every comparison of profinite points obtained from primitive substitutions is trivial after arbitrary projections.

## Fixed literal letters cannot be absorbed by a cyclic power

This is a different obstruction, for arbitrary h including reducible or erasing h. If `h(a)=a` for one token a, then no contextual derivation at level at least three has either form `P a→P` or `P→P a`. This prevents a faithful *term-labelled* translation of even the equality `a^ω a=a^ω` in finite aperiodic monoids when the same literal token must remain fixed.

Erase from I all mortal tokens (those some iterate of h sends to the empty word); denote the erasing projection by π. On the surviving alphabet the induced endomorphism g satisfies `πh=gπ` and is nonerasing. For a surviving token i, `|gᵏ(i)|` is nondecreasing. It either stabilizes to a finite positive integer `d(i)` or goes to infinity. Call the latter tokens growing. A word has unbounded lengths under iteration exactly when it contains a growing token.

Independently of the optional level-one axiom, a derived level-`ℓ` pair `P→Q` for `ℓ≥2` implies

    gᵏπ(P) ≼(ℓ−1,k) gᵏπ(Q)

over the surviving token alphabet. Rerun the rank induction with π as the seed map and level two as the one-sided base: its first-move checks still apply and no initial switch is allowed at this shifted base. Higher levels retain their original reverse obligations. This loses one block and uses no assumptions about raw alphabet uniformity. In particular at `ℓ≥3`, finite limiting length on either side forces the same finite limiting length on the other, since every exact finite length and its complement belong to `BΣ₁⊆Σ₂`. The same applies to the *contexts* derived for a generator occurrence.

Define the signature of P by examining the finite string `πh(P)`. Its first entry is the flag that a growing token occurs. Its second entry is the sum of `d(i)` over all tokens after its last growing token, or over the whole word if there is none. For every listed occurrence-checked obligation `P→Q` at level at least three these signatures agree. The growth flags agree by the shifted comparison just proved. If neither grows, that comparison supplies equality of finite limiting lengths, unaffected by shifting the iteration by one. Otherwise, in `h(P)` choose the last surviving growing token. Its prescribed match in `h(Q)` is the identical token. The projected suffix on the left has finite limiting length, so by the derived context comparison the right suffix also has that same finite limiting length. The matched token must therefore be the last growing token on the right, and the second entries agree.

Signature equality is preserved under all contexts: on appending a word with a growing token the suffix entry resets to that word's entry; on appending a word without one its finite length is added to the previous entry. The flags combine by disjunction. Consequently the equality holds throughout each contextual derivation, yet appending a fixed surviving a adds exactly one. This proves the obstruction.

There is a scalar limitation on its use as a negative example. If raw profinite `u` and `u a` already agree in `BΣ₂` for a literal raw letter a, every suffix of each finite length must consist entirely of a's (first rule out finite u by exact-length tests, then induct on the suffix length). Hence `α(u)α(a)=α(u)` in every finite aperiodic monoid by stability of a sufficiently long terminal power. The syntactic obstruction above does not by itself exhibit an omitted aperiodic scalar pair.

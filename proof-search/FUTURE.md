# Proof status and next tasks

## Goal of the current proof search

**Simplify the proof of decidability of separation throughout concatenation hierarchies.**
Use [Paperman III](../clean-13/paperman-ideals.tex) as the reference.
Check each proposed simplification against both the ordinary hierarchy
and the hypotheses on the base in §5. Preserve intrinsic termination
and avoid a separate upper approximation. Count a construction as
eliminated only when both the algorithm and its proof dispense with it.

## Separate research on the ideal structure of finite monoids

Neither result below is needed for the general decidability theorem.
Both concern the ordinary hierarchy. Retain them for more precise
statements about particular monoids.

- [Comparison edges and principal left ideals](paperman-tree-divisibility.md).
  When is the bound from the number of $\mathcal L$-classes in a regular
  $\mathcal J$-class sharp?
- [Minimal ideals and DS](paperman-minimal-ideal.md).
  Which monoids outside $\mathbf{DS}$ also have the same directed pairs
  at every level from two onwards? Can one localize the need for
  comparisons to regular $\mathcal J$-classes that fail to be subsemigroups?

## Earlier search for a stable expansion

The following sections record the work around [clean-1/main.tex](../archive/clean-1/main.tex)
([PDF](../archive/clean-1/main.pdf)). The aim was to construct a sound, stable
finite expansion from lower-level information and deduce completeness
from stability.

**Latest round.** Start with the [proof by counting strict insertions](insertion-quotient-proof.md) ([PDF](insertion-quotient-proof.pdf)) and its [audit](insertion-quotient-audit.md). The pointwise theorem now gives completeness of any stable expansion directly. One forest argument proves that theorem. Its height bound $(b+1)(h+2)$ uses the least depth satisfying the product and strict insertion inequalities. It counts successive enlargements along a branch. The hypotheses are unchanged. Whether fewer rounds suffice for the actual comparisons on a given input remains a separate question.

**Six earlier simplifications.** See the [simplified proof](simplified-quotient-proof.md) ([PDF](simplified-quotient-proof.pdf)) and [six-part audit](simplified-quotient-audit.md). The forest argument now uses a short prefix induction and bounds the height by $(b+1)(h+2)$. Rewriting reads the initial letter labels directly. The path computation assembles the full additions from single successful comparisons. The hypotheses and conclusions are unchanged.

**The stable quotient.** See [A stable quotient for polynomial closure](stable-quotient-proof.md) and its [independent audit](stable-quotient-audit.md). Evaluating the final row directly gives all records. Constructing the finite expansion instead uses strict comparisons on earlier output rows. It gives a single test morphism $q$ for the input morphism $\mu$ and level. For each $\mu$-recognized language $X$, the positive language $q^{-1}(\uparrow q(X))$ separates $X$ from every $\mu$-recognized language from which it can be separated at that level. The [last section](stable-quotient-proof.md#one-quotient-separates-all-separable-pairs) explains why its image is least and why the language itself need not be.

**The two rewrite identities.** See [Stable expansions by iterated insertion](round-expansion-proof.md) and its [independent audit](round-audit.md). The algorithm starts with a table on the letters and the empty word. Each further operation adds witnesses at idempotents and closes under products and limits. To impose a new support condition, [insert a bounded block of rounds](round-identities.md) after the table and after each existing round. A [single induction on the level](round-evaluation.md#why-the-calls-terminate) proves termination. The [boundary examples](round-boundary.md) explain why the blocks after existing rounds matter.

**Previous round.** See the [pointwise proof](pointwise-expansion-proof.md) and its [independent review](pointwise-expansion-audit.md). The [comparison with the original draft](essence-assessment.md) led to [pointwise generation](pointwise-hull.md). The rounds recover every full support at the very word where it holds. This lets us handle one target at a time while retaining all earlier demands at that word. See the [independent audit](pointwise-audit.md) and the [alternative algorithm on finite expressions](support-compiler.md). The [preceding proof](stable-expansion-proof.md) and [its audit](stable-expansion-audit.md) are preserved for comparison.

**Scope of the direct construction.** The [direct construction](direct-proof.md#1-direct-construction-on-a-fixed-alphabet) and [exact addition lemma](exact-burst.md) achieve this for pure order. The [group proof](direct-groups.md) extends it to every positive half-level over a quotienting Boolean algebra of group languages with decidable separation of the empty word from regular languages. One may adjoin a supplied finite quotienting lattice. See the [independent audit](exact-audit.md) and [research ledger](direct-ledger.md). The general question remains whether ordinary separation alone suffices for an arbitrary positive variety.

For an input morphism `μ:A*→M`, the construction should return a finite refinement with supports carrying simultaneous upper witnesses at a common first word. The scalar triangle must hold for lower pairs in the actual expansion. The search is for a construction that reaches this point before the exact higher-level table is available and without taking an exhaustive enumeration of true higher-level pairs or supports as a separate input. A weaker effective hypothesis than `X_e` would also be progress if it transfers to the next polynomial step. A result for one level or monoid family should state precisely which part would still need to generalize.

The upstream notes record two stages. Michaël's [proof-structure notes](polynomial-closure-proof-proposal.md) developed bounded completion of witnessed expansions and tried to recover a smaller finite algorithm. Charles's [continuation](README.md#continuation-by-charles) separates those goals. The two manuscripts give complete arguments under their stated hypotheses. The remaining questions concern the information and computations required by a simpler construction.

## What is established

### Two uses of one lemma

In the internal application, keep an arbitrary finite observation of the source. The round bound uses only the two-sided ideals of the monoid of demands. The same closed record fibre therefore meets every finite neighbourhood of the original word and contains that word. More precisely, the full support $D(x)$ occurs by round $d(D(x))$. A smaller request $F$ need not occur by $d(F)$, as the [unary example](pointwise-audit.md#pointwise-equality) shows.

The external application uses the empty word and letters to construct an explicit list of polynomial tests. It produces a finite stable expansion. The support of a state must have one common source over its projected image. It need not be realized at every representative of the state. Both applications use the [same forest argument](one-forest.md#one-forest-bound). A strict change of record starts a fresh sequence of greater ideal depth.

For a mixed base $C$, put $P_1=\mathrm{Pol}(C)$. The first jump uses $\mathrm{Lat}(C\cup\mathrm{co}P_1)$. In the [six-element example](mixed-first-step.md), using $\mathrm{co}P_1$ alone forces the false directed pair $(011,000)$ on every refinement. This also holds after adjoining arbitrary group languages. At subsequent jumps the previous Boolean level already contains $C$, so its explicit inclusion is redundant.

### Building the expansion before reading the answer

[Section 1](direct-proof.md#1-direct-construction-on-a-fixed-alphabet) chooses finite lower tests in reverse order of the depth of the record in the two-sided ideal order. A strict enlargement of a support pays for forgetting one layer of tests. A finite forest bound then gives a list of polynomial languages. The algorithm keeps the truth values of these languages and their quotients. Every input word belongs to a list member whose entire image has a common source. This proves joint soundness of the returned supports. Polynomial insertion gives the scalar triangle on the actual output monoid.

The extra input for an enumerable quotienting lattice is a positive comparison test at a strict enlargement of an idempotent record. It asks whether **some source already in that row**, in a specified lower test cell, has a lower successor of a prescribed image. [Section 2](direct-proof.md#2-exact-lower-queries-for-pure-order-by-bounding-the-generating-families) computes these tests for pure order. It bounds the intermediate family from both sides and obtains equality after closed product generation. No precomputed higher table or independent enumeration of higher witnesses is needed. The construction gives no practical size bound for running on the large examples.

### Exact additions and group bases

The [next-round plan](next-round-plan.md) led to a simpler replacement for Section 2. The [exact calculation](exact-burst.md) collects all eligible middles at the same idempotent record, finite image and lower demands. The first words used for these individual comparisons may differ. Multiplying them and taking the idempotent power gives one source. If $F$ is the old support and $J$ is the set of eligible middles, this source admits all middles in $FJF$. That suffices because $F^2=F$ gives $F(FJF)F=FJF$. This computes the weakened simultaneous additions exactly, before closing under products.

The [group proof](direct-groups.md) retains the possible group images of a whole tuple of demands, described by a regular language. Every idempotent source maps to the group identity. A failed test can therefore be handled by finding a separator on that identity fibre and checking it directly with the same computation. The more general hypothesis (I) asks for a finite description of the base comparison on this fibre and effective enumeration of the base. The result concerns positive half-levels only.

### Restricted constructions from ordinary separation

The [delimiter construction](direct-blocks.md) uses ordinary lower separation alone once the old monoid has a stable expansion. It handles a locally trivial ideal of exceptional products. [The binary extension](direct-blocks-binary.md) handles two idempotent exceptional values even when they do not commute. Neither argument covers arbitrary exceptional values.

### The witnessed proof

In the [integrated manuscript](../src/main-fix.tex), a record `(s,F)` belongs to a particular profinite source. Every image in `F` has an upper witness for that same source. A round lifts the old sources and uses burst to combine independent lower comparisons. For a fixed input and output record, it computes the added sources exactly, before closing under products or taking finite projections. The Green-ideal rank bounds the number of rounds. At stationarity the relation is the least stable closed relation containing the initial records. Finite observations and finite Simon forests, together with compactness for unbounded products, give completeness. This is the common-source notion of stability.

The effective theorem uses `X_e`, which supplies closed generation and constrained lower comparisons at idempotent projected values. The construction returns the full property `X` at the polynomial step. It gives separation and membership for pure order, and positive half-level results over the finite, group, and mixed bases specified in the manuscript. The group initialization uses a stated singleton-versus-regular separation hypothesis. Covering is a separate consequence of computing all the simultaneous records. Algorithm 2 uses those records to certify the supports of a finite ordered test quotient and refines the quotient after a failed support. In the positive-variety setting it returns a finite expansion satisfying the original scalar triangle.

[Integrated PDF](_archive/upstream/main-integrated.pdf) · [Earlier full projection proof](integrated-polynomial-closure-proof.md) · [Earlier proof proposal with concept audit](polynomial-closure-proof-proposal.md)

### The scalar triangle via finite refinement

The [stability manuscript](../src/main-stability.tex) keeps the original scalar stability condition. The tentative rounds can reach a plateau that fails the stability test. The fallback searches finite expansions and checks their edges against an exhaustive positive enumeration. For covering it certifies full supports at one source rather than checking their edges individually. The pure-order witness theorem supplies the positive enumeration using ground `ω`-terms.

The [strict-refinement note](raffinement-expansions-stables.tex) gives a more directed search. On a fixed finite refinement of the input, saturate by the scalar triangle using ordinary lower pairs in that refinement. Its projected table is an **upper bound**. A false simultaneous record is excluded permanently by a finite refinement. Run that search alongside the enumeration of positive certificates. For separation there are at most `|M|²` strict decreases of the projected pair graph. For full supports the corresponding bound is `|M|·2^|M|`. These count strict changes in the readout. The size of a useful refinement and the time spent finding it remain unbounded by those counts.

[Stability PDF](_archive/upstream/main-stability.pdf) · [Strict-refinement PDF](raffinement-expansions-stables.pdf) · [Ground-witness proof and scope](all-level-compact-feedback-proof.md)

## Which finite shortcuts fail

- **Finite projections of arbitrary relations have a sharp limit.** With trivial base, exact finite images suffice to compute every level-one support. At level two, even a single positive answer against a fixed regular target cannot be uniformly semidecided from that information. The [binary example](trace-boundary.md) has products, unit and cuts. The input is a program for a multivalued source. Its fixed upper target has a [46-element aperiodic syntactic monoid](check_trace_boundary.py). This leaves open what ordinary separation can do for the specific rows generated from letters.

- **A plateau of lower-only observations need not be sound.** The [simultaneous example](direct-plateau.md) works at every pure-order step from Π₁ onwards and satisfies `x²=x³`. Two lower-indistinguishable sources force incompatible arms into one state forever. The earlier [M1250 example](sigma3-lower-profile-stability-obstruction.md) already gives a spurious scalar pair at Σ₃. The direct construction keeps polynomial tests at the output.

- **Diagonal-seeded lower-pair saturation on the alphabet of current rows is incomplete.** The raw full-middle rule misses `(72,385)` on M777 at Σ₃ and `(403,3054)` on M8953 at Σ₄. The latter proof embeds every raw round in the terminal table of the projected two-table rule. Neither omission is a bounded-run result. The proposed source-containing flow inherits the obstruction because its supports lie in the same terminal table. Synchronizing the input with an arbitrary finite quotient and projecting back cannot fix this particular rule. This is compatible with strict refinement of the *upper bound* above, which changes the monoid on which the scalar triangle is tested. [Obstruction](obstruction-stabilite-table-brute.tex) · [Decoder construction](sigma4-terminal-counterexample-lift.md) · [M8953 input](m8953.json)
- **Unconstrained pairs forget compatibility.** At one idempotent, locally stable supports can each pass the triangle while their union misses a mixed sandwich. The integrated manuscript gives a finite-band theorem and an explicit 288-element example. Its 956-element example additionally shows why a successful rule for scalar rows or chains entering zero cannot just be multiplied to obtain two successors sharing one zero source. Taking the union over the eventual cycle of powers of a *single* witnessed support recovers the relevant nine images in that example. [Mixed flanks and zero branching](../src/main-fix.tex) · [Mixed-corner check](verify-mixed-corners.py) · [Zero-branching check](verify-zero-branching.py)
- **The identity `x²=x³` calls for its own test cases.** The largest quotients satisfying the identity collapse the disputed pair on M8953 and the screened pair on M1157. A separate graded block construction does preserve the identity and refutes replacing pairs in a stable expansion by pairs between their images, even at a nonzero idempotent. There are also fixed-alphabet lower bounds on the rank of ground witnesses under this identity. These results address distinct claims. [Quotient screen](sigma4-index-two-screen.md) · [Graded block obstruction](stabilite-par-extension-de-blocs.tex) · [Rank bounds](sigma4-square-stable-fixed-alphabet.md)

## Earlier priorities for the stable expansion

1. **Remove the extra positive test or identify its precise scope.** For the strict comparisons in [Section 1](direct-proof.md), can ordinary separation alone certify that a lower successor exists at a source in the prescribed row and cell? The pure-order proof uses lower family computations. Test whether those computations can be replaced by ordinary separation or propagated from a broader class of bases. The restriction on the queries alone does not prove a strict weakening of `X_e`.
2. **Weaken the effective input on a single polynomial step.** The integrated manuscript isolates the positive question for an idempotent row intersected with a finite morphism fibre, with a specified target image. Its negative side can be enumerated from regular lower separators. Seek a positive semidecision from ordinary lower separation, or isolate an additional hypothesis that provides it and survives the polynomial step. A proof should work on generated rows and preserve the specified source fibre. A clopen approximation that changes the comparison, or separate witnesses for the arms of a support, does not establish this. This is the remaining issue in propagation from ordinary lower separation alone. [Single-step hypothesis](../src/main-fix.tex) · [Earlier constraints](localized-simplification-search.md)
3. **Extend the two-exception construction.** The [binary proof](direct-blocks-binary.md) replaces a run with value x by a powered run without changing its image because x is idempotent for the overlap product. For a nonidempotent value this can change the anchor. Test whether grouping equal consecutive junctions up to the idempotence threshold preserves the alternatives at those same positions. Keep the [graded obstruction](stabilite-par-extension-de-blocs.tex) as a regression test.
4. **Find useful bounds for refinement.** A bound on strict decreases supplies no bound on the size or depth of the useful test quotients. Seek one for an explicit input family. For a proposed finite lower observation, the distance-automaton criterion asks both whether the accepted domain covers the entire fibre and whether the minimum number of marks is bounded. To turn that criterion into a proof method, show that some observation succeeds on a certified sound table. Start with scalar rows, then test whether the argument also preserves simultaneous constraints. [Distance-automaton proposal](Rapport-burst-lift-stabilite.md)
5. **Locate the boundary for stars at regular states and at zero.** The integrated manuscript gives a common source for the regular corner and a tree-transfer theorem with principal-ideal and inner-inverse hypotheses. It also separates scalar and chain propagation at zero from branching at zero. Use the mixed-corner and zero examples to test whether a candidate preserves arms jointly. For products of compact blocks, start with equal upper profiles, where the manuscript gives an exact calculation, and formulate a verifiable compatibility condition for unequal profiles. The presented-source example without a ground `ω`-term representative is a boundary on applying the pure-order enumeration to arbitrary constrained rows. [Regular corners, compact powers and zero](../src/main-fix.tex)

Boolean-closure membership and general Boolean-level separation remain outside the present decision results. They are separate from the question of simplifying the positive induction.

## Earlier notes worth retaining

| Note | Current role |
| --- | --- |
| [Second-level expansion](finite-expansion-second-level.md) | Complete Σ₂ special case using subword paths. The cut mechanism here does not supply the required lift at higher levels. |
| [Fourth-level finite targets](sigma4-finite-target-proof.md) and [fifth-level observations](fifth-level-finite-observations.md) | Exact finite-target and finite-array computations in their stated scopes. Useful for testing the single-step interface. |
| [Finite enrichment search](localized-simplification-search.md) and [finite expansion continuation](finite-expansion-continuation.md) | Soundness, quotient and flattening results, and the source-reconstruction obstructions. |
| [Fourth-level expansion test](fourth-level-expansion-test.md) and [flow boundary obstructions](flow-boundary-obstructions.md) | The original tagged extraction fails even on the block example. The revised flow passes that example, but the general stability claim is refuted by M8953. Its regular-boundary lemma still explains the need for an actual lifted comparison. |
| [Minimal graded expansion](minimal-graded-expansion.md) | A complete family with a sharp minimum and uniqueness up to the specified isomorphism. It provides a model for identifying the information a stable expansion must retain. |

[Research-file index](README.md) · [Upstream snapshots](_archive/upstream/README.md) · [Prompt for an agentic proof search](agentic-search-prompt.md)

# Proof search

This is a research archive. The [first corrected proof](_archive/all-level-feedback-writeup.pdf)
and its [internal check](all-level-compact-feedback-independent-audit.md)
cover all positive alternation levels. The [Boolean extension](boolean-all-levels.md)
came later. See the [project history](../README.md#history) for dates and the
[current paper](../clean-15/) for the proof used today.

## Separation and polynomial closure

Both constructions give a positive variety with uniformly decidable covering
and separation for which separation becomes recursively enumerable complete
after polynomial closure.

* [Varying alphabet](positive-variety-separation.md) ([PDF](positive-variety-separation.pdf)).
  A finite basis of words gives a direct algorithm for computing the least
  language in the variety containing a given regular language.
* [Fixed binary alphabet](positive-variety-separation-binary.md) ([PDF](positive-variety-separation-binary.pdf)).
  A different variety gives the reduction over two letters by encoding the
  machine index in the spacing of long gaps.

## Earlier research programme

For new research, read the [proof-search guidelines](../CHARLES.md).
The main goal is to simplify the general decidability proof for
concatenation hierarchies in [Paperman III](../clean-13/paperman-ideals.tex).
[FUTURE.md](FUTURE.md#separate-research-on-the-ideal-structure-of-finite-monoids)
lists the sharper multiplicity bound and the DS result as separate
questions about the ideal structure of finite monoids.

## Earlier work on stable expansions

The [mathematical skeleton](stability-skeleton.md) develops a new
organization around the least stable relation at a word and the least
stable expansion on a finite refinement. It separates the finite forest
argument from the algebraic bound on rounds. The [skeleton audit](stability-skeleton-audit.md)
records the checks and a finite example distinguishing the least objects.

Start with [A stable quotient for polynomial closure](insertion-quotient-proof.md)
([PDF](insertion-quotient-proof.pdf)). The pointwise theorem (3) gives
completeness for any stable expansion. The number of rounds is bounded
by the number of strict insertions along a branch.

## Reading the proof

- [Rounds and cuts](insertion-quotient-proof.md#two-ways-to-build-a-target).
  A round can be formed without cuts in its first argument. Cuts are
  used to show that the output is again a target.
- [The finite cover](insertion-quotient-proof.md#a-finite-cover-that-preserves-an-arbitrary-observation).
  Witnesses may have different sources. Multiplication keeps their
  product in the prescribed idempotent cell.
- [Applying the pointwise theorem](insertion-quotient-proof.md#two-applications-of-the-same-cover).
  The triangle proves containment of each successive row in the proposed
  relation. The [rewrite identities](insertion-quotient-proof.md#the-two-identities)
  show which initial row receives the next block of rounds.
- [Effective comparisons](insertion-quotient-proof.md#what-we-need-to-decide)
  use the graph of the input morphism to recognize the failed fibres.
  [Termination](insertion-quotient-proof.md#why-the-calls-terminate)
  explains the two roles of the prefix in the induction.

## Verification

The [independent audit](insertion-quotient-audit.md) compares the
[previous proof](simplified-quotient-proof.md) with the version in
commit `a07d708`. The subsequent revision makes the hypotheses and
applications above explicit. The audit also proves the general
improvement in the round bound. To reproduce the finite comparison
on all 45 monoids of size at most four with equality order, run
`python3 -B proof-search/check_insertion_depth.py` from the repository root.

## Research index

See [FUTURE.md](FUTURE.md) for the current goal and the earlier stability search. The manuscript from that search is in [clean-1](../archive/clean-1/README.md). Earlier manuscripts in [main-fix.tex](../src/main-fix.tex) and [main-stability.tex](../src/main-stability.tex) give the integrated proof and the separate stability argument. The notes below describe particular proofs, variants, and examples.

The [agentic proof-search prompt](agentic-search-prompt.md) specifies the direct stability target, the roles and their reading packets, and the rules for auditing and resuming work.

## Computing with rounds

| Note | Contents |
| --- | --- |
| [Proof by counting strict insertions](insertion-quotient-proof.md) · [PDF](insertion-quotient-proof.pdf) | Start here. One forest proof yields pointwise completeness and the implication from stability. The round bound counts strict insertions along a branch. |
| [Eight-part audit](insertion-quotient-audit.md) | Checks the changes and proves the improvement in the bound. See the [review record](direct-ledger.md#counting-strict-insertions) and [finite check](check_insertion_depth.py). |
| [Simplified proof](simplified-quotient-proof.md) · [PDF](simplified-quotient-proof.pdf) | Previous round. The proof uses a common finite forest argument, syntactic rewriting and one edge per strict comparison. |
| [Six-part audit](simplified-quotient-audit.md) | Checks the revised arguments individually and together. See the [review record](direct-ledger.md#six-simplifications) for the reader assessments. |
| [A stable quotient for polynomial closure](stable-quotient-proof.md) | Earlier version. The proof distinguishes computing the records from constructing one quotient that yields actual separators for all input acceptance sets. |
| [Independent check of the stable quotient](stable-quotient-audit.md) | Verifies the construction and the simultaneous separator formula. Includes the stronger statement for finite covers. |
| [Stable expansions by iterated insertion](round-expansion-proof.md) | Previous complete proof. It constructs the quotient and computes the required comparisons using only finite expressions. |
| [Independent audit](round-audit.md) | Checks the identities, termination, integrated proof and boundary examples. |
| [When the extra rounds matter](round-boundary.md) | At the trivial base one can omit the extra rounds after an old round at request level one. A binary example rules this out in general at every higher level. Includes an aperiodic variant and a [finite check of the binary example](check_round_boundary.py). |
| [One round as a primitive](next-essence.md) | Comparison with the original paper and the two identities that simplify the lower computation. |
| [Generation by literals and rounds](round-identities.md) | Direct proof for cuts, the seed at the empty word and letters, and the effect of adding one demand to a round. |
| [Evaluating a sequence of rounds](round-evaluation.md) | The finite computation, with a termination proof by induction on the level. The preceding identities give a shorter treatment of cuts. |

## Simplifying the direct proof

| Note | Contents |
| --- | --- |
| [Pointwise expansion proof](pointwise-expansion-proof.md) | The same local rule constructs a stable expansion and computes the lower comparisons one target at a time. |
| [Final manuscript audit](pointwise-expansion-audit.md) | Independent review of the integrated argument, including the two inductions and the hypotheses on the base. |
| [What the proof can dispense with](essence-assessment.md) | The planner's comparison with the original draft and the two proposed simplifications. |
| [Pointwise generation](pointwise-hull.md) | The full support at the original word is reached at a depth depending only on that support. Covers both choices of initial records. |
| [Independent audit of pointwise generation](pointwise-audit.md) | Checks the two seeds, the single-target induction, termination of the compiler and the limits of the depth bound. |
| [Finite expressions for supports](support-compiler.md) | Alternative algorithm that takes explicit expressions for the relations. Proves termination even for nested additions. |
| [What finite projections can decide](trace-boundary.md) | At the trivial base, finite projections suffice at level one. Even with cuts they cannot uniformly semidecide a level-two support for arbitrary supplied relations. The [finite check](check_trace_boundary.py) computes the fixed 46-element aperiodic target and checks every gap length. |
| [Earlier integrated proof](stable-expansion-proof.md) | The version with simultaneous targets and replacement by a word agreeing on the lower tests. |
| [Integrated proof audit](stable-expansion-audit.md) | Independent check of the final manuscript, including repeated levels and the order of computation. |
| [Search plan](ten-point-plan.md) | What made the original exposition easier to follow, and which obligations a simpler proof must preserve. |
| [One finite cover lemma](one-forest.md) | Uses the same forest argument for intermediate rows and the final expansion. A strict change of record causes a restart on a sequence of greater ideal depth. |
| [One operation on relations](binary-operation.md) | The lower computation builds the same kind of support at each level. The main proof groups targets at one level. The last section reduces this to one target. |
| [Independent proof audit](ten-point-audit.md) | Checks the finite cover, the support operation, the mixed example and an alternative proof of its general criterion. |
| [Why the first jump needs the base](mixed-first-step.md) | A six-element ordered monoid on two generators rules out dropping the original lattice at the first Boolean jump. |
| [Mixed example check](mixed-first-check.md) | [Reproducible screen](check_mixed_first_step.py) of the finite data for this example and the corresponding monotone maps on small chains. |

## Direct stability search

| Note | Contents |
| --- | --- |
| [Next-round plan](next-round-plan.md) | Candidate lemmas and failure tests from the comparison with the original draft. |
| [Exact additions](exact-burst.md) | Replaces the two intermediate bounds in Section 2 by an exact calculation with simultaneous middles. |
| [Direct group construction](direct-groups.md) | Extends the finite expansion to positive half-levels over group bases, finite enrichments and bases satisfying the identity-fibre condition. |
| [Audit of the second round](exact-audit.md) | Independent checks of simultaneous additions and the group and mixed bases. |
| [One middle before products](single-middle-boundary.md) | A concrete failure of the single-middle projection, even at the first fully decorated stage. The simultaneous update remains exact. |
| [Single-middle computation](single-middle-check.md) | [Reproducible checker](check_single_middle.py) for the 14 strict rows and the two weakened counts, 72 and 128. |
| [Research ledger](direct-ledger.md) | Scope, status and remaining questions by route. |
| [Direct proof](direct-proof.md) | Construct the finite expansion from strict lower comparisons, then compute those comparisons at all pure-order levels. |
| [Independent audit](direct-audit.md) | Checks the direct proof and the separate finite constructions and obstruction. |
| [Ordered junctions](direct-blocks.md) | Lower separation suffices for extensions with a locally trivial ideal of exceptional products. |
| [Two exceptional values](direct-blocks-binary.md) | Allows two noncommuting idempotent junction values in an aperiodic monoid. |
| [Finite checks](direct-screen.md) | Finite tests of the binary absorption argument. |
| [Lower-only plateau](direct-plateau.md) | A false simultaneous support persists under arbitrary lower observations, even with `x²=x³`. |
| [Design checkpoint](direct-obstructions.md) | Original three-coordinate design. The plateau proof resolves its remaining observer question. |

## Proofs and effective constructions

| Note | Contents |
| --- | --- |
| [Integrated polynomial closure proof](integrated-polynomial-closure-proof.md) | Earlier complete formulation of the projection argument, including saturation, burst, propagation of `X_e` to `X`, and the hierarchy initializations. |
| [Compact quotient saturation](compact-quotient-saturation.md) | Replaces earlier semantic saturation machinery by finite observations, bounded products of compact sets, and finite Simon forests. |
| [Computable formulation of X](computable-formulation-of-X.md) | Develops computable projections and the burst that preserves an enlargement while allowing different middle records. |
| [Complete one-step propagation proof](positive-level-propagation-complete.md) | Earlier full proof with additional conditions on upper words and the patterned extension. Useful for comparing the scope of the later presentation. |
| [All-level compact feedback proof](all-level-compact-feedback-proof.md) | Pure-order completeness and simultaneous ground `ω`-term witnesses for finite observations. Supplies the positive enumeration used by the scalar-refinement proof. |
| [Compact feedback audit](all-level-compact-feedback-independent-audit.md) | Independent check of the pure-order proof and finite evaluation. |
| [Finite feedback algorithm](all-level-finite-feedback-algorithm.md) | Finite evaluator for the compact feedback proof using recursively presented label tables. |
| [Group-base half levels](group-half-level-compact-feedback.md) | Positive-level extension using inverse-limit group values and a base separation hypothesis. |
| [Group-base audit](group-half-level-independent-audit.md) | Checks the group-value construction and records the weaker identity-separation hypothesis and finite enrichment. |
| [Staged comparison certificates](staged-comparison-certificate-algorithm.md) | Verifier and search, proof of scalar completeness via ground witnesses, and separate results and open claims for constrained presentations. |

## Σ₃ reductions, corrections and examples

| Note | Contents |
| --- | --- |
| [Common-source reduction](sigma3-common-source-reduction.md) | Reduces missing pairs in a reflexive, product-closed graph to an obstruction with idempotent common-source witnesses. |
| [M411 elementary failure](sigma3-elementary-failure411.md) | Certifies the missing pair `(333,365)` for elementary Π₂ sandwiches. |
| [Ordinary terminal counterexamples](sigma3-ordinary-terminal-counterexamples.md) | All-stage exclusions for M3201 and M3078 under the ordinary full-idempotent rule. |
| [M3201 audit](sigma3-3201-ordinary-counterexample-independent-audit.md) | Independent audit of the genuine missing pair and the exclusion invariant. |
| [Rebuild the strict guarded selector](strict-guarded-selector-rebuild.md) | Reconstructs M3201 and lists its missing pairs without printing the monoid. |
| [Three-round selector](sigma3-three-round-selector.md) | M3965 first yields the pair `(167,1925)` in round three. This is a round lower bound. |
| [Rated-partner correction](sigma3-rated-partner-correction.md) | Retaining the whole middle rating repairs the strict connector. This motivates the distinct coded and uncoded rules. |
| [Uncoded correction counterexample](sigma3-uncoded-rated-partner-counterexample777.md) | M777 and its all-stage exclusion of `(72,385)`; the input to the Σ₄ decoder. |
| [M777 audit](sigma3-m777-terminal-audit.md) | Independent check of the pair witnesses and terminal exclusion. |
| [Content-coded correction](sigma3-content-coded-rated-partner-correction.md) | Directed Σ₃ pair algorithm for finite aperiodic inputs using content-coded lower queries. |
| [Content-coded correction audit](sigma3-content-coded-rated-partner-correction-audit.md) | Checks the coding and the use of the prior two-table theorem. |
| [Lower-profile stability obstruction](sigma3-lower-profile-stability-obstruction.md) | The M1250 example excludes stable refinements that record only BΣ₂ tests. |
| [M1250 complete-block separator](sigma3-1250-complete-block-separator.md) | Supplies the explicit Σ₃ separation argument used in the refinement note. |

## Σ₄, binary inputs and the identity `x²=x³`

| Note | Contents |
| --- | --- |
| [Two-table lower fixed point](sigma4-joint-macro-lower-fixed-point.md) | Gives the sound heterogeneous rule, including its exact seed and stopping assumptions. The diagonal-seeded instance has a terminal omission. |
| [M8953 decoder](sigma4-terminal-counterexample-lift.md) | Transfers the M777 omission to Σ₄ and gives a repair for the decoder family. The upstream continuation uses this proof to rule out the raw finite-table candidate. |
| [Identity-two screen](sigma4-index-two-screen.md) | Tests `x²=x³` and computes maximal quotients satisfying it. In particular, the quotient collapses the disputed M8953 pair. |
| [Square-stable rank examples](sigma4-square-stable-rank-counterexamples.md) | Forces arbitrarily deep ground witnesses at fixed levels for monoids satisfying `x²=x³`. |
| [Fixed-alphabet rank and period bounds](sigma4-square-stable-fixed-alphabet.md) | Keeps four letters fixed while forcing ground-source rank and innermost period length to grow. |
| [Binary aperiodic reduction](sigma4-binary-aperiodic-separation.md) | Truncates runs and reduces binary Σ₄ computation to finitely many dot-depth separation queries. |
| [Binary arbitrary-monoid reduction](sigma4-binary-arbitrary-monoid.md) | Extends the reduction to eventual periods in the monogenic actions and describes covering and sandwich tests. |

## Finite-expansion investigations

| Note | Contents |
| --- | --- |
| [Completion of witnessed expansions](polynomial-closure-proof-proposal.md) | The original finite-expansion proposal, its completion theorem, and the obligations for effective propagation. |
| [Canonical enlargement and the source obstruction](finite-expansion-continuation.md) | Sound finite saturation, quotient compatibility, and the comparison needed to recover the source. |
| [Direct finite enrichment](localized-simplification-search.md) | A shorter soundness proof for finite enrichment and the remaining comparison-lifting problem. |
| [Expansion at the second positive level](finite-expansion-second-level.md) | A complete construction using subword paths, with the obstruction to extending the same argument. |
| [Fourth-level expansion test](fourth-level-expansion-test.md) | Explicit fourth-level supports for the block example and the limits of retaining only the source. |
| [Flow and boundary obstructions](flow-boundary-obstructions.md) | Boundary examples that show where a stable expansion needs a lifted comparison. |
| [Fourth-level finite targets](sigma4-finite-target-proof.md) | Computes finite target data subject to the semantic completion theorem. |
| [Fifth-level finite observations](fifth-level-finite-observations.md) | Gives exact finite recurrences and bounds for the arrays used through the fifth level. |
| [Minimal graded expansion](minimal-graded-expansion.md) | Recovers stability by restoring the grade of zero and proves a sharp size bound. |
| [Distance-automaton proposal](Rapport-burst-lift-stabilite.md) | Explains what limitedness decides and the missing implication from sound rounds to bounded cost. |

## Continuation by Charles

| Note | Contents |
| --- | --- |
| [Stable expansions by strict refinement](raffinement-expansions-stables.tex) · [PDF](raffinement-expansions-stables.pdf) | Bounds the number of strict decreases in the projected table and explains which computation remains unbounded. |
| [Obstruction to the raw table](obstruction-stabilite-table-brute.tex) · [PDF](obstruction-stabilite-table-brute.pdf) | Uses M777 and M8953 to rule out diagonal initialization and lower saturation on the alphabet of rows. |
| [Stability by block extension](stabilite-par-extension-de-blocs.tex) · [PDF](stabilite-par-extension-de-blocs.pdf) | Provides the graded block obstruction under `x²=x³`. The [block checker](verifier-blocs.py) verifies its finite constructions. |

The [mixed-corner checker](verify-mixed-corners.py) verifies the finite-band example in the integrated manuscript. The [zero-branching checker](verify-zero-branching.py) uses the same calculations to check the example with two successors at zero. The [upstream archive](_archive/upstream/README.md) holds the manuscript PDFs, draft history, and source snapshots.

## Examples, tools and archive

| Note | Contents |
| --- | --- |
| [Counterexample rules](counterexample-rules.md) | Defines the rules tested and distinguishes false positives, terminal omissions, and round-bound examples. |
| [Counterexample recipes](counterexample-recipes.md) | Gives explicit constructions and certificate links for the early examples. |

The [counter-example database](counter-example-database.html) links each example to its input, rule, and construction. The [algorithm-variant survey](algorithm-variants.html) summarizes the older investigations and their scope. Portable monoid inputs, selected certificates, and replay tools are in this directory so their filenames can be used directly. Run the scripts from the repository root. For example, `python3 proof-search/check_sigma4_terminal_lift.py` checks the decoder geometry, and `python3 proof-search/verifier-blocs.py` checks the finite block constructions. Such checks complement the written proofs of the comparisons and of the omissions.

[_archive/](_archive/) holds superseded drafts, other experiments, detailed audits, dated handoffs, historical PDF builds, and local research checkpoints. Its former subdirectories are preserved where tools read several related files together. The [earlier 15-page manuscript](_archive/main-fix.pdf) and its [typeset comparison](_archive/main-fix-typeset-diff.pdf) are snapshots from before the upstream continuation. The worktree can also contain ignored checkpoints and binaries in [_archive/research-cache/](_archive/research-cache/); a fresh checkout contains the tracked fixtures only. Some historical replays require regenerating local inputs or binaries.

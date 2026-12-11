# Direct stability search

## Counting strict insertions

The [latest proof](insertion-quotient-proof.md) ([PDF](insertion-quotient-proof.pdf)) follows the [six-change version](simplified-quotient-proof.md). See the [independent audit](insertion-quotient-audit.md) for the mathematics. The same four graders and the returning first-year student compared each change. One grader initially lowered the score because the opening had lost the concrete forest argument. Restoring the example in the preview brought all four articulation grades to 10/10. After review we made the suggested scope explicit by adding “along a branch” to that preview.

| Change | Graders | What the student found easier |
| --- | --- | --- |
| A. Derive completeness for stable expansions from (3) | Two improvements, two unchanged | The first and last child explain the triangle immediately. One proof now suffices. |
| B. Examine prefixes in increasing order | Four improvements | Earlier prefixes are already certified. The tail may be the whole sequence. |
| C. Separate all failed labels at once | Four improvements | The same compactness argument explains which fibres one language must exclude. |
| D. Generate one middle at a time | Four improvements | Each generator corresponds to one comparison edge. |
| E. Count strict insertions | Four improvements | A path can start anywhere. Its cost measures the enlargements that need another layer of tests. |
| F. Put the observer in the literal table | Four improvements | The later rewrite steps have no separate observer cases. |
| G. Prove termination on lists of rounds | Four improvements | The student could reconstruct termination without using trace correctness. |
| H. Explain what traces record | Four improvements | An empty trace can represent a witness with a nonunit observer value. |

The [finite check](check_insertion_depth.py) compares the two bounds on all 45 monoids of orders one through four up to isomorphism with equality order. Run it with `python3 -B proof-search/check_insertion_depth.py` from the repository root. It checks the depth calculation only. The proof of the general improvement is in the audit.

## Six simplifications

The [simplified proof](simplified-quotient-proof.md) retains the explicit construction from earlier rows. The [independent mathematical audit](simplified-quotient-audit.md) identifies the two versions by hash. The four previous planners reviewed each change separately and each rated the combined exposition 10/10 on the original draft's scale. The new first-year student reviewer found all six changes helpful. These are judgments about readability, separate from mathematical review.

| Change | Planners' assessment | What the student found easier |
| --- | --- | --- |
| A. One edge per successful strict comparison | Four improvements | A path realizes a whole update by absorption. Exactness of each isolated middle is unnecessary. |
| B. Read the initial letter labels | Three improvements, one unchanged | Rewriting can be understood before learning evaluation. Empty factors explain the extra letter formula. |
| C. Termination | Four improvements | Arbitrary lists let one prepend earlier requests, and the two cases share the same suffix argument. |
| D. Index observations by row depth | Four improvements | Admissibility isolates the witness argument. The forest then uses only finite values. |
| E. Stop at the first strict gap | Four improvements | A shorter prefix and greater minimum depth explain the two inductions. The bound concerns certificate height. |
| F. Prove the opening implication with finite words | Four improvements | The fixed bound at a gap previews what changes when the demand grows. |

An alternative that enumerates quotients after computing the final records was set aside because it would lose the direct construction from earlier rows.

## Why construct a finite quotient?

The [revised manuscript](stable-quotient-proof.md) and [mathematical audit](stable-quotient-audit.md) record this round. All four previous planners agreed on three tests for the next manuscript.

1. Explain immediately after the triangle how the forest implication and common-source correctness give the exact answer. A state can overestimate the support at one of its representatives.
2. Motivate both initial rows before proving pointwise equality. A new demand starts from the available letter labels and must be recovered after every old round takes a closed product hull.
3. Separate the two computations. Testing nonempty traces of the terminal diagonal row at the trivial observer gives the records. The quotient construction uses earlier output rows and produces actual languages that work for every input acceptance set.

For a fixed input morphism $\mu$, a single positive test quotient $q$ gives $q^{-1}(\uparrow q(X))$ for every $\mu$-recognized $X$. Its image under $\mu$ is the least image of a positive superset of $X$. Unary parity at level two shows the difference between minimizing this image and minimizing the language itself. No additional bounded search is needed for this distinction.

## Earlier rounds

See the [integrated round proof](round-expansion-proof.md) and [audit](round-audit.md). In pure order the [shortcut omitting blocks after old rounds](round-boundary.md) works for a level-one request by continuity. It fails in general at every higher request level, even with a single old round. This excludes the shortcut, without asserting that every inserted block or its entire length is necessary on every input. The [binary checker](check_round_boundary.py) closes an upper bound of 48 projected generator rows under products. None of the resulting 82 rows contains a forbidden pair in the six relevant cells. The proof of the positive comparison uses the power identity in the note.

The [next comparison](next-essence.md) isolates one round of additions followed by closed products. The [two identities](round-identities.md) reduce imposing another support to inserting a block of rounds at the start and after each existing round. The [finite evaluator](round-evaluation.md) needs no input procedures for relations. In the termination argument the initial round keeps its side operand and all inserted rounds have level at most the maximum pending level. This permits induction on that level alone.

The [preceding full proof](pointwise-expansion-proof.md) and [manuscript audit](pointwise-expansion-audit.md) bring the results together. The [pointwise theorem](pointwise-hull.md) and [independent audit](pointwise-audit.md) settle both directions in the [latest plan](essence-assessment.md). The demand alone pays for strict growth. Keeping the source in all finite quotients then gives equality at that very source, so one can process a single target and recurse on the number of remaining requests at the highest level. The [expression algorithm](support-compiler.md) uses a separate closure argument for termination.

The [boundary example](trace-boundary.md) rules out recovering level-two supports uniformly for arbitrary sources given by finite projections, even with cuts and a fixed regular target. The obstruction encodes a halting time in an idempotent ideal. Explicit finite generation excludes this reduction. The question about ordinary separation on the generated rows remains open.

The [earlier integrated proof](stable-expansion-proof.md) brings the finite cover, the support calculation and the group case together. See the [final audit](stable-expansion-audit.md) and the [six-element obstruction](mixed-first-step.md) at the first mixed step.

The [original brief](agentic-search-prompt.md) asks for a finite stable expansion before the exact higher table is available. The [direct proof](direct-proof.md) achieves this for the pure-order hierarchy. The distinction between lower procedures and an ordinary separation oracle remains important.

## What the construction returns

Given $j\ge 2$ and a surjection $\mu:A^*\to M$ onto a finite monoid, the pure-order construction returns $\lambda:A^*\twoheadrightarrow N$, $p:N\to M$ with $p\lambda=\mu$, and sets $S_n\subseteq M$. They contain $p(n)$, satisfy $S_nS_m\subseteq S_{nm}$, and obey
$$
S_e\{p(y)\}S_e\subseteq S_e
\quad\text{if } e^2=e \text{ and }(e,y)\text{ is a }\Pi_{j-1}[<]\text{-pair of } N.
$$
For each state $n$ there is a single profinite word of image $p(n)$ having a $\Sigma_j[<]$-upper witness for every image in $S_n$. The forest implication gives the converse readout. A prescribed family $F$ occurs above one source of image $s$ exactly when $F\subseteq S_n$ for some $n$ over $s$. Taking singletons gives directed separation.

The order of computation is the main change from Algorithm 2 of [the integrated manuscript](../src/main-fix.tex). The algorithm chooses lower separators for failed comparisons in intermediate rows, forms a bounded list of marked products and concatenations, and keeps their truth values and those of their quotients. It does not ask whether an entire proposed output support is true. The proof that one language on the list works at each word supplies its common witness.

## The shorter argument

The [latest search plan](ten-point-plan.md) identified two places where the reader had to learn the same idea twice. The resulting proofs use the following order.

1. **Define supports once.** For a relation $R$ and a target $S$, the operation $R\uparrow_i S$ keeps each old record at a word $x$ and adds any set of target images witnessed above that same $x$ at level $i$. When both relations are the input graph these are exactly the supports we want. Using other relations makes the operation available inside the proof.
2. **Compute additions.** The [commutation identity](binary-operation.md#exact-additions) says that keeping extra lower supports before an addition or after it gives the same relation. At an idempotent first word, the entire set of lower images is idempotent, so it can go into the old record. This reduces the addition proof to one calculation with a finite observation. It preserves the same first word even when a lower level occurs more than once.
3. **Use one finite cover lemma twice.** The [lemma](one-forest.md) first gives an exact computation for closed products by retaining any prescribed finite observation. Applied to letters and the empty word, it constructs the final expansion. An enlarged record can cease to match its siblings in a factorization forest. The proof handles this by forming new pieces where a gap strictly enlarges the record. The new pieces lie strictly deeper in the two-sided ideal order, so only boundedly many restarts are possible.
4. **Read the answer.** The output keeps the input image and the truth values of the finite list of polynomial tests. Polynomial insertion proves stability. The original pointwise forest argument gives completeness. For this particular quotient the definition of its test order gives the same implication immediately.

For presentation, the main [operation proof](binary-operation.md) accepts a tuple of targets at one level. Its final reduction to a single target is optional. The reduction needs extra monoid elements to keep the targets separate and does not lower the amount of information required.

## What changed in the preceding round

The [planning note](next-round-plan.md) proposed simplifying the effective part of the proof. The [independent audit](exact-audit.md) checks the two resulting arguments. The [exact addition lemma](exact-burst.md) answers the central question. Suppose an idempotent record has support $F$ with $F^2=F$. At fixed idempotent values of all the additional observations, collect every middle image that passes its separate lower comparison into a set $J$. Those comparisons can use different first words.

Multiply the first words and take the idempotent power. Each of the original words now occurs between two factors carrying the old record. Replacing these factors by their upper witnesses realizes all of $FJF$ as genuine middle images at the one new source. These suffice because
$$
 F\cup F(FJF)F = F\cup FJF.
$$
This is why the procedure can compute exactly the weakened simultaneous additions. It needs neither the two approximating families in the earlier proof nor a separate transfer of the smaller-level demands between endpoints.

The [single-middle example](single-middle-boundary.md) and its [finite check](single-middle-check.md) distinguish the two rules before taking products. In one cell, dropping source idempotence while retaining just one middle gives 128 weakened records. Only 72 are attainable by a genuine one-middle addition. The missing combinations become attainable together at one source by the simultaneous rule. This discrepancy does not survive product closure.

The [group construction](direct-groups.md) keeps a regular language describing the possible group images for each whole tuple of demands. Only the identity matters at an idempotent source. When a comparison fails, the same computation checks a candidate lower separator on all old sources with group image $1$. This avoids deciding arbitrary intersections of projected group images. It also replaces the search through finite covers of excluded cylinders in the earlier negative test.

For a quotienting Boolean algebra of group languages, the only oracle at the base separates the empty word from a regular language. One may also adjoin a supplied finite quotienting lattice. In the more general formulation the base must be effectively enumerable and its order on the group identity fibre must be given by a finite observation. These hypotheses do not follow here from ordinary separation for an arbitrary positive variety.

## Results by route

| Route | Result | Remaining boundary |
| --- | --- | --- |
| General construction | [Section 1](direct-proof.md#1-direct-construction-on-a-fixed-alphabet) builds a finite quotient of polynomial tests. Strict support growth uses up one layer of lower observations. | Requires positive semidecision of (1) on specified intermediate rows. Ordinary separation supplies negative certificates but no general positive procedure is proved. |
| Pure order | [Section 2](direct-proof.md#2-exact-lower-queries-for-pure-order-by-bounding-the-generating-families) supplies those decisions using only procedures through the preceding level. The earlier intermediate bounds agree after closed product generation. The [new proof](exact-burst.md) computes simultaneous additions exactly. | An isolated generator need not be computed exactly. No claim of a practical implementation or of a strict weakening of the general propagation hypothesis. |
| Lower-only observations | [A permanent false support](direct-plateau.md) resolves the [design checkpoint](direct-obstructions.md). Lower-indistinguishable sources with incompatible arms never split. The decreasing finite readout must plateau. | Rules out a restriction on the output quotient. The lower oracle may still construct richer observations. [M1250](sigma3-lower-profile-stability-obstruction.md) separately handles scalar failure at Σ₃. |
| Delimiter extensions | [Locally trivial exceptional products](direct-blocks.md) and [two idempotent exceptions](direct-blocks-binary.md) admit explicit extensions with ordinary lower separation. | At nonidempotent junctions powering can change the source image. Both constructions may lose the identity x²=x³. |

The [independent audit](direct-audit.md) records the proof checks. The [finite screening report](direct-screen.md) covers only the binary absorption calculation for cutoffs 3 through 7. All 1,790 instances meeting its premises passed. No unfinished computation is needed for these results.

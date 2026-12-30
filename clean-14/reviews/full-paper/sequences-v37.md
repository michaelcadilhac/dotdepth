# Replacing topological arguments after v36

[Earlier checks](recheck-v36.md) · [Frozen starting point](../../versions/v36/) · [Scientific derivations](../../science/sequences-v37.md) · [Project convention](../../../AGENTS.md)

## Decisions before writing

The author asked for a first-year TCS reader who has never studied topology. The comparison passage in the [authors' sample](../../../src/main-flawed.tex#L423) starts with eventual constancy in a finite monoid, illustrates it by factorial powers and asks what such a sequence converges to. The revised preliminaries keep this progression. The coordinates are the resulting images, so there is no second construction of the free profinite monoid by equivalence classes of sequences.

The [earlier architectural reconstruction](plan-v33.md) remains applicable. The architect recommended keeping the coordinates, proving a fact on cuts before splitting, and stating the common choice of finite tests in §4.3 where its exact hypotheses become available. This keeps existence of the quotients in attainment separate from the inputs of the recursive computation. The simplifier independently recovered a choice of a single refinement for each of three applications. An alternative would select finitely many classes of different quotients, retaining a center in each. The single refinement suffices because the representative is only required to lie in the original class. The paper need not develop both arguments.

The developmental student identified the old introduction of the discrete topology at v36 line 453 as the first barrier in the preliminary account. The student wanted to see why taking limits twice contributes no additional points, how to find one subsequence for all the coordinates of a witness, and why the class of the prescribed root is special. The factorial example at the start of §4.3 separates solvability at a limit from solvability at the individual terms. The student also identified the potential error of requiring the witness for a finer class to belong to it.

The architect, simplifier and developmental student all preferred **recognizable superset**. It indicates which inclusion guarantees that a real merge is found. The equality of the sets of powers and the upper bound by a finite fiber are separate conditions. “Approximation” alone leaves the direction unspecified and could suggest an adjustable precision as in attainment. The regular language used for separation is the trace of the superset.

## Independent challenge

The scientific author supplied the derivations before implementation. A separate auditor received the claims, hypotheses and definitions without the proposed arguments or earlier assessments. After attempting a proof or counterexample, the auditor compared the reconstruction with the candidates and the relevant passages of v36. These findings concern the proposed arguments. They do not certify the eventual manuscript.

* **Separation and covering.** The distinct intersections of the first finitely many tests give a finite union or a finite cover. Failure at every stage gives word witnesses. A common subsequence for the entire tuple provides all the comparisons at one root. This is a mathematical listing of tests, with no new computational premise.
* **Cuts and comparisons.** Approximate the prescribed factors on longer finite lists. Regular concatenation and stabilization give the cuts along increasing indices. A single subsequence of the finite splitting entries suffices. To make two comparisons at the same cut, intersect all the requirements on each side through stage \(n\) before factoring, then extract the pair.
* **Substitution.** For each approximating word choose a genuine root with matching power. Only the roots have to converge on a subsequence. Neither the number of substituted factors nor their factorizations has to stabilize. Empty factors are allowed.
* **Finite precision.** For a class meeting the specified set, the witness may lie outside the finer class. In the products argument \(v\) lies in \(L\) and is good there. This suffices even for \(r>n\), since \(D_r(v)\subseteq D_r(h)\) holds for all the needed multiplicities. In the forest argument the value of \(v^\omega\) establishes that the class meets the idempotents. The chosen \(h\) need agree only on the original quotient. Every product and its limits satisfy the inclusions at \(h\). No stability of goodness under arbitrary limits is assumed.
* **Exact idempotent count.** Use the particular product of syntactic coordinates from the recording proof. Each syntactic fiber is a finite Boolean combination of quotients of one base language. Simultaneous matching gives surjectivity on words. At count one the product can be empty. An arbitrary recording morphism need not have fibers in the base.

The author requested one writer. The same writer continued from the archived v36 source. The review of the resulting text is separate from the developmental consultations above.

## Auditor's implementation check

The auditor then read the integrated source through §3 and checked §§4–5 after their revision. The auditor confirmed the diagonal extraction, inverse trace formula, product rule even for arbitrary languages, noneffective listings for separation and covering, and both marked and unmarked cut orders. The argument using one subsequence of the reconstructed roots meets the stated requirement. In §4 a single witness works throughout each class, with the correct possible locations in both uses of the product lemma. The exact-count proof covers the empty product. This check concerned internal arguments and did not extend to a new audit of external papers.

The auditor requested three precision changes. State the matching condition for **finite** initial segments, since simultaneous matching of an entire infinite list by a word would exclude \(a^\omega\). Refer to convergence of a sequence of tuples. Specify that the factorial powers stabilize, since ordinary powers can cycle.

All three precision repairs appear in [v37](../../versions/v37/paper.tex) at lines 480–482, 495–512 and 1088. The proof about approximating cuts also identifies the regular concatenation tested at each stage. The revised overview names the available multipliers and gives the finite-test contradiction requested in the [v36 recheck](recheck-v36.md).

## Map of the replacements in the review copy

| Former use in v36 | Argument in [v37](../../versions/v37/paper.pdf) |
| --- | --- |
| Open sets, a basis, separation of points, continuity and general compactness | Preliminaries, pp. 5–6. Coordinates stabilize in finite monoids. Matching the first \(n\) coordinates characterizes closure, proves uniqueness of limits and shows that a second closure adds no points. One diagonal subsequence handles finitely many simultaneous sequences. |
| Closedness of projected sets and images | Preliminaries, p. 6. Lift a convergent sequence, extract a subsequence of the lifts and use preservation and uniqueness of limits. This also handles the product of finitely many sets. In §2.2 extract the child root suppressed in \(R_\rho\). |
| Clopen languages and density | Preliminaries, pp. 6–8, and Example 3.8. A finite recognizer eventually gives the answer at the limit. The closure of a regular language is recognized by the same morphism and accepting subset. Thus every nonempty recognizable set has a word in its trace. The strict-inclusion example uses this implication. |
| Finite subcovers and intersections in separation, covering and comparison | §§1.1–1.2 and 4.3. At finite precision the list of passed tests determines one of finitely many intersections. Choose all witnesses together for each precision and extract the whole tuple. For a prescribed comparison of products, the marked or unmarked product of two intersections forces one cut meeting both lists. |
| Powers and realization images at all ranks | §§1.2–1.3. One subsequence of assignments keeps every vertex image and each fixed rank implication. To approximate an idempotent of the base quotient, take words tending to one preimage and apply the power to their images. |
| Openness of the cut map | §2.2. The regular language \(X_\ell bY_\ell\) forces cuts matching the first \(\ell\) coordinates of both prescribed factors. This suffices both for a limit of splittable pairs and for ordering two cuts on a product. |
| Limits in generation and substitution | §§2.1 and 3.3–3.4. Multiply convergent sequences term by term. Select an unmarked copy and extract its factors jointly. For the final substitution choose a supporting root for each approximating word and pass to a subsequence of these roots. |
| Finite subcovers in attainment | §§4.3–4.4. The new fact about choosing a finite quotient applies to the prescribed root, a set of factors, and the idempotents. The stronger simultaneous selection replaces the former pointwise fact and its two separate covering arguments. Finite unions of bounded products contain all their limits. The factorization forest bounds the number of successive applications. |
| Finite descriptions in uniformity | §5. Syntactic coordinates of base tests have classes described by finitely many two-sided quotients. Simultaneous matching gives surjectivity on words. This particular product proves that the search with an exact idempotent count terminates. |

The paper retains the ordinary language-theoretic notions of polynomial and Boolean closure, and the decision problem of covering by languages. These have their own definitions. The finite-coordinate convention for profinite monoids is sufficient throughout the paper. No result about arbitrary products indexed by uncountable sets is needed.

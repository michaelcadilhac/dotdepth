# The three algorithms

[Author decision](../PROJECT-BRIEF.md#algorithm-presentation) · [working inventory](../inventory.md#three-algorithms-in-the-revision-after-v2) · [scientific comparison](../science/README.md#three-algorithms-and-one-product-construction)

The [v3 PDF](../versions/v3/paper.pdf) has SHA-256 prefix 3c52635419ad and [source manifest](../versions/v3/SHA256SUMS) prefix 4bb370b71f81. It has 50 pages and 22,850 text words plus 227 heading words. It has 571 more text words than v2, including the fixes from the preceding [reading](revision.md). The [source comparison](v2-v3.diff) includes those fixes.

| Prior procedure in v2 | Location in v3 | Computational role |
| --- | --- | --- |
| 1 | Algorithm 1 | Given the original tree and finite morphism, compute all projections. Keep each successful augmented map in full before restricting and projecting. |
| 2 | Lemma 8.3 and Definition 8.5 | Take finite products of regular generators using a single automaton construction. In the ordinary case, comparison selects the entire premise language or none of it. |
| 3 | Algorithm 2 | Decide the reduced ordinary input by reachability. Each inner call returns an automaton and works also on unreduced maps. |
| 4 | Definition 10.2 and Lemma 10.3 | Form the traversal, pull back the map, reduce afresh and apply Algorithm 2. Taking all traversal lengths characterizes realizability. |
| 5 | Definition 10.4 and Lemma 10.5 | Fix the finite set of pairs first. Use Lemma 8.3, with one recursive call on each permitted premise. All comparisons are checked separately. |
| 6 | Definition 10.8 | The checks on every endpoint and the separate input condition are decidable. Use the same finite set throughout, even when empty. |
| 7 | Algorithm 3 | Reject on a failed traversal, accept when one finite set passes both requirements. The existence argument in §12 supplies no input to the algorithm. |

## Mathematics and reconstruction

The continuing scientist [verified v3](../science/README.md#frozen-long-paper-v3). An isolated auditor received only the statement of the product construction, supplied the automaton and proof, then inspected the application and its dependencies. The empty product must be allowed for star. Empty paths and nonempty runs reading the empty word have different roles. The list of generators for a target is independent of the requested final value. Both inductions, the oracle argument order and the ultimate decisions passed the audit. The independent referee reread the 50-page version and accepted it, checking the distinction between fixed and varying bases, the stopping arguments, the syntax issue in A.1 and the links to §13.

One student received the v3 prerequisites and exact extracts of §§8–10 with the principal correctness and stopping proofs removed. The reader sent three accounts before seeing those arguments.

1. For an input mapping the letter to 2 in the additive monoid modulo four, the product image with a trivial second coordinate consists of 0 and 2. The student reduced two identically labelled siblings to one and returned both original coordinates on success.
2. The learner reconstructed the automaton on arbitrary ordinary maps and traced the two calls under the trivial base. In the example with first coordinate 0, leaf 2 and cap eight, an all-zero premise reads the empty word while the singleton comparison reads odd lengths. A negative separation answer permits the transition to the requested map even on the empty word. The reader also worked through a level-two join for a trivial monoid.
3. For a bidirected edge with labels 0 and 2, normalization can add a parent. The reader found successful traversals, failure of the independent input condition for the empty set, then a successful two-pair choice with the two orders of the middle. With a morphism distinguishing the empty word, labels 0 and 1 can instead give a failed first traversal. The reader explained the finite replacement searches and their directions in each case.

The omitted proofs confirmed the accounts without requiring any additional instruction. The independent precision and progression rechecks found no material issue with effectiveness, order of calls or the reuse of Lemma 8.3. The student who read v2 checked the algorithms again in the actual layout, found the procedures directly executable, and requested two overview clarifications about successor powers and what the input condition checks.

## Order of statements and roles of the passages

An architecture reader reconstructed the hierarchy from [v3 statements only](v3-statements.txt) before receiving the proofs. The extract left open the agreement needed on powers, what counts as a target, how merges and comparisons are enumerated, and why replacements are searchable. Each point was settled by the surrounding text. The second reading covered every paragraph and formal environment of the overview and §§8–13. Grouped decisions follow, with source lines in [v3](../versions/v3/).

* Overview 3–81 motivates simultaneous projections. Lines 83–181 explain attachment, splitting and limits. In 183–226 clarify what a successful comparison contributes, the endpoint choices and the input condition.
* Roots 3–88 motivates the extra coordinate and distinguishes the varying case. Lines 90–142 give Algorithm 1 and the reduction, then fix the new domain. Lines 146–233 give the specification, common automaton, products and merge choices. Lines 235–303 separate joining, bounds, diagram, recursive language and witness warning. Lines 307–408 prove both decreases. Lines 412–579 prove the two guarantees and the common-root argument.
* Ordinary 3–48 gives the decision and its use for all projections. Lines 50–93 explain why root values can differ, give the half-level application and motivate bidirected edges. Keep the decision with its application and connect it to Definition 8.5. Moving it earlier would separate it from the application and the reduced-input theorem. The short repetition of the tests lets the reader run it independently.
* Arbitrary 3–123 gives the two searches, convention, maps, traversal definition, diagram and proof now in order. Lines 127–194 explain the failure of direct resetting, define the pairs and least family, then prove the computation. Lines 198–271 derive the comparison for each endpoint, justify two copies and bound replacements. Lines 275–330 define the two conditions and give the stopping rule. Keep the effective searches apart from the existential arguments below.
* Soundness 3–247 establishes the stronger assertion on ordinary maps without a multiplicity bound, the two induced maps, rank decrease and induction, then returns to the input. Replacement 3–221 handles conditions, common replacements and the finite list. Lines 225–316 prove the comparisons, existence of a sufficient set and termination. Applications 3–186 gives the star tests, logic, Place's trees, other bases and exact uniformity. Keep these proof roles in place.

## Full sequential reading of v3

A new isolated student read pp. 1–50 in order, including the references and both parts of Appendix A. The reader sent the ordinary account before §8.4 and the general account before §11. In the parity calculation the ordinary decision includes an empty word for a nonunit map because the premise language contains the empty word. For a bidirected block with two ones and root zero, the empty set of merges passes the pair checks but fails the input condition. An all-zero premise with middle (1,1) makes both endpoint checks and the input condition succeed. The proofs confirmed both reconstructions. The reader distinguished the two premise realizations and the roles of the finite family in the proof and of the enumeration in the algorithm.

Three clarifications were requested before acceptance. In the overview, a path of levels j,k,j can prevent the endpoint interpretation until normalization is stipulated. The overview also has to say what the separate input condition requires. For closure, the approximants chosen in a set of profinite words need not themselves be finite words. The final use of splitting on the component at b needs a short reminder of the deletion that defines this component.

## Reading and editing v4

The [local repairs](v3-v4.diff) were checked against the [v4 PDF](../versions/v4/paper.pdf), hash prefix dc92f9c2498f, and [its inputs](../versions/v4/SHA256SUMS). The complete v3 student reviewed each changed passage in its new context, including the diagrams and the appendix, and found no unresolved barrier. The complete v2 student independently closed the two overview questions and checked the algorithm links. The referee accepted the changes and their dependencies. The [scientist](../science/README.md#frozen-long-paper-v4) checked the mathematical content, including the order of the two exclusions and the use of a single set for acceptance.

The independent language editor read the whole v3 PDF with sources, then checked v4 in context. The two sequence choices, the distinction between an automaton and a witness, the antecedent of a projection, the separation decision and order of induction in Appendix A.1.1 were clarified. The overview now describes the two exclusions by their roles. Their local order in the factorization section is unchanged. The term “polynomials” in the appendix was already clear from the context. The language editor accepted the revised passages.

## Delivery and layout

[Final v5](../paper.pdf) · [source archive](../paper-source.zip) · [diff against v2](v2-v5.diff) · [changes after v3](v3-v4.diff) · [layout alone](v4-v5.diff)

The final manuscript has 51 A4 pages. TeXcount reports 22,959 text words and 227 heading words. The difference from the 50-page v2 includes completion of the earlier overview, syntax and example reviews as well as the common product lemma and self-contained algorithms. The appendix starts on its own page after the references. All three numbered algorithms fit on single pages, respectively 27, 33 and 38.

Four independent typesetters visually inspected the v4 PDF in ranges 1–13, 14–26, 27–39 and 40–51, with neighboring pages at the joins. They checked the title page, diagrams, table, references and appendix. The v5 revision changes only line and display layout. Both cases of the cost function now fit on page 29. Short expressions on pp. 3, 7, 41 and 50 stay with the words that introduce them. Comparison of all 51 pages rendered at 1,210 pixels in height showed changes on precisely pp. 3, 7, 29–31, 41 and 50. The original typesetters rechecked these pages and their neighbors. All ranges passed.

The student who read v3 completely rechecked the five layout edits and all seven affected pages following the v4 review. The final verdict is acceptable for the agreed reader. This is a complete sequential reading followed by focused checks.

The named builder ran `make -B` with all 18 inputs matching the [manifest](../versions/v5/SHA256SUMS) before and after compilation. No final TeX errors, warnings, bad boxes, missing citations or unresolved references were reported. TeXcount itself issues two Perl precedence notices. The typesetters verified the standard sans-serif slanted fallback on list labels visually. There are 102 distinct source labels, 265 reference uses and 26 citations using all fourteen bibliography entries. All 306 internal link annotations resolve. The four ORCID URLs and PDF metadata were checked. A separate clean build from the archive reproduced the same page count and the same extracted text including line and page breaks (`pdftotext -layout`). The mathematical source and original author sample retain their original checksums.

| File | SHA-256 |
| --- | --- |
| v5 source manifest | `ddb4b90d082539f22f11c5402ded98fa1482f9ca9182d376d43ef202a17838d9` |
| paper.pdf | `77bcca843c84911878e771165afc6ea3ce2ddada51764855a612dd94e91a8605` |
| paper-source.zip | `e1ee15bf3f9af4c395192c9bc9bfa6739244e3e5c7a22342a013437aaa44788a` |

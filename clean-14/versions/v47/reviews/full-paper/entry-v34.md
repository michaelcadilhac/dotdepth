# First readings and changes through v34

[Working plan](plan-v33.md) · [v33 source](../../versions/v33/paper.tex) · [v33 PDF](../../versions/v33/paper.pdf) · [v34 source](../../versions/v34/paper.tex) · [v34 PDF](../../versions/v34/paper.pdf)

The writer integrated the puzzle, abstract, limit example, shorter overview and independent body in v33 (cc895f1e). A developmental student read an early extract starting at Preliminaries through the rank comparison, then read the introduction without the abstract. The extract preceded the v33 freeze. This reading assessed entry into the paper and supplied no whole-paper verdict.

| First issue in the extract | Response through v34 |
| --- | --- |
| A monoid appears before it is introduced. Two compactness arguments use an unproved equivalence with sequential compactness. | The subset product convention follows the monoid definition. Open covers now prove the claims about closed subsets, continuous images and compact subsets of Hausdorff spaces. |
| After reducing to pairs, why does an idempotent root matter? | §1.2 shows multiplication keeping the first word fixed. The example supplies all the languages and the context argument. The distinction between preserving an image and preserving a root merits a reminder. |
| The threshold and quantifiers in the introduction, as well as group recognition, could leave a reader unsure which choices are shared. | The introduction fixes the two words before the test, specifies stabilization separately for each language and explains group recognition. |
| Reversing an edge cannot increase the size of a tree. The initial test and change of middle are unclear. | The overview now joins two trees by a new edge at the lower level. The remaining precision questions go to the whole-paper review. |
| The decision algorithm was under the heading for regular substitution. | §3.5 now brings together the proof of the common-witness theorem and four steps of the algorithm. |

The large outer square brackets of the two displayed sentences in v33 produced control characters in extracted PDF text. Standard brackets restored text extraction.

The first complete review copy v34 (source 0731413e, PDF e14384f0) has 28 pages, 48 labels and 42 proof environments. The abstract contains 160 whitespace-delimited source fields. Finite idempotent index is still named without explanation here. Both test builds succeeded, one from the introduction and one from Preliminaries.

## V34 readings

* **Scientific author.** [Full review and scope qualifications](../../science/paper-v33.md#scientific-reading-of-the-first-full-review-copy). The proof is preserved. Clarify the status of the two flanks and the generated middle, the weaker comparison, the scope of the power condition, and paths ending in constants.
* **Independent student.** The abstract conveys the logical application. Its general statement uses finite idempotent index and hierarchy levels without giving either a meaning. The reading was interrupted twice before completion. Only that first objection is retained. This partial reading cannot establish acceptance.
* **Adversarial reviewer.** Read all 2,721 lines and examined 28 rendered pages. The reviewer found no gap in the internal argument, checking the minimal bad tree and erasure of levels, the fixed premise in the two comparisons, the order of the noncommutative product calculation, simultaneous equations with class-wide exclusions, limits and uniformity. External results were treated as stated. The reviewer requested a focused revision before acceptance.

The reviewer independently flagged the undefined abstract hypothesis and rejected the assertion on p. 3 that knowing the whole root is necessary in every case. Over the trivial unary base, the limits of the even and odd factorial sequences are distinct, yet pass the same first-half-level tests since they meet every finite length threshold. They have the same set of allowed children. The motivating example shows that an input morphism can lose information about the common witness. Keeping the root is the choice made here.

Further recommendations concerned the types of the three subtree entries, why the number of positions can be bounded, and why a single neighborhood can exclude every unavailable tuple (pp. 3–4). On p. 5 the reviewer suggested replacing the unused metric with the direct sequence argument for continuity. Covering on p. 9 has its own problem, algorithm and proof and could be promoted to a corollary. The rest of the section hierarchy exposes the dependencies well.

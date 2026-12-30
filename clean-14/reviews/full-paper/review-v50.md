# Review of the full paper v50

[PDF](../../versions/v50/paper.pdf) · [Source](../../versions/v50/paper.tex) · [Previous review](review-v49.md) · [Scientific recheck](../../science/voice-v50.md) · [Statements, references and lengths](references-v50.md)

## Scientific and adversarial rechecks

After the complete readings of v49 the scientist and adversarial reviewer independently approved the revised text. Both checked the complete source change, the two passages on logical syntax and their dependencies. The reviewer also inspected all 34 rendered pages for effects of the new page breaks. They found no circularity in the forward reference to the conversion of quantifiers in the proof of Lemma 3.7.

The text distinguishes counting quantifier blocks in prenex form from measuring rank on the formula, explains the empty-word cases and states the actual inclusion of tests used in Lemma 3.7. The two profinite witnesses are explicitly bound. Example 3.3 distinguishes the role of a common idempotent witness in the preceding calculation from the equality of arbitrary images in the example. The other clarifications in §§2, 4 and 5 are listed in the scientific recheck.

## Build

The version built with latexmk using the same preamble as v48. The PDF has 34 pages. All 67 labels, 252 reference uses and 21 citations to 13 entries resolve. All 34 printed contents entries fit on the first page after the abstract and lead to the intended headings. All 40 bookmarks match. Separate builds without the abstract and with the body beginning at Preliminaries succeeded. The wording checks cover source, extracted PDF text, contents, bookmarks and metadata. All 183 files in the v48 archive match the baseline checksums.

## Independent reading of the full manuscript

A new student began on p. 1 of the fixed v50 paper with only the reading brief, writing standards, stage criteria and agreed prerequisites. The reader completed the entire printed text through p. 34, including references and Appendix A, and checked examples, transitions, notation across page breaks and the reasoning with finite tests. The verdict was to clarify five passages before acceptance. The reviewer found no further barrier to understanding.

| Location | Difficulty at first encounter | Requested change |
| --- | --- | --- |
| §1.3, p. 6 | After solving the expanded list of equations, “this tuple” could refer to the old tuple alone. The actual transfer is clear only on p. 27. | Say that the tuple with all the new entries passes from \(v\) to \(h\). The [scientist verified the exact inclusion](../../science/voice-v50.md#what-passes-from-one-root-to-another-in-the-overview). |
| §4.2, p. 13 | The notation \(E(P)\) last appeared on p. 10. | Recall the idempotents of the quotient \(P\). |
| §4.4, p. 15 | The name of Theorem 4.12 occurs two pages before its statement. | Describe the goal of attaching a subtree. |
| §4.5, p. 17 | The question about \(R_\rho(u)\) precedes the name of the edge and the reminder of the set. | Introduce the new edge and explain which child tuples it permits. |
| §6.3, p. 24 | The induction fixes \(k,S\) while changing the old tree. | Identify the level and the new child subtree as the fixed parameters. |

A focused recheck by the same reader, including any further wording changes and affected page breaks, is appropriate. This is an independent full reading of v50. No part of the student verdict depends on the interrupted attempt on v49.

## Independent language review

A fresh language editor read the entire v50 source and the text of all 34 pages, with the authors’ samples from the [abstract](../../../src/main-flawed.tex#L113), [introduction](../../../src/main-flawed.tex#L143), [preliminaries](../../../src/main-flawed.tex#L285) and [convergence](../../../src/main-flawed.tex#L424). The editor found the voice consistent overall. The opening questions lead to separate mathematical choices. The explanation of a shared premise with a possibly different middle and the distinction between the two suffixes in §5.4 each prevent a concrete misreading.

The first and last paragraphs of the abstract can stand. In the middle paragraph replace the repeated “decidability of separation” with a sentence whose subject is separation by the base or by its polynomial closure. Keep the fixed alphabet and base, finite idempotent index and uniformity in the level explicit.

In §1.3 give the new child a profinite word, name the premise and middle when they first appear, give the level and direction of the new edge, and call \(hqh\) a product. In §4.1 the merge replaces two entries. The positions are where those entries occur. In §5.4 fix the merge and its premise when identifying a root covered by the recursively computed set, since the same output may come from other merges. Specify which language supplies each approximating word. In §6.4 the products along the subsequence have a common number of factors. The subsequence itself is infinite. These are local changes to be rechecked in the revised paper.

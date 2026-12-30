# Paperman XII · Can tree maps wait until §8?

**Yes.** Change the comparison for ordinary trees. A merge then needs two recursive calls, both on whole labelled ordinary trees. This gives one regular language per input and a direct stopping argument. Tree maps first appear when arbitrary trees are tested by ordinary traversals. The price is a second use of the descent and recovery arguments in §8, with new checks.

[Full ordinary proof and its use in §8](ordinary.md) · [Optional corollary](corollary.md) · [Search, selective disclosures, audits and reader reports](routes.md) · [Manuscript reviewed](../premise-middle/final/paperman-xii.tex#L346)

## The change that matters

In the printed recursion a level-one leaf already gives a comparison with one edge. The branch requiring recovery is a singleton. Requesting that entire comparison again would preserve the shape, and constant unit labels can preserve even the labelled input. This defeats a strict decrease for that choice of calls.

For ordinary trees the merge asks for the **whole middle**. Give its root level zero and keep all of its children. At level one this finishes the comparison. For a leaf the new comparison is a singleton. At a higher level join the premise to this reset tree using the same lower-level edge as in the paper. A comparison successful in the induction now supplies exactly the middle and the premise at the required roots.

| Obligation | Printed proof | Direct ordinary proof |
|---|---|---|
| What is computed | $L_n(t)$ and, separately, $r(f)$ | One regular language $L(t)$ |
| What to call per merge | Premise and one comparison for every image vertex, at the preceding depth | Premise and one comparison, directly |
| Termination | Decreasing depth for languages and a rank on maps for the sufficient depth | One induction on the rank of the current ordinary tree |
| What to recover | An ordinary source with projection $t\circ f$ | The entire tree with projection $t$ |
| Ordinary decision after reduction and augmentation | Test at the depth of the identity map | Test $L(t)\ne\varnothing$ |
| General rejection | An empty approximation | An ordinary traversal whose prescribed projection fails the ordinary decision |
| General acceptance | Finite sets of pairs, comparison trees, maps and replacement | Same procedure. The single-branch calculation and descent from the ordinary proof are reused. |

Both algorithms require a root satisfying (1) in every context. Neither identifies the language closure with the exact set of possible roots. The new ordinary recursion preserves the original multiplicity and base assumptions. It makes no claim of improved running time.

## What must remain visible in the general proof

1. **Traversals.** The particular ordinary trees of Lemma 8.1 suffice. Reduce the projected traversal again using the already augmented morphism. Distinct parents in one block can have identical outgoing ordinary subtrees that acquire a common parent at the end of a traversal.
2. **The additional copy.** A source child can land at any reachable vertex $b$ of the merged branch at the same level. A higher subtree can be visited immediately or after a step collapsed at $b$. This is where $C_b$ and the maps into its two copies earn their place. A direct reset of a root incident with a bidirected edge would violate normalization.
3. **The rank.** Paths now belong to the source and costs are read at their images in the target. Duplicating no source child is possible. The premise call still lowers the target cost. The inherited costs and the effect of replacement need to be checked once.
4. **Common roots.** For each affected child there must be a realization of the whole duplicated source. Applying the ordinary single-branch calculation to restrictions of these realizations gives one factor per child. The initial premise root alone must satisfy (1) with the input word.

## Exposition

I would use the direct recursion if the aim is an independently readable ordinary algorithm. Keep the tests and their correctness together in §6. State the calculation that gives a realization at an idempotent root for a single branch. In §8 explicitly show how to apply it to successive restrictions of the whole premise. Keep the rank on ordinary trees in §6 and change only where its costs are read in §8.

For the first use of maps, open §8 with the reason ordinary traversals are informative.

> A realization on a bidirected edge gives an ordinary path of any length by following the edge back and forth. Conversely, along an ordinary $i$-path membership in each language of $\mathcal W_i$ changes at most once. We shall use long paths to recover agreement within a block. A tree map records which vertex supplies the label at each occurrence.

The traversal lemma must still prove the simultaneous statement with all branches attached. If the current construction is retained, use this motivation before Definition 6.1, after stating the ordinary objective. Save the one-edge comparison example until $C_b$ has been defined.

### Space and reader effort

The current §6 contains about 3,175 whitespace-delimited TeX tokens and §8 about 2,712. The ordinary argument in the [research proof](ordinary.md) has about 1,240 Markdown tokens before its §8 discussion. Allow another 470 for the existing reduction and augmentation, then room for transitions and full mathematical environments. Around 710 tokens of map and comparison material in the current §6 would move to §8, where explicit checks for transporting descent and combining branches take about two more paragraphs. These are a source-level budget using different formats. They are **not** a page-count comparison.

A reasonable expectation is a noticeably shorter §6, a longer §8 and little change in the combined length. The case for the change rests on eliminating the second recursion and on using the ordinary decision procedure directly. For a tightly unified expert note there is a genuine counterargument. The existing proof pays for the more general comparisons once and §8 can then cite those results. The independent reviewers split on this choice for the note. Both preferred the direct route for the full paper.

No manuscript, PDF or framework files were changed.


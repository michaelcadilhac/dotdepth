# Paragraph inventory for §6

The links point to the [frozen source](../premise-middle/final/paperman-xii.tex#L346) corresponding to [pp. 6–10](../premise-middle/final/paperman-xii.pdf#page=6). The 26 paragraphs below are delimited by blank lines or environments. Each includes its run-in heading and displays. The closing table addresses the boundaries of formal environments.

## §6.1 · Reduction to one projected realization

| Lines | Role | Recommendation |
|---|---|---|
| [348](../premise-middle/final/paperman-xii.tex#L348) | Reduces enumeration to a decision. | Open the common reduction with this objective. |
| [350](../premise-middle/final/paperman-xii.tex#L350) | Gives the order of normalization, enumeration, reduction and restriction. | Keep with 348 as the procedure. Normalize once, reduce each full map separately and retain successful **full** maps. Cite this reduction in §§7–8. |
| [352](../premise-middle/final/paperman-xii.tex#L352) | Identifies possible roots using Lemma 4.2 and Corollary 4.7. Announces regular approximations. | Keep the equivalence for reduced maps. State next what nonemptiness at finite depth should give. The recursion must also handle unreduced maps. |
| [358](../premise-middle/final/paperman-xii.tex#L358) | Anticipates the converse by traversals. | Move the reason for considering ordinary paths before tree maps. After the definition give pullback and promise the converse for all ordinary sources with a reference to Lemma 8.1. |
| [360](../premise-middle/final/paperman-xii.tex#L360) | Previews the choice of a vertex, reset and level-one test. | Remove the preview. Move the one-edge observation to the comparisons, where it explains why every possible image matters. Give the test once in the update. |
| [362–366](../premise-middle/final/paperman-xii.tex#L362) | Mixes a common witness, duplication, insertion of powers and the hypothesis on the morphism. | Keep only the need to control idempotent insertions with augmentation. Move the common-witness difficulty to the merge argument. Give the product of powers in the proof of Lemma 6.4. |
| [383](../premise-middle/final/paperman-xii.tex#L383) | Defines lifts, changes the morphism, fixes target bounds and defines size. | Keep lifts and the product image with the reduction. Bind the target restrictions at the theorem. Define size with cost. Distinguish the attachment guarantee from the larger bound allowed in premises. |
| [394](../premise-middle/final/paperman-xii.tex#L394) | Deduces the ordinary decision and explains the weaker guarantee on roots. | Keep this consequence. Mark the deferred construction and both proofs explicitly. |

## §6.2 · Combining branches

| Lines | Role | Recommendation |
|---|---|---|
| [397–401](../premise-middle/final/paperman-xii.tex#L397) | Specifies the premise, flanks, middle and merge conclusion. | Give the finite choices as setup. Choose **any** idempotent premise and **any** middle of the indicated types within the bounds. The algorithm enumerates these data without deciding generation. Then fix the map for recovery. |
| [403](../premise-middle/final/paperman-xii.tex#L403) | Defines affected children and constructs the duplicated source and its map. | Keep as one construction before the combining lemma. Retain the reason an ordinary attachment cannot be crossed backwards. Explain why both flanks of every affected branch must be available at each premise root. |
| [405](../premise-middle/final/paperman-xii.tex#L405) | Defines the possible premise roots and proves closure properties. | Define the set for the **whole** duplicated source in the setup. Move products, limits and the two powers to the start of the proof. No separate closure lemma is needed. |

## §6.3 · Comparing a branch with the premise

| Lines | Role | Recommendation |
|---|---|---|
| [434](../premise-middle/final/paperman-xii.tex#L434) | Passes from witnesses for each source child to finitely many targets independent of the source. | Keep. Several children can have the same image. The computation uses the image, recovery treats every occurrence. |
| [436–437](../premise-middle/final/paperman-xii.tex#L436) | Defines the higher part and the part accessible by steps of the same level. | Put the restrictions in the definition of the comparison tree. Keep the convention at the root block. Explain reachability when constructing the branch map. |
| [439](../premise-middle/final/paperman-xii.tex#L439) | Constructs the reset tree with two distinct copies where needed. | Continue the definition. Explain why the copies are distinct. A higher branch can be reached directly or after a collapsed step at the same level. The map back to the original vertices changes the root level. |
| [441](../premise-middle/final/paperman-xii.tex#L441) | Proves the lifting property of the reset construction. | Move the argument into the proof constructing the branch map. Retain the split between higher children and children at the same level. The proof needs a specified effective map. It never appeals to uniqueness. |
| [443–444](../premise-middle/final/paperman-xii.tex#L443) | Defines the two cases of the comparison, moves lower subtrees and removes repetitions. | Complete the comparison definition. Fix orders and survivors from the premise, middle and image vertex alone, as required in §8. Keep the attachment bound for moved trees. |
| [446](../premise-middle/final/paperman-xii.tex#L446) | Proves an equivalence for realizations of the whole comparison target. | Omit the standalone equivalence. Move the reason using agreement at lower levels to the proof about the **source** below. That is the inference actually used. |
| [448–449](../premise-middle/final/paperman-xii.tex#L448) | Constructs the map for each affected child and redirects images of removed copies. | Use in the proof of a branch-map lemma. Specify its source in the statement so the depth recursion has a defined input. Keep every moved source subtree even when its image was redirected. |
| [451](../premise-middle/final/paperman-xii.tex#L451) | Extracts the witnesses needed for combining branches. | Make this the conclusion of that lemma. At higher levels restore the lower branches to the copied premise root by agreement at their levels. At level one the premise witness comes separately from inseparability. |

## §6.4 · The update

| Lines | Role | Recommendation |
|---|---|---|
| [454–458](../premise-middle/final/paperman-xii.tex#L454) | Transfers the generator description of Lemma 5.3 to finite words, sets depth zero and introduces the next depth. | Keep the link to Lemma 5.3. Use a single recursive definition for the base and update. Identify the inputs and the regular language returned. |
| [460–467](../premise-middle/final/paperman-xii.tex#L460) | Specifies the generators, interprets an oracle query and explains why the premise word can vary. | End the definition after the two tests. Explain separately that each comparison admits its own witnesses. At sufficient depth the induction supplies an initial premise root for each admitted word. Lemma 6.4 can start at any such root. |

## §6.5 · Persistence of generated roots

There are no free paragraphs. [480–484](../premise-middle/final/paperman-xii.tex#L480) prove a result also used at [671](../premise-middle/final/paperman-xii.tex#L671). Extract that result, retaining the proof once. Leave [486](../premise-middle/final/paperman-xii.tex#L486) and the induction on depth in the proof of persistence.

## §6.6 · Recovering realizations on ordinary trees

| Lines | Role | Recommendation |
|---|---|---|
| [490–491](../premise-middle/final/paperman-xii.tex#L490) | Gives the recursive procedure for the depth. | Identify it as the second computation of the theorem. Include every finite choice even on failing tests, the duplicated map even with no affected child and the convention giving depth one for an empty list. The recursion does not call a separation oracle. |
| [501](../premise-middle/final/paperman-xii.tex#L501) | Proves well-foundedness of costs. | Move to the proof of termination. It uses the target multiplicity bound, independently of the size of the source. |
| [503–509](../premise-middle/final/paperman-xii.tex#L503) | Motivates and defines the path rank, then proves the list order well-founded. | Put the rank with the cost definition, giving the root rank explicitly. Keep one sentence on duplication and replacement by several smaller terms. Move well-foundedness into the termination proof. |
| [511](../premise-middle/final/paperman-xii.tex#L511) | Proves strict decrease at the merge level for both kinds of recursive call. | First part of the decrease proof. Distinguish the unchanged maximum with lower cost from a strictly smaller maximum. |
| [513](../premise-middle/final/paperman-xii.tex#L513) | Carries the decrease down to the root. | Finish the decrease proof. Below the join level only the root term of each path list changes. The new cost may rise, but the list takes precedence. Conclude termination by finite branching. Cite the decrease in §8. |

## Boundaries within existing environments

- **Definition 6.1, [355](../premise-middle/final/paperman-xii.tex#L355).** Stop after the directed paths. Collapse and the behavior of roots follow from the level convention. State the pullback implication separately, with its one-line proof. Preserve maps on positive roots for §§6.3 and 8.
- **Lemma 6.2, [369–371](../premise-middle/final/paperman-xii.tex#L369).** Keep the fixed-base and varying-base conditions together. Define a lift where the finite choices first occur.
- **Theorem 6.3, [385–392](../premise-middle/final/paperman-xii.tex#L385).** Label its two assertions. Regularity, computability and decrease are proved before persistence. The depth computation and its termination precede recovery. The two existing proof headings account for only the remaining implications.
- **Definition 6.6, [493–499](../premise-middle/final/paperman-xii.tex#L493).** Preserve cost as a separately referable quantity. Replacement in §8 needs costs at vertices, including those of a tree with a positive root. Count **all** the ordinary subtrees at the specified level, including smaller ones.


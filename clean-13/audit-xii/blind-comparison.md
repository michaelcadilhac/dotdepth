# Blind comparison of five expert notes

## Scope and method

Compare mathematical naturalness, conceptual economy, progression, proof economy, algorithmic clarity and suitability for expansion. Two new agents read independently under the installed TCS-writing framework. The student used `tcs_student` in independent comparison mode. The argument reviewer used `tcs_argument` in progression mode. Neither had participated in the earlier readings. There were no substitutions. Both assumed a specialist in algebraic language theory familiar with separation, polynomial closure, finite monoids, Simon's theorem and profinite words via sequences and finite morphisms.

The supplied PDFs were copied with the identifying right headers and metadata removed. Extracted body text matched on every page. A rendering comparison for all five established that visible changes were confined to the right headers. Anonymous sources were available for checking formulas. Each reader read 40 PDF pages in order, inspected the five rendered diagrams and checked selected passages against the corresponding TeX. The argument reviewer resumed in the same isolated context after interrupted connections. The readers received no revision history, other reviews or key. Both rankings and supporting observations were collected before decoding. This comparison assesses the expert notes and prospects for expansion. It does not certify a full paper or independently audit scientific correctness.

## Results

| Reader | Expert note, best first | Basis for expansion, best first |
| --- | --- | --- |
| Student | XII > IX > XI.1 = X > XI.2 | XII > XI.1 = X > XI.2 > IX |
| Argument | IX > XII > X = XI.1 > XI.2 | XII > X > XI.1 > IX > XI.2 |

### Student reading, summarized under the original identifiers

**Expert note:** Willow > Lime > Cedar = Flint > Coral

**Basis for expansion:** Willow > Cedar = Flint > Coral > Lime

The student reconstructed all five proofs. Willow explains both the image of a first arrow and why the next one may stay at the same vertex. It specifies exactly how far a dependency step reaches. The price of stating the spelling argument once is the early appearance of the size bound. The payoff becomes clear at the comparison containing the whole premise. The two implication diagrams and explicit scope of the modified thresholds distinguish the algorithms.

Lime wins on economy for the general theorem alone. One test, one finite-set argument, one soundness induction and one search suffice. The first significant motivation gap is appending the branch at each possible vertex before introducing the maps that explain it. The missing explanation comes two pages later. The simpler ordinary procedure is lost.

Cedar and Flint give genuine independent algorithms for ordinary trees. Cedar makes the failure of the identity map and the negative test explicit. Flint groups soundness with the ordinary application and separates compression. Both revisit the size-bound argument and leave the computational status of the modified thresholds less immediate.

Coral makes composition part of a single rank argument but charges even the ordinary algorithm for replacement. Its diagonal argument adds an obligation. Its explanation of traversals and thresholds would still be useful in a full paper.

The student read all 40 pages in order, inspected each diagram and cross-checked selected TeX passages. No decisive inference was missing for an expert.

### Argument reading, summarized under the original identifiers

**Expert note:** Amber > Dune > Pine = Moss > Reed

**Basis for expansion:** Dune > Pine > Moss > Amber > Reed

Amber achieves the greatest economy for the general theorem in §§4–7. A single finite set passing its own tests suffices for all rounds on a generated input. There is one search, no computed threshold for ordinary inputs, and no change of tests. The cost is the dependence on compression even for half-levels. The purpose of the comparison on p. 5 only becomes evident with maps on p. 7.

Dune gives the strongest first reading. The contextual powers on p. 1 explain the augmentation. Repeated traversals on p. 5 explain empty paths. A remaining pause is the choice of $F\subseteq B$ with $BB=B$ on p. 3, resolved by the common idempotent on p. 4. A single proof with finite or infinite $b$ serves both searches. Counting all successive legal root duplications within one dependency step explains the distance induction. Page 7 distinguishes the thresholds used to prove soundness from the one computed for the ordinary algorithm.

Pine gives particularly useful section breaks for expansion. Moss makes explicit why successive tests already recognize failure. Both locate the extra cost of higher comparisons and repeat a little when restricting to bounded branches. Reed handles composition once but distinguishes two search domains at the outset. Both readers questioned whether the diagonal observation is needed for the decisions as stated. The argument reviewer reconstructed every decisive inference, including termination.

## Assessment after decoding

IX proves a single general decision theorem by a single search. XII retains XI.1’s independent stopping rule for ordinary inputs, so the half-level result is available before compression. The finite rank recursion in XII §4 extracts a computable threshold from the same descent underlying IX §6. That independence is an actual gain in what the ordinary algorithm requires. It makes no claim about running time. The theorem on all trees still uses traversal, replacement and compression.

The proof savings relative to XI.1 are local. The argument for spelling from actual merges works for a bound $b$ on output branches, including $b=\infty$. Root duplications preserve the bound and level-one comparisons stay within it. Higher comparisons may exceed it. Once compression supplies a bounded generated replacement, the same spelling argument applies. Relative to XI.2, direct tests avoid searching replacements and justifying restrictions on their target trees in the ordinary case. The general case then has to extend the dependencies and the soundness induction to all admissible composites.

The order of the map definition, the explanation of the extra copy at a comparison, and the two implication displays improve the reader's access to unchanged mathematical steps. In particular the change from a finite starting set for each number of rounds to one finite set working indefinitely explains why the general procedure needs compression. The shared spelling argument requires the reader to meet $b$ slightly before that need is fully apparent.

For a full paper use XII. For a minimal proof of the unrestricted theorem alone IX remains the reference for economy. Neither reader found a decisive missing step. No further change to the note is indicated by this comparison.

## Reading orders and sources

| Position | Student | Argument |
| --- | --- | --- |
| 1 | Cedar · XI.1 | Dune · XII |
| 2 | Lime · IX | Moss · XI.1 |
| 3 | Flint · X | Reed · XI.2 |
| 4 | Willow · XII | Amber · IX |
| 5 | Coral · XI.2 | Pine · X |

| Note | Source and SHA-256 prefix | PDF and SHA-256 prefix | TeXcount text words |
| --- | --- | --- | ---: |
| IX | [b55438cee5eb](../paperman-ix.tex) | [4aff78721d22](../paperman-ix.pdf) | 4,171 |
| X | [bb9d9e00f083](../paperman-x.tex) | [10ffd8a199a7](../paperman-x.pdf) | 4,549 |
| XI.1 | [f28b5fb5cd03](../audit-xi/unified/baseline/paperman-xi.tex) | [e5fa87b6620d](../audit-xi/unified/baseline/paperman-xi.pdf) | 4,510 |
| XI.2 | [64f8300968ab](../paperman-xi.tex) | [d544564af823](../paperman-xi.pdf) | 4,573 |
| XII | [2ff477099f33](../paperman-xii.tex) | [ef158e1f883a](../paperman-xii.pdf) | 4,609 |

All ten original files were checked against their full hashes after the readings. All five notes occupy eight pages.

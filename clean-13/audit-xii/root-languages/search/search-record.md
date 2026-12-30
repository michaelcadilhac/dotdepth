# Paperman XII, §6. Search record

The installed proof-search skill at revision 32a693f was used on the TeX with SHA-256 9bb218b094696b85abf06bc2d94649999b30676a7277247f3151bc32217b81c7. No manuscript edits.

All ten tcs_searcher instances ran in independent contexts on GPT-6.3 Astra Max. Routes 1, 2 and 6 received §§1–5 and the mathematical interface only. Routes 3, 4 and 5 received the current manuscript. Routes 7–10 received relevant history as well. All ten returned independent first attempts before selective follow-up, some while completing final summaries.

| Route | First attempt | Next disclosure | Conclusion |
|---|---|---|---|
| 1. Direct | Recurse on ordinary trees | Current §§6–8 and language iteration | Simply lowering a target root fails for a collapsed step. Positive walks would require a different map convention. |
| 2. Structure | Root languages and integer path weights | Current §§6–8 and projection of maps under replacement | Allow postcomposition before the first counted move in the auxiliary height. |
| 3. Induction | Structural induction on higher branches and lowest-level children | Integer weights from 2 and possible postcomposition | Found the same need for initial postcomposition and a saturated example. |
| 4. Tree operations | Unique lift and normalization of a lower edge | The ordinary root-only proposal | A collapsed step can require two copies of a higher branch. |
| 5. Necessity | Synchronous language update, bounded fixed point | Single table from 7 and the stopping question | One table suffices. One unchanged entry does not. |
| 6. Alternative | Direct recursion and bounded ordinary unrollings | Current §§6–8 and language iteration | Unrollings detect failure but supply no finite success criterion by themselves. |
| 7. Effectivity | Synchronous bounded tables | Direct recursion indexed by a source map | Bounding targets leaves infinitely many sources. Use the same update for both decisions. |
| 8. Common root | Ideals of premise roots | Stepwise product using left and right flanks | Multiply realizations for one child at a time, with no ideals. |
| 9. Observable root information | Contextual classes and a partial action of base monoids | Regular updates and exact root classes for ordinary trees | Keep the contextual equality for products. The extra action is dispensable. |
| 10. Applications | Source recursion with finite families of regular languages | Single finite table construction | A single update to depth and then to equality also handles §8. |

The four informed routes had background on the previous finite tests and procedures (7 and 10), augmentation and earlier obstructions (8), or both augmentation and the previous tests (9). The retained argument uses unchanged dependencies in §§1–5 and the compression and traversal results of §8.

Two independent tcs_auditor instances on Astra Max saw the statements and isolated dependencies before any proposed derivation. Both attempted the mathematics first. After both reports they checked the same written proof and the actual applications. They validated the rule combining branches, both regular-language constructions, both termination proofs, the finite procedure and both examples. They requested preservation of the general map convention, the higher-branch restriction used in §8 and the uniform bound from compression. A comparison outside the finite table may still have a replacement inside it.

A tcs_precision reader and an initial tcs_student independently diagnosed the manuscript. Both first lost the intended quantification at lines 354–356. The manuscript has an idempotent generating word, a word in a regular language closure and a root realizing the whole duplicated ordinary source. These have distinct obligations. Neither reader reported a mathematical refutation of the intended proof.

Fresh tcs_student and tcs_argument readers (the latter in progression mode) compared the manuscript with the same proposed proof and alternatives in independent contexts. The comparison student's first run disconnected and was resumed with the same instructions and no disclosures. Both comparison readers could reconstruct the stepwise product. Both preferred a single depth-indexed family for all maps with the existing sorted path rank. They independently identified obscurity in the first wording of the level-one oracle question and in using replacements before their purpose was clear. Both returned to the clarification of the oracle, the map convention and the handoff to §8. The final wording makes the quantifier per level-one vertex explicit as they requested. The two readers and precision reader profiles use Astra Extra High, the two proof auditors and ten searchers use Astra Max. No generic profile substitutions.

The two scientific auditors independently checked the revised handoff, comparison construction and argument on the duplicated source. Neither reported a mathematical gap. The recommendation is for a possible revision. No review of a typeset revision was requested or performed.

## Decision

The essential change is replacing the iteration on sets of merge instances by one monotone update on regular languages, with all premises and comparisons taken from the preceding family. The finite components of §4’s merge still have to be enumerated. For a given ordinary map, taking the maximum number of successive calls gives a sufficient depth. In §8 a table of languages replaces the finite set of merge instances. This adds equality checks on regular languages and a proof of stabilization. No runtime improvement is claimed.

A direct recursion indexed by the individual map is worth considering for ordinary trees alone. The map-independent calculation avoids needing separate proofs for the two applications. Keep the integer proof as an alternative. The comparison tree itself retains its size. Resetting the source root has an exact lifting property which explains why one sees a higher branch twice. This is a mathematical explanation of existing data, distinct from removing the merge sets and their dependencies.

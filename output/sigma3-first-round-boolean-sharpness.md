# The Boolean input level for one ordinary round is sharp

The theorem in sigma3-first-graph-boolean-target-types.md gives exact Σ₃ pairs in the first ordinary graph whenever all input fibers are BΣ₃. Replacing the input hypothesis with BΣ₄ fails. The certified M411 caps example has all fibers in BΣ₄, but its first ordinary graph omits the genuine Σ₃ pair (333,365). It is repaired in the second graph.

The following exact sizes use the original generating presentations.

| Monoid | Σ₃ pairs | Σ₄ pairs | Zero z | Nonzero idempotent h with (z,h) a Σ₃-pair |
|---|---:|---:|---:|---:|
| M157 | 549 | 257 | 13 | 91 |
| M211 | 731 | 307 | 23 | 185 |
| M347 | 1,131 | 491 | 28 | 313 |
| M411 | 1,443 | 635 | 23 | 221 |

For level three, M157 and M347 use their direct checked separator proofs. M411 uses the checked ordinary second-stage positive derivations and joint-base graph upper. The projection between the aligned M411 and M211 presentations is onto and preserves the original generators. Thus the set of images of the M411 pairs is exactly the M211 pair set: any pair witness on either presentation uses the very same original alphabet and words.

For level four, reverse the certified level-three relation to obtain all Π₃ premises. Generate the reflexive multiplicative graph D from diagonal and idempotent sandwiches. The verifier checks that each D in the table is already transitive and antisymmetric. It follows from polynomial soundness that D is a lower bound. Conversely D is stable: for (e,a),(e,b) in D and a Π₃ middle r, the graph contains (e,e r e); then multiplication gives (e r e,a r b) using the diagonal at r. Transitivity yields (e,a r b). The ordinary stable-implies-complete forest induction gives the upper bound. This verifies the table without applying a reference saturation-completeness theorem at either of the two new steps.

Each upper set of the finite partial order D has Σ₄-definable preimage: a source inside and a target outside never form a Σ₄-pair, so finite intersections and unions of the individual separators give its full preimage. Its principal upper sets generate the Boolean algebra of all subsets when the order is antisymmetric. All input fibers are therefore BΣ₄. In the other direction the zero/idempotent witnesses yield BΣ₃-equivalent profinite words in the disjoint z- and h-fibers by the absorption lemma. Consequently the least Boolean alternation level recognizing all fibers is exactly 4 for each input.

    python experiments/verify_sigma3_first_round_boolean_sharpness.py

The point counts and witnesses are in sigma3-first-round-boolean-sharpness-verification.json. This sharpness result concerns one ordinary round. It does not assert that two rounds suffice on all BΣ₄ inputs.

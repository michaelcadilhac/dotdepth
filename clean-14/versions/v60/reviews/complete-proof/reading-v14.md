# Independent readings of the first complete proof

[Source, 73e7b97caa52](../../versions/v14/complete.tex) · [PDF, ecd654c33277](../../versions/v14/complete.pdf) · [Build and full hashes](build-v14.md) · [Review index](README.md)

The records below summarize two independent reports. Both readers had fresh contexts with the fixed manuscript and the role and stage instructions. Neither saw the project history, the audit, a proposed correction or the other assessment. The stage assumes a researcher familiar with algebraic language theory who has never seen this proof. Both used the imported results as stated. The [publication checks](sources-v14.md) were separate.

## Independent student

**Acceptable for this audience.** The reader covered the full source and all 15 rendered pages in order. No obstacle required private background or a later passage to supply the purpose of a step. No unresolved notation reminder or change of goal was reported.

| Pages | Reading record |
| --- | --- |
| 1–3 | An ordered pair gives the separation test. The common parent in a realization retains the same word across the branches. With the trivial base, two empty flanks and the letter \(a\) produce \((1,\mu(a))\). Recording by \(\delta\) determines the image of an idempotent power. |
| 4–5 | Deleting a merge removes both flanks and retaining it keeps them consecutive. In \(abc\), cuts \(ab\mid c\) and \(a\mid bc\) put the mark \(b\) on opposite sides. The second rotation accounts for absorption in Lemma 2.5. Example 3.4 explains the single new edge in the attainment statement. |
| 6–8 | A level-two attachment becomes a descent under erasure. Only decrements at level one vanish. With one mark among four copies one of the two interior copies is free of marks. Changing the middle to \(emf\) keeps the same \(p\), which is what substitution needs. Each witness is fixed before varying the contexts. |
| 8–10 | In Example 3.8 the singleton test rules out \(a\) as a root even though the neighborhood contains it. The word \(ah\) works. Lemma 4.2 factors an arbitrary tuple through an idempotent. In a content monoid with \(F=\{\varnothing\}\), the move from \(\varnothing\) to \(\{a\}\) can split into two identity steps around \(\{a\}\). Distinct targets bound the list. |
| 10–12 | At the finite words \(a^{\ell!}\) the child content is forced, whereas at the limit \(a^\omega\) it may include \(b\). This explains the danger in passing to limits. At \(r=n\) the original exclusions hold throughout the class. At \(r>n\) exact induction gives one tuple at \(v\) and (3) transfers it to \(h\). Bounded products of compact sets and finite forest labels complete the proof. |
| 13–15 | One equation gives attainment. The fixed and varying data are distinct. Lifting justifies the exact-count test. The reader checked the group extensions, atomwise tests and the content arguments. In the star formula \(2+\langle 3\rangle\) generates \(\{0\}\cup(2+\langle 2,3\rangle)\), which excludes \(3\). |

The student verdict concerns understanding and the ability to verify the written proof under the stated prerequisites.

## Adversarial reviewer

**Pass on the internal argument.** The reviewer read all 1,472 lines and all 15 pages. No unsupported implication was identified.

- The two possible projections, the two cases for a cut, and the two rotations have the required hypotheses.
- The termination argument preserves the absence of a bad proper subtree when it chooses the next move. It cannot discard an infinite suffix under erasure.
- In the merge comparison the new middle does not change the premise. This permits the order of quantifiers in substitution.
- Attainment uses the semantic graphs alone. The reviewer checked the position bound, both decreases of the exact induction sum, the transfer at the larger multiplicity and compactness at the limit.
- Both examples, empty and singleton cases, the exact-count search, all eight hierarchies, the finite joins and both content arguments were examined.

**Optional clarification at [Corollary 5.4, p. 14](../../versions/v14/complete.tex#L1367-L1381).** The proof uses the ability to finish enumerating the finite Boolean algebra with recognizers. The reviewer understood “effectively given” to include a complete list or equivalent data and suggested making this input convention explicit. The [review index](README.md) records the disposition.

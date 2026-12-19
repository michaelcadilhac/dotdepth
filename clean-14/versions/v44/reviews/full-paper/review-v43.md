# Follow-up on the full-paper reading of v42

[Fixed v43 paper](../../versions/v43/paper.pdf) · [Source](../../versions/v43/paper.tex) · [First readings](review-v42.md) · [Mathematics](../../science/check-v43.md) · [Statement and reference map](references-v43.md)

The same writer clarified the questions raised during the independent readings. The transfer, definitions, algorithm and proof order are unchanged. The opening of the paper, paragraph explaining the equations, a few local references and two examples needed attention. The changes were checked against the full v42 readings under the framework's rule for local corrections.

## Changes

* The abstract specifies which sentences the algorithm seeks, describes the conditions on base tests and explains which test starts dot-depth. The introduction now explains the two further families of languages upon naming them. It still begins independently with the three-letter example.
* The overview distinguishes generating the child on its own from generating it with the given tuple at the parent. It explains why the first equation is \(1p=m\), when an equation must be split, why both outer entries must occur together and why the exclusion of a step to a later target matters. The count of copies and the termination argument are separate. The limit argument explains how to extract a subsequence of child witnesses.
* The body adds short reminders of the levels, alphabet morphism, quotient and merge index. The application of Corollary 4.3 concerns finite idempotent index. The justification of coverage names the first part of the proof of Lemma 5.5. The two context quantifiers in the syntactic congruence appear together. Example 3.3 identifies the two singleton preimages, §5.4 locates the extra power in the base quotient, and Proposition 7.2 chooses a context separately for each competing value. The last paragraph of A.6 specifies continuity and commutation with continuous morphisms.

## Checks and further questions

The scientist and the adversarial reviewer compared the full source changes and checked all 32 pages and affected proofs. Both identified the same missing citation in the revised overview. The construction starts with idempotent premises. To merge from a tuple that might fail to be idempotent at an idempotent root, the overview must invoke Lemma 6.1. Its proof in §6.1 already supplies the justification. The reviewer also observed that the bound counts all possible tuples of images on the child subtree. The two sets used to describe the possible factors need not contain every target.

The student checked the revised first uses, examples, lead-ins and page returns through A.6. The new explanations resolve the v42 issues. The reader requested four additional local reminders. Name the base or first half-level in the overview, in the proof of Lemma 5.5 and in Example 5.6. Recall the two roots at the comparison in §5.2.

The full, introduction-only start and body-only start builds have 32, 31 and 27 pages respectively. The 34 contents entries and all 40 bookmark destinations match the headings. The 41 statement headings, 66 source labels, 237 cross-references, 21 citation uses and 13 bibliography entries pass the checks. All substantive applications of previously numbered results retained their references. The two additions to the overview are still to be checked on the next copy.


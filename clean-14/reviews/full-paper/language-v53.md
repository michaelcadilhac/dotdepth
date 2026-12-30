# Terminology in the v53 review copy

[Source](../../versions/v53/paper.tex) · [PDF](../../versions/v53/paper.pdf) · [v52 archive](../../versions/v52/) · [Authorial convention](../../PROJECT-BRIEF.md#notation-and-diction) · [References and length](references-v53.md)

The authors asked that the paper use the established term or its notation whenever one exists. A fresh TCS-writing language editor read all 3,278 lines and all 33 PDF pages, compared the 61 groups of changes with v52 and inspected the rendered formulas on pp. 3, 5, 9, 12, 25 and 33. The editor used the authors’ [voice sample](../../../src/main-flawed.tex#L144).

## Findings

**The revision of “tests” passes.** Section 1.2 asks whether every language in the class containing \(u\) also contains \(v\). Section 2 distinguishes \(w\in H\) from \(u\in\overline H\) for profinite \(u\). Lemma 3.7 separates satisfaction of a sentence at a vertex from membership in the language it defines. The level, rank bound, direction of implication and simultaneous choice at every vertex are unchanged.

No language is called a “test” and no word “passes” one. Four uses of “test” or “testing” describe algorithmic decisions. The fifth follows the authors’ description of predicates on positions. Keep these uses, “piecewise testable”, and ordinary phrases such as “pass to a subsequence”. The words “permitted”, “generated” and “realized” express distinct conditions. A merge distinguishes its two flanks from the middle.

## Further recommendations

- In §1.3 show how to apply the distinguishing languages chosen for ordinary words to profinite roots by using words with the same transformations on the relevant automata.
- In §3.1 avoid switching between a language satisfying an implication and a pair said to satisfy all the implications. Lemma 3.2 already states the condition on pairs. Keep “level” consistent in the discussion of Place’s trees.
- Use “identity” for the identity of a monoid. A unit can be any invertible element. Keep “unit vector”.
- In §5.3 specify which word factors converge. In §5.4 identify the language chosen for each occurrence in the substitution. Calling it a “contribution” obscures the choice of a singleton or a trace and its premise.
- In Lemma 6.7 the premise and middle belong to the values of two relations at their respective roots. Write these inclusions explicitly. In §6.3 join the list of languages to the subsequent display without an extra dot.
- Use “preimage” consistently in §7.4. Specify the finite target of the morphism in the conclusion. In Appendix A.4 say which terms of the sequence belong to the language.

Both papers have 33 pages. The abstract, numbering, citations and bibliography agree with v52. All 41 numbered statements are referenced. All 34 printed entries on page one link to their headings. The full paper and the two builds omitting the abstract or the entire introduction compiled successfully. The v52 archive passed all 196 checksum comparisons.

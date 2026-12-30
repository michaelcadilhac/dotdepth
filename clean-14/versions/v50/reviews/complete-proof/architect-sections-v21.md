# Should the proof of a theorem have its own section?

The author asked the architect about the placement of proofs. The assessment concerns [the section sequence of v20](../../versions/v20/complete.pdf), which is unchanged in [v21](../../versions/v21/complete.pdf). **Recommendation for consideration only.** No sections or proofs have been moved.

## Judgment

Keep the five sections. Short deductions generally belong immediately after the last result they need. A separate section is useful when a proof develops its own induction or calls for several intermediate lemmas. Here the cost comes chiefly from how many conclusions are pending at once in §3.

- In §1 the short delay from Theorem 1.1 to the one-edge reduction on p. 2 is useful. Theorem 1.4 gives the work of §2 its purpose.
- Sections 2 and 5 already pair statements with their proofs.
- Section 4 earns its place. The common equations, induction on multiplicities and passage to limits are a substantial argument. Proposition 4.4 extends over §§4.3–4.4, but its proof starts immediately and the conclusion is explicitly identified.
- In [§3, p. 5](../../versions/v21/complete.tex#L480-L545) the reader meets Proposition 3.1, the postponed reverse inclusion of Theorem 3.2, Corollary 3.3, the deduction of Theorem 1.4 conditional on Proposition 3.1, and Example 3.4. The second task in the induction first appears on p. 6. On p. 8 the image proposition is marked proved while the same induction still owes the neighborhood lemma. This is logically sound. The reader must remember which parts remain conditional.

## Preferred arrangement

Using current numbers as landmarks, the architect would proceed as follows.

1. Open §3 with the two needs for common witnesses. Identify the tuples generated on input trees and compute the finite image.
2. Give Attainment, Corollary 3.3 and Example 3.4 together.
3. Put Proposition 3.1 beside Lemma 3.5 in §3.1. Keep both statements separately citable. Explain that the recursive calls and determination of the merge outputs serve both conclusions.
4. Present finite generation at the end of §3.3 as the image part of that induction and substitution in §3.4 as its neighborhood part. Close the joint induction explicitly.
5. Keep Example 3.8 beside the construction. End §3 with the short deduction of Theorem 1.4.

The two tasks can call one another on smaller inputs. Completely separate proofs would obscure the shared induction. A lighter option would leave the order intact, announce the joint proof when stating Proposition 3.1 and identify its two conclusions explicitly in §§3.3–3.4.

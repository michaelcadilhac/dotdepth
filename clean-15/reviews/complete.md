# Complete-paper readings

The first full-paper reading used [v1](../versions/v1/paper.pdf), SHA-256 `5a64015d026c569afc6c62666e2a14a4ce313772304de8c610860f9ae028d1e4`, with its own TeX inputs. Readers worked separately. These summaries distinguish verification from the current text, the referee's assessment of the paper and the first-reading exercise.

## Scientific verification

The continuing scientist [checked the entire manuscript](../science/README.md#frozen-long-paper-v1), including examples and all applications. The scientist found no remaining proof problem under Theorem 1.1's hypotheses. The reader suggested citing §7 of Place and Zeitoun's Generic results directly for the definition of the dot-depth base. Theorems 1.12 and 1.13 are references for the logical correspondences.

## Independent referee

The referee read pp. 1–46, the matching sources and references and all three diagrams. The report accepted the paper at the full-paper stage. Originality was judged relative to the cited work. No independent priority search was requested or performed. The assessment does not rely on the withdrawn proof.

* In §§3–5 the simultaneous choice of cut classes, the fixed enlargement followed by increasing precision and the normalization and deletion procedures all check out.
* In §§6–7 splitting holds after arbitrary root deletions. Idempotence of the premise is used before one can remove it. One missing list accounts both for strict growth and for failure after doubling. No circular use of attachment was found.
* In §§8–9 the paths take precedence over the counts in the comparison. Recovery distinguishes the word read from the witness for the test. The cyclic shift accounts for the sufficiency of the augmentation. The example addresses the unreduced case.
* In §§10–12 collapsed edges, retention of moved source branches, use of target costs on source paths and repeated images in the product were checked. The maximal failure argument supports a uniform finite choice. The algorithm requires neither an effective bound nor a generation test.
* In §13 the referee checked the star, the finite-rank quantifiers, the empty word, the use of group covering and the varying-base qualifications.

The referee requested precise citations for the reverse comparison in [Place, Lemma 7](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=3) and the alternate definition of half-levels in [Place and Zeitoun, Proposition 4.4](https://arxiv.org/pdf/1710.04313#page=17), an explicit restriction to paths from the reset root in the overview, and a short explanation of covering in the abstract. These are local exposition suggestions. The coordinator checked both attributions in the cited versions.

## Student reading

The first isolated student session disconnected twice without a report. That attempt contributes no verdict. A new student was given the identical v1 paper, with no review history, explanations, or previous readings. To retain progress through a long document the same student reports successive portions in order.

In the replacement student's reading, interrupted turns were resumed at the reported stopping point with the same materials and no other findings supplied. Part of the reading was made directly from TeX. There is no full layout verdict on v1 from this student.

* Abstract, §§1–2. Covering is first explained after the abstract. Shared witnesses are clear from the two possible first words. The overview needs an account of what an attachment must preserve and what values the branch can take. Clarify also the endpoints tested on paths through a merge.
* §§3–4. The student reconstructed the maximizing cut for all representatives, the common factors and both exclusions. Fixing one precision before raising the other was clear. The overview's assertion of strict growth was checked later against §7.
* §§5–7. Reducing bottom up and restoring in reverse, splitting the merge, relaxing idempotence and obtaining the two exclusions all worked. For an independent start in §3 the hypotheses of Theorem 1.1 should be recalled at Theorem 5.2. The reader recovered the goal of preserving the root word, old map and new map at §6 and both consequences of the missing list in §7. Bring the goal forward to §2.
* The student stopped before §8.4 and sent an account of the ordinary algorithm. They reconstructed the augmentation, normalization and output order, both recursive calls and the orientation of the oracle answer. Over a unary alphabet with the trivial base and an absorbing letter image 0, the all-unit map on a star of eight leaves has no further duplication and reads only the empty word. This remains true at smaller multiplicities, since a zero cannot disappear. A merge on two leaves with middle 0 compares the singleton language of the empty word with the nonempty words. Its transition uses the former and can reach the desired pair (1,0) on the empty word.
* §§8.4–9 confirmed this account. The reader requested a reminder about the contextual comparison of successor powers. In Example 9.2 “At that word” can refer to the idempotent or the odd word. Name the latter in the conclusion about generation of the join.
* Before §11, the student reconstructed both stopping conditions, the separate reductions of traversals, the one-call recursion for a fixed finite set, the comparison at each vertex, the two cases for the oracle and the independent input check using that same set. On a unary alphabet with the same absorbing element, the map with root 1 and a bidirected block of two zeros has all traversals realized by the empty word followed by nonempty words. The empty set of merges fails. The all-unit premise with two copies of the block and middle (0,0) gives the desired map. Each comparison reads a letter while the premise reads the empty word and separation by the trivial base fails. Changing the final zero to a one fails the first traversal. The reader asked to recall the cost before the first use in the definition of replacement.
* The proof in §§11–12 verified the second account. The student read through §13 and all references, requested a final reminder of the condition on the augmenting morphism and found no further proof barrier. Their verdict was **revise for the intended reader**, chiefly the first explanation of attachment, splitting and the endpoints in the overview and covering in the abstract. The reading covered the entire text in order, using TeX during §§3–8. It ended before the author-requested changes from the handoff were incorporated.

The scientist, referee and independent student had all returned their first assessments before any were shared with the writer for revision.

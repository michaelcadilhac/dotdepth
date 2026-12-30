# From clean-11 to clean-12

The starting point is [clean-11 F](../../clean-11/main.tex). [The research note](../../../proof-search/clean11-architecture.md) gives the proof choices and the alternatives. Each patch is relative to the preceding source. [The verification script](verify.py) reconstructs the sources without using the local build directory and compares the entire Algorithm 1 environment with clean-11 at every step.

## A · The greatest tuple

[Source changes](a.patch) · [Hashes](a.sha256)

Theorem 18 enables a single coordinate in the fixed monoid. The old components stay at the very same profinite word. Theorem 19 applies this operation successively to obtain all the greatest sets together. The characterization of realizable tuples follows immediately by induction in Corollary 20. Completeness now follows the strict insertion outputs under deletion and reversal. Lemma 24 still uses finite rows for termination. Theorem 25 and Corollary 26 concern the computations continued through all finite depths.

The proof at limits uses deletion again on finite images. Lemma 7 supplies the same compactness step in the upper bound and in finite approximation. The group extension retains the existing tests, proves how paths give neutral witnesses, then uses the same reversal. Both alternatives that would change the computations in the research note remain outside the paper.

[Science](../reviews/science.md), [James](../reviews/james.md) and [Blondin–Pérez](../reviews/blondin-perez.md) independently examined A. The earlier manuscripts and their reports are unchanged.

## B · Witnesses and stopping

[Source changes](b.patch) · [Hashes](b.sha256)

- §1.3 distinguishes needing a result at some witness from recovering a particular idempotent witness. Lemma 16 justifies the idempotent power. Lemma 10 now carries the full polynomial insertion argument. Example 33 reuses the upper calculation of Example 13.
- §§3–4 distinguish the possible continuation of the lower computation from the run which stops at equality. The proof of Theorem 5 restricts the morphism to its image and takes just one level and one coordinate. The upper proof takes simultaneous choices in a product. The proof of completeness distinguishes an available tuple from a successful insertion, which later supplies a transition reading no letter.
- The right products are written out at their first use in the proof. A page break keeps Algorithm 1 intact and removes stretched spacing on page 15.

The fresh [student](../reviews/student.md) and [Track B reviewer](../reviews/track-b.md) read B independently from the start. The student required changes to first uses and long returns to notation.

## C · The two comparisons

[Source changes](c.patch) · [Hashes](c.sha256)

The abstract explains the use of profinite words immediately. The first idempotent power in the overview is identified as a limit of factorial powers. These address the student's B1–B2. A one-element monoid illustrates the distinction between inclusion of generated sets and recursive comparison with a request at depth two. In §5.3 the possible mismatch between an insertion witness and its finite image is explicit. In §7.1 the generating classes specify a lattice directly, eliminating a one-use operator.

## D · Scope and notation in context

[Source changes](d.patch) · [Hashes](d.sha256)

- Track B's precision points are addressed in Lemma 14, Definition 17 and Theorem 18. Chains project step by step. Disabling an input keeps all other inputs and all supplying families fixed. The greatest set is available with each choice of the other components **occurring** in the original family. We retained the cited height bound so the proof needs no notation for another function.
- B3–B6 concern the return of the tuple morphisms and projections, the families supplying insertions, the recursive preorder and the lower bounds. A reminder precedes Algorithm 1 on its own page. The others occur at the relevant uses in §4.
- B7–B9 concern the omitted coordinate in the forest proof, the projection in the upper bound, and the repeated use of the two bounds for groups. The revised text recalls the old product, the comparison defining the union, the forward and reversed checks, and which reachable tuples supply the lower bound.

## E · Final reminders

[Source changes](e.patch) · [Hashes](e.sha256)

The overview explicitly qualifies the missing output as a strict enlargement. A non-strict insertion could be redundant even over the one-element monoid. The projection in Theorem 19, the source of the inserted tuple in Lemma 23, the greatest tuple in Corollary 26, the letter images in §5.2 and the meaning of \(H_m\) in §5.4 are recalled at their use. These are local edits. The same student checked the affected passages under [the local scope rule](../harness/STUDENT.md).

## F · Page turns in the extension

[Source changes](f.patch) · [Hashes](f.sha256)

The [rendered page review](../reviews/breaks.md) identified two places where the reader had to turn a page to compare formulas. Lemma 36 now repeats the inequality \(h\leq_{\mathcal C}z\) on page 28. Both cases of the insertion test in §7.4 stay together on page 29. The images of pages 1–27 match E exactly. The mathematical content and all tests are unchanged.

## Length and notation

The LIPIcs class, paper size, margins, fonts, algorithm environment, abstract page and contents page are unchanged. The text ends on page 31 and the references on page 32. TeXcount's “Words in text” is a measure of running prose. It counts neither mathematical symbols nor rendered lines.

| Measure | clean-11 F | clean-12 F |
|---|---:|---:|
| PDF pages | 35 | 32 |
| Words in text | 14,062 | 12,670 |
| §4, finite depth | 2,104 | 1,857 |
| §5, greatest set | 2,390 | 1,863 |
| §7, group extension | 2,098 | 1,733 |
| Inline formulas | 2,158 | 1,960 |
| Displayed formulas | 68 | 55 |

The one recurring addition is \(p_n(u)\), the greatest member of \(P_n(u)\) with all inputs enabled. Its coordinates, projections and product now have explicit formulas. This removes the auxiliary construction at a greater depth used for the former Corollary 23. Coordinatewise inclusion compares generated tuples. The recursive preorder \(\sqsubseteq\) compares requests to them. The one-element example in §4.2 explains the distinction. The paper uses ordinary words for downward closure and for the lattice generated in §7.

The notation \(c=(k,i)\) is local to the proof of Theorem 18. The finite approximation proof uses \(T_d^J\) for the inverse image with the selected inputs \(J\) and \(U_d\) for possible witnesses to one insertion. They disappear at the end of that proof. No new family is computed by the algorithm.

Two definitions and all six numbered examples remain. Three additional results are stated separately. Lemma 7 is the compactness step reused in two proofs. Theorem 19 gives the greatest tuple. Corollary 20 relates that tuple to the requests realized at the prescribed profinite word. The row argument in Lemma 24 and the forest argument remain necessary for this route. No effective estimate for the stopping depth is claimed.

# Knuth review of the sixth rendering

No layout blocker. I inspected the 24 distinct page images in
`build/round6/six` for source `d09827459fda1983`. The full edition has
22 pages and the logic edition 19. Their images are byte-identical
on pages 1–6 and 8–18. Page numbers count from the title page.

## Empty word and examples

- Page 1 keeps the finite-union convention, the disjunction with
  \(\forall x\,(x\ne x)\), and the deletion of the final letter from
  \(ba\) to obtain \(b\) together in the right column. The contrast
  with level one closes that paragraph. Page 19 explains why the
  translation must handle empty intervals and recovers the convention
  in the proof of Proposition 44.
- The empty word and letter cases in the proof of Lemma 16 fit in one
  paragraph on page 7. The zero-mark argument and (19) immediately
  precede Lemma 34 on page 15. The lemma and both uses of (19) fit
  in that column.
- Example 2 fits in one column. Example 15 crosses pages 6–7 between
  sentences, with both maximal sets and the failure of their union
  together on page 7. The full cyclic example is now Example 22 on
  page 10. In Example 25, the five words stay on one line before the
  column break. The calculation at \(aab\) and the separator appear
  together in the right column of page 11.

## Proofs and algorithm

- No numbered display crosses a column or page. Proposition 35 starts
  at the foot of page 15. Its identities (20) and (21) stay together
  above their proofs on page 16. Example 39 and its two sequences
  fit in the left column on page 17. The proof of Lemma 41 runs onto
  page 18 and finishes before Section IX.
- On page 18 the proof of Lemma 42 finishes at the top of the right
  column. All 11 numbered lines of Algorithm 1 follow in that column
  above the proof of Theorem 7. The definition of \(n=\max\{0,b-1\}\)
  agrees with the text opposite, including the case \(b=0\). The
  references to (18), (22), (24) and (13) point to the intended
  formulas. The wrapped return step is legible. Corollary 43 is
  complete at the bottom of page 18 and its proof opens page 19.
- Theorem 49 crosses pages 20–21 during the soundness hypothesis.
  The language chosen for each value, its guarantee for every
  syntactic morphism in scope, (27) and the caveat about individual
  words remain together on page 21. The proof of Theorems 46 and 47
  ends with two lines and a proof square on page 22. Example 50 and
  its table fit in the left column. The final question and all 11
  references fit in the right column.
- In the logic edition the proof of Theorem 1 and all 10 references
  fit in the right column on page 19. The citation to Simon on page 7
  is [11] in the full edition and [10] in the shorter one, matching
  the two bibliographies.

## Diagnostics and optional polish

Both logs report three underfull horizontal boxes, two on page 1
(lines 143–154, badness 2310 and 3557) and one on page 10 (lines
1383–1387, badness 1817). Neither log reports an overfull box, a
vertical box warning, missing characters or unresolved references.
Both Biber logs are clear. All fonts are embedded.

On page 1, \(A^*\) occupies the last line of the paragraph by itself
(line 132). A nonbreaking space after “is” could keep the two together.
On page 3 the last sentence of Theorem 6 (line 393) opens the right
column immediately after (6) ends the left. It remains visibly part
of the theorem. Neither detail calls for a change to the argument.

## Final proof check

No layout blocker in `build/round6/proof` (source `d03bbb90`). I inspected
fresh renderings of pages 1–4 and 10, the only pages that changed.
The stored PNG hashes match across editions for all five pages.
On page 1, \(A^*\) now shares a line with the description of the
languages. Example 2 now crosses columns on page 2 after “every factor
of”, with its monoid display near the top of the right column. On page 3
the last sentence of Theorem 6 now follows (6) in the same column.
Lemma 8 and its proof fit together on page 4. Example 22 still fits
in the right column on page 10. All displays and labels are clear.

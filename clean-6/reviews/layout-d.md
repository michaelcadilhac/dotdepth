# Knuth review of revision D

**Pass for both editions.** No material layout issue calls for a new build. Every numbered theorem, definition, lemma and proposition has its full statement on one page. All displayed formulas and their numbers are intact. No section heading stands alone, and no proof ends with a detached proof mark.

I reviewed the frozen PDFs in `build/d/` using their rendered pages and text. Fresh text extraction with `pdftotext -layout` matched both supplied text files byte for byte. I inspected all 32 full pages and the 11 distinct pages in the shorter edition. The remaining 16 PNGs are byte-identical across editions. The supplied build log shows no box, citation or cross-reference warnings. This is a layout review only.

## Optional polish in both editions

- **Pages 15–16, §4.2, source lines 1201–1203.** The first question breaks after “finite”, leaving “image?” across the turn. Try “Why not give each word all the values of words with the same finite image?” The example that answers it already fits on page 16.
- **Pages 23–24, Example 27, lines 1873–1877.** Page 24 begins with “\(Q\).” The definition of \(L_Q\) would read more easily in one piece. Try “Write \(X\) for a level-two round with second argument \(Q\). For the value monoid \(L_Q\) of \(Q\), put \(r=2^{|L_Q|}-1\).” The list and the count \(2r+1\) already stay together. Check the resulting breaks in both editions if the prose changes.

## Page turns checked

- **Opening and preliminaries.** Both contents pages fit and give the correct section starts. Example 2 divides after the monoid and its preimages on page 4. The common subwords and conclusion stay together on page 5. Definition 4 and Theorem 5 share page 6. In the shorter edition §2.2 starts on page 8 and §3 on page 11, each with two lines of text. Equations (5) and (7) close pages 10 and 12 there, each with its introduction. Example 11 fits on page 11 in both.
- **Rounds and proofs.** Definition 14, equations (9)–(11) and Lemma 15 share page 14. Lemma 19 turns after the definition of \(R_i\) on page 16. Theorem 16’s proof spans pages 17–19. Equation (12) opens with its last line of introduction on page 18, and the limits argument has four lines to finish on page 19 before §5. Lemma 20 states the inclusion to prove before the turn to page 20. Theorem 5’s proof fits on page 21. The worked copy of a round, (15) and Proposition 24 with its proof fit on page 22.
- **Computation and logic.** The tests (16) and (17) fit on page 23. Lemma 28 and the proof of Theorem 25 conclude together on page 24. Example 29 fits on page 25. Proposition 30 turns after “use”, with the interval predicate and both relativized quantifiers together on page 26. The proof of Theorem 1 and Remark 31 finish there.
- **Full edition only.** Section 8 starts on page 27. The two-line displays (18), (19) and (21) have clear tags. Both proofs in §8.5 fit on page 30. Example 36 keeps all six maps in the table with their introduction at the foot of page 30. Page 31 begins a new paragraph applying the order to the maps.
- **End matter.** The full text ends with §9 on page 31, followed by references [1]–[9] there and [10]–[12] on page 32. The shorter text ends on page 26 with all eleven references on page 27. Simon’s citation on page 17 matches [12] and [11] respectively. No entry splits. There is no page limit, so the short final reference page needs no compression.

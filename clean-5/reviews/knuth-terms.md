# Knuth layout review of clean-5, build I

**Both editions pass.** I found no page break, display or figure that requires a correction. This review covers typography and pagination only.

## Coverage

The frozen source and PDFs in `build/i/` match the hashes in `records/i.sha256` and the copies at the top of `clean-5/`. All 58 PNGs matched fresh Poppler renders of the two PDFs byte for byte at 1,100 pixels high. I inspected all 37 distinct page images. SHA-256 comparison identified 21 identical pairs on pp. 1, 3–6, 9–16 and 18–25. I checked pp. 2, 7–8, 17 and 26–27 separately in each edition and pp. 28–31 in the full edition.

## Findings

- The abstract, classification and keywords stay together. Both contents pages match the actual headings and page numbers. The shorter introduction shifts part of §2.1 across pp. 7–8, with §2.2 opening p. 9 in both editions. Simon's reference on p. 17 changes from [12] to [11] in the shorter edition, matching its bibliography.
- Example 2 turns from the monoid construction on p. 4 to the subword argument on p. 5 between paragraphs. Definition 4 and Theorem 5 fit together on p. 6. Examples 11, 28 and 30 each fit on one page. Lemmas 12 and 13 stay with their proofs on p. 13, and Definition 14 opens p. 14 with (10) intact.
- The proof of Lemma 19 turns at “Choosing a refinement” on pp. 16–17. The proof of Theorem 16 keeps (12) with the explanation of its length bound before the turn to p. 18. The formula at the foot of p. 18 stays with the opening of §5.1. The proof continuations on pp. 19–20 and 21–22 leave each display intact. Section 7.1 keeps two lines of proof under its heading on p. 24. Proposition 31 continues on p. 26 with its proof marker clear of the following proof.
- The numbers of (1)–(17) in both editions and (18)–(21) in the full edition sit clear of the mathematics. No display crosses a page break. The transition rule closes p. 29 with its hypotheses above it. Example 37 and its six map values fit together on p. 30, with distinct headings and legible leading zeros. There are no separate floating figures.
- The full edition ends on p. 31 with Perspectives and all 12 references. The shorter edition ends its body with Remark 32 on p. 26, followed by all 11 references on p. 27. The brief sets no page limit. All fonts are embedded. The build transcript shows no box warnings or missing characters. I saw no clipping, collisions or detached proof markers.

## Optional polish

The clearest short line is in Lemma 22 on p. 20 of both editions. Only “a,” remains above the first display. A nonbreaking space in `letter~\(a\)` at `main.tex:1588` would keep the noun with the variable. On p. 22, “level” and “round” also break before their indices on either side of (16), at lines 1769 and 1775. These are preferences. I would keep the current pagination if changing the spacing moved a proof or display. I left the manuscript and PDFs unchanged.

## Build J

**Both editions pass.** All 23 changed PNGs matched fresh PDF renders. I inspected the 14 distinct images covering pp. 2, 9–10, 17–23 and 25 in both editions and p. 30 in the full edition. Both contents pages correctly place §5 on p. 18 and §5.1 on p. 19. The new bound and the end of Theorem 16’s proof fit on p. 18. The short lines flagged above are resolved. Proposition 24 ends p. 21 with its complete statement, and its proof opens p. 22. No display or example was split by the changes.

**Build L passes in both editions.** The page 13 PNGs are identical and match fresh PDF renders. Lemma 13’s expanded quantifier and the revised sentence introducing the insertion test each fit on one line. Equations (8) and (9) and the page break remain in place.

**Build M passes in both editions.** All eight changed PNGs matched fresh PDF renders. Pages 14, 18 and 21 are identical across editions. The revised proofs leave room for the opening of §5 on p. 18 and the full statement of Proposition 24 on p. 21. In the full edition, equations (18)–(21) remain clear on pp. 28–29, and the transition rule stays with its introduction.

**Build N passes in both editions.** All four PNGs for pp. 6–7 matched fresh PDF renders. The display in §1.3 stays with its explanation on p. 6. The page turn falls within the factorization forest discussion, and §2.1 keeps at least three lines of text with its heading on p. 7.

**Build O passes on both revised pages of the full edition.** Both PNGs matched fresh PDF renders. The revised scope sentence on p. 28 leaves (18) in place. On p. 31, the final question ends with “lattices?” on a line of its own. Keeping “quotienting lattices” together would be optional polish. All 12 references still fit comfortably.

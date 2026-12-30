# Knuth review of revision F

**Both editions pass.** The revised overview and the shorter edition’s final page read cleanly. No substantive layout defect calls for a change.

I checked both frozen PDFs in `build/f/` against their text extracts and reviewed all changed page images. Pages 1 and 3–5 match the reviewed D images byte for byte. The two editions share 20 identical page images in F. The shorter edition’s first LaTeX run requested a label update. The second completed cleanly. Neither final run reports box or reference warnings. Both contents pages agree with the rendered section starts.

## Reflow

- **Pages 6–8.** The round bound stays with its explanation on page 6. The forest argument turns during the discussion of leaves. Page 7 keeps the two blocks, the replacement and the count of retained factors together, before the next question. The full edition has two lines of related work above §2 on page 8. The shorter edition starts that page with §2.
- **Pages 10–16.** Example 11 now breaks between the failure of products and limits on page 11 and the insertion calculation on page 12. The calculation sits directly above its reuse in §3.1. Definition 14, (9)–(11) and Lemma 15 fit together on page 14. The question about a finite image and its counterexample now both appear on page 16.
- **Pages 17–26.** The introduction to (12) and the display stay together on page 18. Lemma 20 occupies the last line of page 19 after the paragraph motivating it. Its whole proof fits on page 20. Proposition 24 and its proof fit on page 22. Example 27 now fits entirely on page 24. Example 29 fits on page 25. The interval predicate and both relativized quantifiers in Proposition 30 stay together on page 26, which ends with the complete proof of Theorem 1.
- **Short edition, page 27.** Remark 31 fits above a clearly separated References heading. All eleven entries fit comfortably below it. Simon’s citation on page 17 matches [11].
- **Full edition, pages 27–32.** Remark 31 precedes §8. Theorems 33 and 34 share page 28 with (18). Theorem 35 and (19)–(21) fit on page 29. Both proofs in §8.5 fit on page 30. All of Example 36, including its table, fits above §9 on page 31. References [1]–[4] follow there and [5]–[12] occupy page 32. No entry splits.

## Optional polish

In both editions “This completes the induction.” stands alone at the top of page 19 before “Limits.” The bound itself is complete on page 18. If revising that paragraph again, consider ending it with the displayed bound and dropping this sentence (`main.tex`, line 1475). The proof transition is clear as printed.

## Revision G compared with F

**Pass for both editions.** I checked the rendered pages 2, 7 and 13–22 in each edition. Both contents pages correctly place §4 on page 15 and §5.2 on page 20. The revised overview on page 7 reads cleanly. Statements and displays remain intact. On page 19 the induction bound now sits with its closing sentence and the limits argument, resolving the point above. The cyclic group calculation and the complete proof of Proposition 24 still fit on page 22. I found no substantive layout issue introduced by G.

## Revision H, page 5

**Pass for both editions.** The two page images are identical. In §1.2 the phrase “the set \(D(h)\) of images above \(h\)” fits on one line. The paragraph leads directly into (4), with the display and its explanation together on the page.

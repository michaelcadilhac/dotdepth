# Knuth review of draft c

**No layout blocker.** I rendered both PDFs from `build/c` with
`pdftoppm` and inspected all 42 distinct page images against
`main.tex` (SHA-256 prefix `4e2886ad`). Both final TeX runs are
free of box and cross-reference warnings. The contents on page 2
fit in each edition and point to the correct pages.

## Optional line breaks

- **Pages 13–14, line 1002.** Page 14 opens with “edges” alone
  above the two graph rules. Start a paragraph at “For all” to
  keep the variables and the introduction with the display.
- **Pages 10–11, lines 760–765.** The set at the foot of page 10
  is the subject of “is closed” on page 11. It is short enough
  for “For each \(m\in M\), the set \(\{u\mid m\in D(u)\}\) is closed.”
- **Pages 15–16, line 1161.** The proof of Theorem 5 breaks after
  “Now use weakening and”. Keep `and~\Cref{prop:sound}` together.
- **Page 5, line 330, and full edition page 31, line 2431.** The
  last lines read only “\(bab\).” and “\(B\).” respectively. Tie
  each to the preceding word with `~`.

## Other breaks

No numbered display splits. Example 2 breaks between the monoid
and its witnesses on pages 4–5. Examples 13, 18 and 32 each fit
on one page. Theorem 24 ends on page 19 before the explanation
of its last hypothesis. Proposition 28 and its proof fit on page 24.

Algorithm 1 and the proof of Theorem 3 fit on page 28. Example 35
breaks at a paragraph boundary, keeping the separator and its two
forced words together on page 29. The converse in Proposition 37
continues on page 30, followed by the complete proof of Theorem 1
and Remark 38. Only references remain on page 31 of the short edition.

In the full edition, Theorem 42 stays with (25) on page 32. Its
proof continues from page 33 to 34. Example 43 and its table fit
on page 34. Perspectives and all references fit on page 35. There
is no page limit.

## Final version F

**No layout blocker.** I rendered both PDFs in `build/f` and inspected
all 42 distinct pages against the source (TeX SHA-256 prefix
`db444386`). Both contents pages reflect the new pagination.
No display splits across pages or runs into a number or margin.

On page 5, (5) stays with both directions of its justification.
Proposition 10 and its proof fit on page 11, the graph rules and
their introduction on page 14, and the proof of Theorem 5 on page 16.
Theorem 24 breaks between paragraphs on pages 19–20. The recurrence
and (16) stay together. Proposition 28 keeps (19) and (20) together
on page 24, with the proof continuing on page 25.

The page break after the construction on page 28 keeps Algorithm 1,
the proof of Theorem 3 and all of Example 35 on page 29. The displayed
inclusions, separator and two forced words are legible. The proof of
Proposition 37 continues across pages 30–31. The proof of Theorem 1,
including the displayed test for the separator, and Remark 38 fit on
page 31. The short edition ends with references on page 32.

In the full edition Theorem 42 and (26)–(27) stay together on page 33.
Example 43, its table and Perspectives fit on page 35. Page 36 contains
only references. One optional refinement remains on page 5, line 335,
where `or~\(bab\)` would avoid leaving \(bab\) alone on the last line.

## Version G

No layout blocker. I inspected the eight distinct renders of pages
5, 7, 8, 14, 17 and 25 in both editions (`build/g`, TeX `005a6da0`).
Page 5 now keeps “or \(bab\)” together. Lemma 16 and its display,
the product example on page 17 and the explanation of (21) on page 25
remain intact. In the full edition only, “regular languages.” opens
page 8 on its own line. An optional shorter sentence at line 530 is
“We consider only regular languages.”

## Version H

No layout blocker. I checked all 21 distinct changed renders in
`build/h` (TeX `9e452222`), covering pages 2, 7–8, 19–28 and 31
in both editions and 32–33 and 35 in full. The contents reflect
the new section starts. The short line at the top of page 8 in the
full edition is gone. Theorem 24 breaks after its initial condition,
with the recurrence and (16) together on page 20. The revised
construction and both identities of Proposition 28 fit on page 24.
The proof of Theorem 1 and Remark 38 stay together on page 31.
Example 43, its table and Perspectives fit on page 35.

## Version I

No layout blocker. I checked all 11 distinct renders in `build/i`
(TeX `7c2e1430`) for pages 7–8, 27–28 and 31 in both editions
and 32–33 and 35 in full. Section 2.1 keeps its opening lines with
its heading. Lemmas 34 and 39 end pages 27 and 31 respectively,
each with its proof starting on the next page. Both editions keep
the proof of Theorem 1 and Remark 38 together on page 31. Displays
(24)–(27) are intact, and Example 43 fits with its table on page 35.

## Version K

No layout blocker. I inspected the four changed pages in `build/k`
(TeX `c972afa8`). The renders match byte for byte between editions.
Lemma 17 keeps the insertion conditions and their explanation together
on page 15. The proof of Theorem 24 crosses pages 20–21 without
splitting a display. Algorithm 1, the proof of Theorem 3 and Example 35
with its separator all fit on page 29.

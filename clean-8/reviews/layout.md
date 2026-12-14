# Knuth layout review of clean-8 B

Both editions pass for layout. I inspected the 36 distinct page
images from `build/b/png` in order, covering the 31-page full and
27-page logical PDFs. Only pages 2, 7, 23, 26 and 27 differ across
the first 27 pages. The frozen source hash begins `18b0373ca432`.
This review covers presentation and pagination.

Both contents pages match the section starts. Examples 13 and 14
fit together on page 13. The table on page 14 keeps its three rows
with the explanation of the bounds, and the whole algorithm and
termination proof fit on page 15. The proof of Lemma 18 continues
across pages 16–17. Theorem 21 fits at the foot of page 17 and its
proof spans pages 23–24. Display (11) ends page 19 with its setup
intact. Lemma 26 ends page 21 and its proof starts page 22. None of
these breaks splits a formal statement or a formula.

The logical edition ends its body on page 26 and breaks its 11
references between entries 4 and 5. The full edition keeps Example
35 and its table together on page 30, followed by Perspectives. Its
12 references fit on page 31. No clipped displays, detached proof
markers or unresolved cross-references were visible.

Optional polish in both editions would keep a few single words
with their preceding phrases. The abstract ends with “monoids.”
alone (line 100). Before displays, Definition 15 leaves “has” alone
on page 14 (1057) and Lemma 22 leaves “have” alone on page 19
(1460). Theorem 21's proof ends with “theorem.” alone on page 24
(1939–1940). Nonbreaking spaces would keep the phrases together.

## Verification of C

Both editions pass for layout, source hash beginning `c015bc17c722`.
I checked the six distinct renders covering all ten changed pages
against `records/c.patch`. Both versions of page 7 keep the revised
sentence about the two blocks in the paragraph explaining insertion.
The single words on pages 1, 14 and 19 now stay with their phrases.
On page 24 “theorem.” still stands alone with its proof marker.
The optional change `proves~the~theorem.` would keep those words
together. All other page images match B byte for byte.

## Final verification of page 24 in D and E

Page 24 passes in both editions. D removes the isolated final word
in the proof of Theorem 21. E distinguishes the induction on height
from the step for d, keeping the final sentence and proof marker
on one line. The Section 6 heading and opening paragraph still fit.
I checked only page 24 against `records/d.patch` and `records/e.patch`.
The two editions render this page identically in each revision.

## Focused verification of F

All three revised pages pass. On page 23 of each edition, the new
opening of Theorem 21's proof fits in three lines and the displays
remain clear. On page 28 of the full edition, the insertion bound
and its explanation stay directly above (14). I checked these three
renders against `records/f.patch`, source hash beginning `0fa232880e59`.

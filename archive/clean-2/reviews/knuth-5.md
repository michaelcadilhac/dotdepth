# Knuth review of the fifth rendering

No layout blocker. I inspected the 24 distinct rendered page images in
`build/round5/b` for source `04fcf123a2e8e757`. The full edition has
22 pages, the logic edition 19. Pages 1–6 and 8–18 match byte for
byte across editions. Page numbers count from the title page.

## Suggested local change

In Example 25 on page 11, the left column ends with “For \(w=\)”
and the right column starts with the five words. At line 1550,
`For~\({w=\eps,a,b,ab,ba}\)` would keep this short list with its
variable. The calculation at \(aab\) and the separator already read
together in the right column. The isolated \(X\) before Proposition 24
on the same page could be attached to “containing” at line 1505.

## Page and column breaks

- Theorems 4, 6 and 7 each fit in one column. The tag for (2) sits below
  the formula, which stays on one line. Example 2 turns a column on
  page 2 after the monoid display. One line of the “Related work”
  paragraph appears at the foot of page 3 (lines 467–470).
- Example 15 crosses pages 6–7. Its two maximal sets and the failure
  of their union stay together. Example 23 crosses pages 10–11 just
  after the full support at the limit has been calculated. Example 39
  and its two sequences fit in the left column of page 17.
- No numbered equation splits across columns. Lemma 19, Proposition 35
  and Corollary 43 end on pages 8, 15 and 18 respectively. In each
  case the proof begins at the top of the next page. Theorem 47 turns
  a column on page 20. Theorem 49 crosses pages 20–21 within the
  soundness hypothesis. The choice of one language per value, the
  quantifier over syntactic morphisms, (27) and the caveat about the
  words of that language all appear together on page 21.
- Page 18 shows the check (24) opposite Algorithm 1. All 15 lines of
  the algorithm fit above the proof of Theorem 7. The two guards,
  the construction of the family and its morphism, and the wrapped
  return step are legible.
- Example 50 and its table fit on page 22. The final question occupies
  the top of the right column, with the equality defining \(U_F\)
  intact on one line. All 11 references fit beneath it. The shorter
  edition ends with the proof of Theorem 1 and all 10 references in
  the right column on page 19. The citation to Simon on page 7 agrees
  with both lists.

## Build checks

Each log reports three underfull horizontal boxes, two on page 1
(lines 139–150, badness 2310 and 3557) and one on page 10 (lines
1385–1389, badness 1817). The text remains legible. Neither log
reports a vertical box warning, overfull box, missing character or
unresolved reference. Both Biber logs are clear. All fonts are embedded.

## Recheck of pages 11–15

I inspected the five revised pages for source `d34edf31`. On page 11
the five words in Example 25 now sit with their variable on one line.
The paragraph before Proposition 24 no longer ends with an isolated
\(X\). Equations (15)–(21) remain intact. Theorem 31 and its
qualifications fit in one column on page 13, and both identities in
Proposition 35 stay with its statement on page 15. No further layout
change is needed on these pages.

## Release recheck

I inspected pages 17, 18 and 22 for source `4758cdd2`. The revised
question introducing Lemma 41 stays with its statement and proof.
Algorithm 1 and the check (24) remain legible in opposite columns.
Example 50 and its table stay together on page 22, and the final
question fits above all 11 references. No layout blocker remains.

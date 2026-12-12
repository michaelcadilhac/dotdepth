# Knuth review of the fourth rendering

No blocking defect. I inspected all 24 distinct page images in
`build/round4/rc` for source `a0a5f4774fe44909`, counting the title
as page 1. The full paper has 22 pages and the logic edition 19.
Pages 1–6 and 8–18 are identical across editions.

## Statements, examples and algorithm

- Theorems 4, 6 and 7 each fit in a column. Example 2 turns a column
  between paragraphs on page 2. Examples 15, 23, 25, 39 and 50 each
  fit in one column, including the two maximal sets on page 6, the
  separator calculation on page 11 and the table of six maps on page 21.
- Definition 26 (pages 11–12), Lemma 30 (12–13) and Theorem 47
  (19–20) cross pages with at least two lines on each side. Theorem 49
  starts the right column on page 20. The choice of one language per
  value precedes “for every syntactic morphism” immediately above (27).
  The caveat about the words of that language follows in the same column.
- Algorithm 1 fits above the proof of Theorem 7 on page 18. Its input
  and return step wrap clearly. The references to (19), (24) and (14)
  and the branch for positive depth are legible. The level-zero symbols
  in Section IX-B keep their brackets.

## Optional polish

The most useful change is at line 3115. Page 21 ends at \(U_F=\)
and the expression continues on page 22. Grouping the inline equality
would let it travel together. On pages 7–8 the “All words” paragraph
opens with a single line ending in “retain-” (1031–1032). On page 13,
nonbreaking spaces before \(n\) and \(B\) at lines 1890 and 1922
would avoid two single-symbol lines. None obscures a hypothesis.

Both TeX logs record only three underfull horizontal boxes, two on
page 1 at lines 136–147 and one on page 10 at lines 1355–1359.
There are no vertical box warnings, overfull boxes, missing characters
or unresolved references. All fonts are embedded. The final pages
contain all 11 and 10 references respectively, with no entry divided
between columns. The citation to Simon on page 7 matches [11] in
the full edition and [10] in the logic edition.

## Final recheck

I inspected the revised pages 21 and 22 for source `026184b449cf3360`.
Page 21 now ends with the complete question about a separation
procedure. The final paragraph starts on page 22 and keeps the
equality defining \(U_F\) on one line. The monoid size question and
all 11 references fit below it in the same column. The full build
reports two additional underfull horizontal boxes at lines 3114–3123
(badness 1590 and 1661). The slightly wider spaces are readable.
Every other rendered page in both editions matched the earlier
image byte for byte. No further change is needed.

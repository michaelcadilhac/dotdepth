# Knuth review of the ninth print

No layout blocker. I inspected all 26 distinct page images in
`build/round9/print` (TeX SHA-256 prefix `eeabcd7f`). Pages 1–6 and
8–18 are identical in the two editions. Neither build reports an
overfull or underfull box.

The page 1 footnote and all numbered displays are intact. Examples 2,
15 and 25 each fit in one column, including the calculation at \(aab\)
and the separator on page 11. Example 22 spans pages 10–11, with the
two words of equal state and different supports together on page 11.
Example 39 crosses columns on page 17 with both calculations intact.

On page 18, (24) ends the left column and the witness test opens the
right. Algorithm 1 fits above the start of the proof of Theorem 7.
On page 19, the proof of Proposition 44 crosses columns at the
restriction of quantifiers to a factor. The interval formulas and
the entire proof of Theorem 1 fit on the right.

In the full edition, Theorem 49 and (27) stay together on page 21.
On page 22, Example 50 ends the left column with its table and resumes
at the top right. One optional fix at line 3149 would keep “proves”
with “(27).” to avoid a line containing only the reference and proof
square. The last pages (23 in full, 20 in logic only) contain only
references. No entry straddles either page break. There is no page limit.

## Page 22 correction

I checked pages 22–23 of `build/round9/latest/main.pdf` (TeX SHA-256
prefix `ee308226`). “This proves (27).” now fits on the last line with
the proof square. Example 50 keeps its table and two lines of discussion
in the left column. Reference [3] fits on page 22 and [4] begins page 23.
No layout issues remain on either page.

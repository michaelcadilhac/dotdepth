# Knuth review of the eighth release

No layout blocker. I checked all 25 distinct PNGs from both PDFs in
`build/round8/release` (TeX SHA-256 prefix `42aa97df`). Pages 1–6 and
8–18 match byte for byte. Both builds report two underfull lines
(pp. 1 and 10) and no overfull boxes.

The page 1 footnote fits beneath (1) in the right column. All numbered
displays are intact. Example 25, including the calculation at \(aab\)
and the separator, fits in the right column on page 11. Proposition 35
breaks mid-sentence on pages 15–16, with (20) and (21) together above
the proof. Algorithm 1 fits in the right column on page 18.

In both editions the proof of Proposition 44 crosses columns on page 19
at a paragraph break. The proof of Theorem 1 follows in full in the
right column. Only references remain on page 20 of the logic edition.
The full edition ends on page 22, with Example 50 and its table together
on the left and the last paragraph and references on the right. There
is no page limit.

## Print revision

No layout blocker on the three changed pages of either edition in
`build/round8/print` (TeX SHA-256 prefix `6e63b5bb`). I checked both
versions of page 7 and the shared renders of pages 14 and 18.
Example 15 still fits in the left column. On page 14 the revised
paragraph under “Covering the generators” leaves the column break
unchanged. On page 18 all three conditions below (24) fit on one
line, and Algorithm 1 remains intact in the right column.

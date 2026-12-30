# Knuth review of the third rendering

I found no layout blocker. I inspected all 23 distinct page images at
850 by 1100 pixels for the source with SHA-256 prefix `7f98d1fc32ccfdaf`.
The two editions have byte-identical images on pages 1–6 and 8–16.
Page numbers below count from the title page.

## Final rendering

I visually rechecked pages 14 and 17 in both editions after the two
typographic changes in `main.tex` (SHA-256 prefix `782e476eecfcdf6f`).
Every other individual page image matched the earlier rendering byte
for byte. The final source, bibliography and two PDFs in the render
directory match the files in `clean-2` by SHA-256.

- On page 14, line 1943 now keeps “dominates” with the variable
  \(r\) at the end of the proof of Lemma 32. The proof square sits on
  the same line.
- On page 17, line 2451 now keeps the two level-zero symbols whole.
  The line breaks after the second equality sign. The closing bracket
  of `\Sigma_0[<]` used to start the next line. Proposition 44 still fits
  at the bottom of the left column and the proof starts at the top of
  the right column.

## Page and column breaks

- Theorems 4, 6 and 7 each stay in one column. In (2) on page 2,
  the tag sits below the formula. The single source and the quantifiers
  over its upper images remain together and legible. Example 2 continues
  into the right column, where its subword list and conclusion stay
  together. Example 15 on page 6 likewise keeps the two maximal sets
  and the sentence explaining why their union fails in the same column.
- The proof of Lemma 16 continues onto page 7. The marked intervals,
  the two cases for their intervening product and the bound on the
  number of passes remain on that page. Example 23 crosses pages 9–10
  in a sentence about cofinite languages. Its finite and limit witnesses
  are together on page 10. Example 25 crosses columns there, with its
  calculation and separator in the right column.
- Definition 29 crosses pages 11–12 just after (17). The entire
  insertion premise is visible above the break. Theorem 31 on page 12,
  identities (20) and (21) on page 14, Example 39 on page 15 and the
  stopping test (24) on page 16 each fit in one column. Algorithm 1 is
  intact at the top of page 17, between the first paragraph of the
  proof of Theorem 7 and the argument for correctness.
- No body paragraph ends with a lone line at the top of a column or
  page. Some short final lines within columns could be tidied if those
  paragraphs change. The most conspicuous are the last syllable of
  “concatenation” on page 4 (line 508), the downset of 1 on page 11
  (1559) and the letter B on page 13 (1798).
  The square after (13) on page 9 occupies
  a separate line directly below the tag. Its proof is easy to identify.

## Diagnostics and endings

Each log has three underfull horizontal boxes. Two are in “Adding a
block of quantifiers” on page 1 (lines 129–139, badness 2310 and 3557)
and one opens the proof of Theorem 6 on page 9 (1280–1284, badness
1817). The one underfull vertical box occurs on page 3 (badness 7522).
There is visible extra word spacing in the first paragraph, but all
three pages read clearly. Neither log reports an overfull box, missing
character or unresolved reference. Both Biber runs completed without
warnings. All fonts are embedded.

The full version ends on page 20. Example 50 and its table of six
maps stay together, followed by Perspectives and all 11
references. In the shorter edition the proof of Theorem 1 ends on
page 17. Three references follow on that page, and page 18 contains
references 4–10. No entry straddles a page break. Simon is [11] on
page 7 of the full version and [10] in the shorter one, as required
by the respective lists. The spare space on the final page of the
shorter edition needs no adjustment under the project brief.

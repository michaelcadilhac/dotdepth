# Knuth review of G

Pass for layout. I inspected 51 distinct rendered pages in
`build/g/png`, covering all 30 full and 26 logic-only pages. Pages 1
and 3–6 were byte-identical. The source hash begins `03761c6df563`.

Both contents pages agree with the headings and page numbers. The
three trees, edge levels and letter values stay together on page 13.
The statements and displays are intact. The full edition breaks
Example 13 after its calculation and Lemma 27 before its proof. The
short edition breaks Lemma 18 within the proof, Lemma 25 before its
proof and Example 28 after its first product. All resume clearly.
Theorem 21's proof remains legible across pages 22–23 in full and
21–23 in the short edition. The full edition's table and Example 35
fit together on page 29. The body ends on pages 30 and 25 respectively.
All 12 and 11 references are legible, with the shorter bibliography
breaking between entries 7 and 8. There is no page limit.

Two small typographic issues in both editions remain optional polish.
On page 12, Lemma 12 ends with just “F.” on its last line (source
909–910). On page 20, the proof marker after Lemma 25 occupies its own
line (1580–1582). It could share the last display using `\qedhere`.

## Final check of J

Pass for both editions, source hash beginning `4713cca2014b`. I read
all 46 changed PNGs in `build/j/png`, including both contents pages
and every page from 7 onward. Pages 1 and 3–6 match G byte for byte.
The two proof endings flagged above are fixed in both editions.

The contents agree with the new pagination. Section 3.3's three trees
and labels stay together at the top of page 14 in full and the foot of
page 13 in the short edition. Both keep the algorithm on page 14 and
the deletion argument on page 16. Theorem 21's proof runs through
pages 22–24 with its displays intact. The full edition carries the
end of Example 35 onto page 30, keeping its table with the setup on
page 29. No break splits a theorem statement or a formula. Both
bibliographies fit on one page, on page 30 after Perspectives in
full and on page 26 after the short edition's last body page.

## Cumulative check of L against J

Both editions pass for layout, source hash beginning `aefed82a6445`.
I inspected the seven new page images in `build/l/png`. All others
matched an inspected page byte for byte. The revised abstract fits
with its metadata on page 1. Section 1.3 breaks between paragraphs on
pages 6–7, keeping the second reversal and its explanation together.
The full edition is unchanged from page 8 onward.

Both editions now start Section 2 on page 8. Through page 25 their
renders from that point match except for the citation number on
page 22. The shorter contents reflect the new section starts, the
tree diagram stays intact on page 14, and the proof of Theorem 21
runs through pages 22–24 in both editions. Remark 30 now sits above
all 11 references on the short edition's final page, 26. The full
edition still ends on page 30. No new layout issues.

## Verification of M

Pass for both editions, source hash beginning `ca13f9b5f766`. I checked
all three changed renders against L. Page 21 in each edition keeps
Lemma 26 and its proof together. On full page 28 the revised setup
stays with (14), and displays (14)–(16) remain clear. All other
page images match L byte for byte.

## Verification of N

Pass for both editions, source hash beginning `187ece5595af`. I
inspected all seven renders that changed from M. In each edition,
Lemma 23 fits with its proof on page 19, the expanded display opening
Section 5.3 fits on one line on page 20, and the revised introduction
to the three closed sets stays with them on page 22. Full page 28
keeps Theorem 34 and (15) together. Pagination is unchanged.

## Verification of O

Pass for both editions, source hash beginning `8b6791d73dd5`.
Only page 19 changed from N. Both renders are identical. The revised
description of the edge from the root of Y to X fits directly above
(11), with the proof and start of Section 5.2 intact.

## Verification of P

Pass for both editions, source hash beginning `e5c2fc6538cc`.
I checked the five distinct renders covering all eight changed
pages against `records/p.patch`. The abstract fits above the metadata
on page 1. Page 5 identifies F as the input set directly after (4).
The new Section 3.1 heading fits on one line on page 12 and in both
contents pages, which point to page 12. Pagination is unchanged.

## Verification of Q

Pass for both editions, source hash beginning `b50750d6ae92`.
The four changed pages are identical across editions. Lemma 12
and its proof fit on page 12. Remark 20 continues across pages
16–17 with five lines on each side and the bound intact. The
cyclic group example and its calculation stay together on page 20.
No other page changed from P.

# Knuth layout review

## Revision B

I checked the source and both PDFs against [the B hashes](../records/b.sha256). I rendered all 32 pages of the full edition and all 26 of the logical edition with Poppler at 96 dpi. The two sets of images were byte-identical on 22 pages. I read every distinct page, including both versions of pp. 2, 7, 22 and 26, and inspected pp. 14, 19, 27 and 31 of the full edition again at 158 dpi. The last body pages are 31 and 26. This project has no page limit.

### Repairs requested

- **Full edition, pp. 30–31, §7.6, lines 2501–08.** The page ends with “separates” in Example 37. Both preimages and the table are overleaf. Reserve space before the subsection for its heading and the opening sentence so readers can see the comparison together.
- **Both editions, p. 19, §5.1, lines 1472–83.** Lemma 22 splits its sole identity at the equals sign. Try “Every generated family \(P\) satisfies \(P(uv)=P(u)P(v)\) for all profinite words \(u,v\).” In the proof, end the lead-in to the display at “for some \(z\)” to remove the isolated line “have”.

### Optional adjustments

On p. 14, keep \(y=\beta_2(a)\) together in Example 14. On p. 27 of the full edition, (18) has room for the implication and its conclusion on one line. Lemmas 13 and 36 end pp. 12 and 29 with their proofs overleaf. Keep them with the opening proof lines if the revision allows it.

The tables in Examples 14 and 37 are legible and aligned. The remaining page turns leave the displays intact. I found no clipping, collisions, missing glyphs or unresolved references. Both final LaTeX and Biber logs were clear of box and reference warnings. I made no manuscript changes.

## Revision D

**Layout approved for both editions.** I verified [the D hashes](../records/d.sha256), rendered all 58 pages at 96 dpi and inspected all 43 distinct page images. I checked the changes on pp. 14, 19, 27 and 31 again at 158 dpi. The logs show no box or reference warnings.

Section 2 starts on p. 8 in both editions, after the last three lines of related work in the full edition and at the top in the logical edition. The reflow through p. 14 leaves all statements and displays intact. Example 14 keeps its definitions and table together. Lemma 22 now keeps the identity intact and the proof flows directly into the display. Its short final line \(u,v\) is a minor blemish. Equation (18) fits on one line. All of Example 37 now appears under its heading on p. 31. The body still ends on pp. 31 and 26 respectively. No further layout repair is required.

In [revision E](../records/e.sha256), I checked p. 19 of both editions at 145 dpi and confirmed that Lemma 22 keeps the identity on the first line and “for all profinite words \(u,v\)” together on the second, resolving the remaining issue.

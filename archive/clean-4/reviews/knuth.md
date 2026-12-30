# Knuth · Revision C

I read the source and inspected the rendered pages of both editions, including the contents, references and the table in Example 35. The full edition has 29 pages and the logic edition has 25. Their last body pages are 28 and 24, respectively. Sixteen pairs of page images were byte-for-byte identical, so one visual inspection covered each such pair. I inspected each distinct page at the supplied 778 × 1100 resolution.

## Local corrections

* **Both editions, page 5, Definition 4, source line 343.** The last insertion rule ends a line with ∈ and leaves only P(h). at the foot of the page. Group the short conclusion as `\({F[\{\hat\mu(z)\}]\in P(h)}\)`. This lets TeX break before the conclusion.
* **Both editions, page 11, §3.2, line 805.** The line ends with R(u) = and the defining set starts the next line. Group the first definition as `\({R(u)=\{l\mid (u,l)\in R\}}\)`. Leave the second definition free to wrap.

## Optional adjustments if the same breaks survive revision

* **Both editions, pages 21–22, §6.2, lines 1657–1663.** The sentence introducing the two moves ends page 21. Both bullets appear on page 22. Start a paragraph at “From a list” and keep that sentence with the short list if the change leaves natural spacing.
* **Both editions, pages 22–23, Example 28, lines 1740–1760.** The page turns between “Simultaneous insertion” and “gives”. The example is short enough to try a local `samepage` environment, provided the change leaves page 22 evenly spaced.

## Other breaks and diagnostics

Example 2 breaks cleanly between its construction and its argument on pages 4–5. Example 11 and Example 26 each fit on one page. Theorem 16's proof begins with two lines under §4.2 on page 14, then continues with the definition of the finite products and the entire bound on page 15. The two sides of the cut in Lemma 18 stay on page 17. The displays at the foot of pages 19 and 20 each keep their introductions. In the full edition the comparison in (18), the equivalence in (20) and the six-map computation in Example 35 are legible and intact.

I found no clipped text, split displays, detached proof marks or unresolved references. The first logic-only run requested a rerun for changed labels. The final logs for the matching PDFs show no remaining warnings or box diagnostics. The two small line corrections above are the only changes I recommend before checking the revised pages. I made no manuscript changes.

## Reviewed files

SHA-256 digests of the files under `clean-4/build/c` follow.

    0f1afe27157a9d13cbc53c5a3131c1770eff1dc10632449d76b10c8e94679d7d  main.tex
    fadde59f1da4d1cdf47feb7c4e9db0dcfbb006a76c884c085ec5fa2fb75db38c  main.pdf
    2a5f0333ef0435158544e4a704a162cbbbfd5d96ed336c6159415a92ecc51be1  logic-only.pdf

# Knuth · Revision E

**Approved for layout in both editions.** I checked the source changes since C and inspected all 30 pages of the full edition and all 26 of the logic edition. Of the 56 page images, 16 matched their counterpart byte for byte. I viewed all 40 distinct pages at 778 × 1100. The last body pages are 29 and 25, respectively. Both contents pages reflect the new pagination.

All four earlier concerns are resolved in both editions. Definition 4 starts on page 6 and its entire insertion rule fits on one line. The definition of R(u) stays intact on page 12. The sentence introducing the two moves and the list itself share page 22. The whole calculation in Example 28 fits on page 23.

Theorem 16's proof starts with its compact cover and bound together on page 15. The proof of Lemma 18 fits on page 18, and Lemma 24 and its two witness displays fit on page 21. Proposition 29 and its proof share page 24. Remark 30 stays intact on page 25. The full edition keeps the automaton construction and both concluding proofs on page 28, then gives Example 35 and its table together on page 29. The logic edition has a short last body page followed by the complete bibliography.

One minor page turn remains in §2.1, lines 515–518. In the full edition one line of the paragraph about the syntactic morphism carries over to page 8. In the logic edition the run-in heading “Intersecting marked products” and the first clause of its sentence occupy the last line of page 7. Both versions keep the setup for the formula on page 8. I would leave this break as printed.

I saw no clipping, split displays, isolated proof marks or unresolved references. The matching final logs contain no warnings or box diagnostics. I made no manuscript changes.

## Reviewed files for E

SHA-256 digests of the files under `clean-4/build/e` follow.

    6ee0589af35bf730eff1a6bfd2f2ac7e110571db4c66b7a67a43d2013f9a1bc9  main.tex
    31c744aa47be2042bad7d190ce89ab213371a4b9fcd10124e7d41864a10a5fa0  main.pdf
    b0501167b14e4d9d45f3a5363f6218daf5df5329925bd5edb7bc2410e4303610  logic-only.pdf

# Knuth · Revision F

**Approved for layout in both editions.** I checked the patch and inspected pages 13 and 20 in both editions and page 28 in the full edition. Definition 14, the proof of Proposition 22 and the condition t ∈ K remain legible with unchanged page breaks. The other 51 page images match E byte for byte. The build log shows no warnings or box diagnostics. No repairs needed.

SHA-256 prefixes for F are `7601ad5100cc` for the source, `1242575298bd` for the full PDF and `e6512db309f3` for the logic PDF.

# Knuth · Revision G

**Approved for layout on pages 13 and 20 of both editions.** The revised wording in Definition 14 and the proof of Proposition 22 leaves the formulas intact and the page breaks unchanged. No repairs needed. I checked source `a750cef1b2b2`, full PDF `c14238a660dc` and logic PDF `bfef6694eca9` by SHA-256 prefix.

# Knuth · Revision I

**Approved for layout.** I inspected pages 15–17 of both editions and pages 27–28 of the full edition. Theorem 16’s proof ends with two lines and its closing mark on page 17. The revised comparisons in §8.4 remain legible, and each display stays with its introduction. All other page images match G byte for byte. No repairs needed.

SHA-256 prefixes are `9d1205df7495` for the source, `57fc1d6f0b9f` for the full PDF and `11bb0b00f3bb` for the logic PDF.

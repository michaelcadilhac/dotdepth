# Full paper v47 · revision of the proof overview

[PDF](../../versions/v47/paper.pdf) · [Source](../../versions/v47/paper.tex) · [v44 reading](independent-v44.md) · [v45 review](overview-v45.md) · [Scientific analysis](../../science/overview-v45.md) · [Final scientific check](../../science/overview-v47.md)

## Findings and repairs

1. The author considers “languages recognized by finite groups” established vocabulary. The abstract is byte-for-byte unchanged. Section 1.1 explains the product of the letter images and the accepting subset.
2. [Page 5](../../versions/v47/paper.pdf#page=5) explains which agreement on powers suffices at level one. Appending the original merge root accounts for the extra copy. The reader learns what the regular tests must preserve and why either separation procedure suffices to recover the output from the same premise. The middle may change.
3. [Pages 5–6](../../versions/v47/paper.pdf#page=6) introduce the prefix before the equation, explain how a simultaneous solution transfers to the prescribed root, and identify the sets available at the two ends and in the interior of a block. In [v46](../../versions/v46/paper.tex#L472) the writer added the individual solvability of each equation and explained why the exclusion is needed to bound the number of copies. Only pp. 6 and 7 changed in the rendered text from v45.
4. On [p. 2](../../versions/v47/paper.pdf#page=2) and [p. 7](../../versions/v47/paper.pdf#page=7), Perrin and Pin receive credit for the correspondence. The cited formulation appears in [Place and Zeitoun, Theorem 13](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=6). The second citation retains §7.1 for the logical conventions.
5. The notation \(\pi\) on [p. 17](../../versions/v47/paper.pdf#page=17) now returns with the reminder “base image”. The next paragraph refers to the finite \(\mu\)-image. This was the only change from v46, and only p. 17 changed in the rendered text.

## Reading and scope

**The same independent student found v47 acceptable for the agreed first-year doctoral reader.** No reading objection remains. The student read all 32 pages of the frozen v44 paper in isolation, including the examples, references and appendix. On v45 the student rechecked the changed passages, attribution, dependent arguments, examples and returns of notation through p. 33. The reader then checked pp. 5–8 of v46, including the break in the preliminaries, and pp. 16–18 of v47, including Lemma 5.2 and the transition to the two recursive comparisons. The student used only the reading briefs and fixed manuscripts with the author's vocabulary guidance. The verdict combines the initial full reading with these focused checks.

The scientist verified the explanations against the proofs, approved the revised split and confirmed the meaning of the reminder in §5.1. The rechecks concerned exposition and its mathematical dependencies. They did not include a new full adversarial review or an audit of unrelated sources.

## Preservation and build

- The [v44 archive](../../versions/v44/) retained all 177 previously hashed files. The [v45](../../versions/v45/) and [v46](../../versions/v46/) source and PDF pairs are preserved.
- Under the same formatting the paper grew from 32 to 33 pages. The abstract, headings, all 41 numbered statements, proofs, examples and bibliography are unchanged. The new label on §1.1 supports a reference to the finite set of base tests. Outside the overview and the attributions, only the two words in §5.1 were added.
- The latexmk build has no warnings or box issues. All 34 printed entries fit on page one and match the section numbers, titles, pages and destinations. The PDF has 40 bookmarks. The checks found 67 labels, 246 reference uses, a numbered use for each of the 41 statements, 21 citations to 13 entries and no unresolved targets. The PDF passed qpdf. Separate builds omitting the abstract and omitting the whole introduction and front matter also passed.
- The rendered pages were checked for layout after reflow. The focused reading covered the breaks affected by the two small follow-ups.
- SHA-256 for the source is `996618e9baba7d6f68b1b9c4aab818f3a42dacedb5e2223273ca37e8ad84d097`. For the PDF it is `6e5a8650a57ea653356b8a06d8e0f23d77a7e6caf2f6929275b735722de807d1`.

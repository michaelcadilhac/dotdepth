# Paperman XII · Direct recursion for ordinary trees

[Delivered source](final/paperman-xii.tex) · [PDF](final/paperman-xii.pdf) · [Unified diff](paperman-xii.diff) from the [frozen source](baseline/paperman-xii.tex) and [original PDF](baseline/paperman-xii.pdf)

The [project brief](PROJECT-BRIEF.md) records scope and prerequisites. The mathematical starting point was the [ordinary recursion](../ordinary-recursion/ordinary.md) with its [prior comparison](../ordinary-recursion/README.md). The optional corollary remains separate. We used the earlier search for the choice of proof and reviewed the actual text of this integration independently.

## Reading the result

* [§6.1](final/paperman-xii.tex#L346) reduces the input to individual projections, then to lifts under the augmented morphism. Theorem 1.1 makes the oracle hypothesis explicit. The extra data for varying bases remain in Lemma 6.1.
* [§§6.2–6.4](final/paperman-xii.tex#L375) replace the sequence of languages and separately computed depth by one regular language $L(t)$ for an ordinary target. A merge makes two recursive calls. The first uses the premise, the second the whole middle with just its root reset to zero. Above level one the comparison also includes a copy of the premise. Duplication decreases the cost at the root. The reset drops a term on paths through the middle. Both calls decrease the same rank on ordinary trees.
* [§§6.5–6.6](final/paperman-xii.tex#L462) prove the two parts of Theorem 6.2. Generated roots belong to the closure of $L(t)$. Each word in that closure gives a realization at a possibly different root, with agreement of the required powers in every context. The chosen premise word need not witness the comparison with the middle. A second realization with the same premise projection supplies that comparison. The factor built from the second realization preserves agreement with the first.
* [§7](final/paperman-xii.tex#L524) uses nonemptiness for each reduced lift. Theorem 7.1 returns the successful maps restricted to the original vertices. Corollary 7.2 cites this theorem on one ordinary edge. This finishes half-level separation.
* [§8.1](final/paperman-xii.tex#L541) introduces tree maps to record the original vertex at each occurrence in an ordinary traversal. A traversal can bring identical subtrees under one parent. The algorithm reduces again under the already augmented morphism. One failed traversal rejects. See [two small checks](checks.md) on reduction.
* [§§8.2–8.4](final/paperman-xii.tex#L567) retain finite sets of pairs $(p,m)$ for acceptance. The least languages $P_E$ recurse only on the premise. The checks use the same $E$ for every pair, image vertex and the separate input condition. The procedure lists finite sets without computing the size bound in the existence proof.
* [§§8.5–8.8](final/paperman-xii.tex#L635) give the additional argument. A child can now map to a vertex below the root of the merged subtree, and several children can use the same image. The induction uses paths of the ordinary source and costs of their images in the target. Each affected child supplies another realization of the whole duplicated premise. Lemmas 6.7 and 6.8 combine these realizations. Compression and generation of the comparisons give a finite set that succeeds for every generated input. The proof of Theorem 3.2 concludes the algorithm. Theorem 1.1 follows by the two edge queries and the corresponding stars for covering.

The separation between the two decisions costs space. Section 8 has to justify the comparison at every possible image, descent after composing maps and recovery of many branches. The proof reuses the join, generation after joining, the one-branch calculation and idempotent insertion. It also reuses the ordinary algorithm on traversals.

## Review procedure

The installed TCS-writer revision was `32a693f`. This integration used the expert-note workflow in `tcs-writing`, the architecture and scientific checks in `mathematical-structure`, the progression and precision readings in `mathematical-exposition` and the build procedure in `mathematical-typesetting`. All roles used the installed profiles. There were no generic substitutions.

* `tcs_scientist` maintained the [scientific record](science.md) before and after the integration. `tcs_writer` was the sole editor of the manuscript.
* Two `tcs_auditor` instances independently attempted the claims from the hypotheses and prior manuscript before receiving the new proof. The first auditor looked up team status after submitting the initial attempt and saw earlier summaries. Its subsequent reading does not count as blind. A second fresh auditor made a separate first attempt, then checked the manuscript without that exposure. The [independence record](first-attempt.md) specifies the information supplied and when.
* One `tcs_argument` reconstructed the argument from the [statement extract](round-1/statements.txt) before receiving the proofs and inventory. A different `tcs_argument` read for progression. A separate `tcs_precision` checked scope, witnesses and terminology. The `tcs_student` read the complete first integration independently and reported what the five procedures compute before opening their respective proofs. See [the separate first readings](round-1/reading.md). Subsequent checks are returns to those readings on the repaired passages, including reflow.
* `tcs_build` built the PDFs. The coordinator also inspected rendered pages and checked references, patch application and small examples. This integration did not include a separate referee report, language edit, specialist typography review or independent verification of external literature.

## Revision record

Hashes in the table are SHA-256 prefixes. Body counts use the first field of TeXcount's brief output with the same preamble for every run. They exclude headings and mathematical tokens.

| Source | PDF | Pages | Body words | Purpose |
| --- | --- | ---: | ---: | --- |
| [337d3082](baseline/paperman-xii.tex) | [8e7e47bc](baseline/paperman-xii.pdf) | 14 | 7,665 | Frozen input |
| [f449917d](round-1/paperman-xii.tex) | [cfafe0a3](round-1/paperman-xii.pdf) | 15 | 8,403 | First integrated reading |
| [25a1f3fb](round-2/paperman-xii.tex) | [a6c9fba3](round-2/paperman-xii.pdf) | 16 | 8,573 | [Scope and notation repairs](round-2/changes.diff), with only the paragraph on bases on page 16 |
| [cac9f015](wording/paperman-xii.tex) | [5f5fb08f](wording/paperman-xii.pdf) | 15 | 8,402 | Intermediate tightening of §8 |
| [fb396e77](round-3/paperman-xii.tex) | [c4fbb24b](round-3/paperman-xii.pdf) | 15 | 8,424 | [Wording changes](round-3/wording.diff) and [changes since the first reading](round-3/changes.diff) |
| [b8aea7ff](round-4/paperman-xii.tex) | [72ceeb83](round-4/paperman-xii.pdf) | 15 | 8,449 | [Clarifications](round-4/last.diff) about the range of tree maps and the choices of conditions |
| [1acdd71d](final/paperman-xii.tex) | [6606c039](final/paperman-xii.pdf) | 15 | 8,449 | [Page break before §8.7](final/layout.diff), identical mathematical text |

The body gained 784 words overall. Section 6 fell from 2,569 to 2,022, §7 went from 160 to 164 and §8 from 2,192 to 3,472. The other 47 additional words in §§1–5 cover the oracle assumption, equality of sets in cut lifting and reminders of notation in splitting and repeated ends. The running header no longer mentions tree maps. The first use is in §8.1. The fonts, margins and spacing are unchanged. See [standalone paragraphs](paragraphs.md) and the [inventory of definitions, terminology and computations](inventory.md).

## Resolution of the readings

The complete first student reading was of the 15-page integration `f449917d`. The [first reports](round-1/reading.md) and [scientific record](science.md#first-integrated-check) give the issues on that text. The readers rechecked their points on the [third revision](round-3/paperman-xii.tex) and [its PDF](round-3/paperman-xii.pdf). The later changes have a separate record below.

* **Student.** The earlier objections at the return of symbols were resolved by identifying the component $T_b$ on p. 4, the finite coordinate, generators, word morphisms and set of lower-depth elements on p. 5, the level bound on p. 8, contextual agreement on p. 12 and the subtree $m[b]$ on p. 15. All five pre-proof accounts remained valid, including traversal reduction and the common choice of $E$. The reader could distinguish the two premise realizations at the point where a successful test admits every premise word.
* **Architecture.** The reviewer reconstructed both decisions and their dependencies from the statements before checking the proofs. The revised traversal proof names Corollary 4.7, the inventory specifies that only the root of the ordinary middle is reset, and the applications have a separate heading. The reader confirmed the same architecture after the changes in §8.
* **Progression.** The reviewer confirmed the distinction between the two premise witnesses and the explanation of replacing all siblings at one level in §8.6. The reviewer requested restoring a transition in §8.3 that explains the range of the source maps. Two earlier nonblocking observations about the purpose of the idempotent specialization in §2 and the timing of the application of Corollary 5.1 remain outside the present reorganization.
* **Precision.** The reader checked all 15 pages and confirmed the oracle hypothesis, setwise equality, simultaneous witness choices, the role of the shared $E$ and the distinction between the level and the number of branches in covering. The two final suggestions concerned choosing each condition with its associated witnesses and keeping Lemma 8.12 together.
* **Science.** The scientist and both auditors verified the intended construction and the corrected scope. Joining requires $1<j\le k$. The recovery assertion in §8.5 assumes the checks on $E$. Lemma 8.7 claims descent for the particular maps constructed in Lemma 8.6, since identical projected values alone need not preserve costs. Lemma 8.12 concerns merges into targets of §6.1. The [examples in the record](science.md#qualifications-to-make-explicit-in-the-text) explain why the qualifications matter. The independent second auditor and the scientist checked the two later clarifications on [b8aea7ff](round-4/paperman-xii.tex). Its mathematical text is identical to the delivered version.

## Delivered revision

The [last reader changes](final/last.diff) explain at the start of §8.3 why we consider every map from an ordinary source, tie the two choices of condition in Lemma 8.9 to the witnesses obtained with them, and start §8.7 on page 15 together with Lemma 8.12. The student, progression and precision readers each checked the revised passages and all affected pages (11, 14 and 15) on the delivered TeX and PDF. The student confirmed the five prior accounts and accepted the expert note. The progression and precision readers confirmed that the named issues were resolved. These were focused returns to their previous readings. The scientist verified the [layout-only patch](final/layout.diff) against the last mathematically checked text. No outstanding mathematical or reader objection blocks the expert note. The two observations on the earlier sections remain recorded above.

The final files have SHA-256 hashes

* `1acdd71db1dccc3d4b3644c52e0ce8c67f53682e975bbd9b3b837e52d306b39b` for [TeX](../../paperman-xii.tex)
* `6606c03995d0cbb7477c2602a8fb57f0a4b2d9810d23a2e15190f061874c2c23` for [PDF](../../paperman-xii.pdf)

Two pdflatex passes in a fresh build directory produced the 15-page A4 PDF. The final pass had no warnings, rerun requests, undefined references or box diagnostics. All 165 source references resolve among 68 unique labels. TeXcount emitted two Perl precedence notices in its installed script, returned zero and gave consistent totals for the full text and the sum of its sections. The coordinator inspected pages 6–15 on the third revision and the three pages with changed text or reflow on the delivered revision. The patch applied to the frozen baseline reproduces the delivered TeX byte for byte.

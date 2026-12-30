# Paperman XII · Levels and cut lifting

[Brief](PROJECT-BRIEF.md) · [Baseline](baseline/paperman-xii.tex) · [Baseline PDF](baseline/paperman-xii.pdf) · [Revised source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Diff](paperman-xii.diff) · [Scientific record](science.md) · [Inventory](inventory.md)

## Scope of the comparison

The expert note keeps the eight-section structure and the two decision procedures. The [local proposals](review/local-proposals.md) specify the changes to the cut, splitting and growth arguments. S1 states Growth under insertion directly for setwise products and leaves the two maps of Repeated ends in place.

The earlier vertex-level comparison informed S2′. Definition 3.1 explains the level of a detached subtree. Section 6 fixes the convention for whole trees. The proof of Compression retains each restriction’s own root level, which forces the image of the root. The range of Attachment, normalization, rank and multiplicity bounds stay the same.

A focused independent comparison of the local proposals paired a student (`tcs_student`) and a progression reader (`tcs_argument`). Both found the common-class splitting proof and direct setwise growth calculation appropriate. The student favored the single cut argument and emphasized bounding any membership gain to the first $n$ tests. The progression reader preferred the former two steps because maximizing over a whole class automatically excludes gains. The revision implements the requested single proof. The new proof transfers an extra membership back to the specified word and keeps all previously required memberships.

The scientist (`tcs_scientist`) checked the changes before editing. The auditor (`tcs_auditor`) independently proved the one-cut statement and growth calculation from their hypotheses before seeing the new arguments. The auditor maximized the total membership count for the two sides of an exact cut of $z$. The growth proof used the enlarged factor $Z\cup ZYBXZ$ for $F=XZY$. The sole writer (`tcs_writer`) revised the TeX and its working inventory. The other manuscripts were outside the assignment.

## Integrated manuscript

The first integrated source `15b6bf1f` produced 11 pages. A forced page break before §6 left the proof of Attachment on a page by itself. The writer removed that break and tightened the changed passages. This brought the source `83d73802` back to ten pages, with no changes to the typography.

The auditor checked both versions against the baseline, including the use of the same limiting cut for all representatives, the strict increase needed for doubling, the comparison maps, rank descent and the two decision procedures. No mathematical gap was found. The scientist checked the two groups of subtrees that may already be at their multiplicity bounds. Each group is kept intact by invariance for singleton root blocks. The proof attaches the remaining subtrees one by one.

A fresh `tcs_student` independently read the ten pages of PDF `c8931e19` in order without prior versions or review reports. The student could reconstruct the attachment proof, the ordinary rank and common root, and the use of finite dependency sets and stabilization for arbitrary trees. The student distinguished the effective ordinary radius from bounds needed solely to prove the general procedure correct. The student reported no missing step at the expert level. This reading assumed the external group-separation result.

The scientist identified a possible ambiguity in §6. A level-zero root could make “its higher subtrees” include subtrees yet to be attached. Also, the deleted copies occur in the target of the premise map. The final wording identifies the copy of the higher restriction generated at the chosen word, distinguishes children above level $j$ from $j$-continuations, and redirects the map to surviving target copies while retaining every source copy. The first-step assertion names the level-zero source root. The proof of Cut lifting specifies the finite list of memberships carried from one cut to the next.

## Final checks

The scientist and auditor checked the five local clarifications in `a30402b4` and the downstream arguments. Neither has an outstanding objection. The progression reader found the final transfer back to the original word explicit and could reconstruct the applications of both Splitting and Growth under insertion.

The same manuscript student rechecked the revised passages and page breaks on pages 2, 6, 7 and 8 of PDF `5d087654`. This resolved the reading of the finite tests, root levels and treatment of source and target copies. The student found no remaining difficulty. The six other pages rendered identically at 100 dpi.

The installed profiles were `tcs_scientist`, `tcs_writer`, `tcs_auditor`, `tcs_argument` in progression mode, `tcs_student` in two independent assignments, and `tcs_build`. No substitutions were made. These checks apply to the requested expert note.

### Reproduction

| Artifact | SHA-256 |
| --- | --- |
| Frozen TeX | `a07b1f019e71553a8d2e8d1059517d2cf0430c38d8b5b66b94c96cc40531884d` |
| Frozen PDF | `69878caa10fd8d45caf901394bd445642b0139d8a586f2b3dee60fe6ca0c4e04` |
| Revised TeX | `a30402b41ba3d5cbe28e34316d2933d7d529c5eee3acf28ffd1af7eb5c161312` |
| Revised PDF | `5d087654b0607e586b960521fba1d9b3fae9a9f5053fb731e361d85571a03d46` |
| Unified diff | `3a56aa1fe604c83a58793e899c8641367d7c6a68b8c3fdb6a049f58076ab732f` |

The build used TCS-writer `32a693f` and the following command in `clean-13`.

```sh
latexmk -norc -pdf -outdir=build/levels-and-cuts -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
```

The delivered PDF matches the build output byte for byte. Both PDFs have 10 A4 pages. TeXcount reports 5,198 text words in the baseline and 5,344 in the revision, with six heading words in each. The final log has no warnings, missing references or box diagnostics. All 74 internal references resolve among 47 labels. The PDF passes `qpdf --check`. Applying the diff with zero fuzz in each direction reproduces the corresponding TeX exactly.

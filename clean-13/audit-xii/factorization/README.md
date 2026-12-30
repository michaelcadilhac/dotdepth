# Paperman XII · Profinite factorization in §3

[Brief](../README.md#brief) · [Previous TeX](baseline/paperman-xii.tex) · [Previous PDF](baseline/paperman-xii.pdf) · [Revised TeX](../../paperman-xii.tex) · [Revised PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Scientific record](science.md)

Only §3 changes. The author requested the general factorization theorem with comparable ends and the additional inequalities for compatible preorders. Attainment now uses these inequalities on the graph of generation in place of the argument by contradiction with identical ends.

The installed TCS-writer profiles were used without substitutions. The earlier proof search provided the comparison. The `tcs_scientist` checked the mathematics before editing and verified the written argument and its uses in §§4–6. The sole manuscript editor was `tcs_writer`. The theorem uses $H$ since $P$ already denotes the base quotient in §1.

The independent `tcs_auditor` first attempted the theorem from its hypotheses. The open step in that attempt was obtaining comparable ends despite new memberships at limits. In the written argument each limiting membership set occurs in the fixed decreasing chain for the two ends. The auditor checked this argument, uniform depth, the common idempotent and transfer of the whole solution after a split. No mathematical repair was requested.

The progression reading by `tcs_argument` passed §3 on pages 2–5. The requirement of the same set on both sides of the middle factor motivates the theorem. The reviewer found the order of the inductions recoverable. The optional change to the earlier motivation for the pair condition was left out to keep edits local.

## Build

The `tcs_build` profile used the [previous build commands](../README.md#final-revision-and-build). No LaTeX warnings, unresolved references or box diagnostics. The PDF passed `qpdf --check`. Pages 4–9 were inspected after reflow. The page count went from eight to nine and the TeXcount text count from 4,609 to 5,021. The format is unchanged. Applying the diff to the baseline reproduced the revised source byte for byte.

| File | SHA-256 |
| --- | --- |
| `baseline/paperman-xii.tex` | `2ff477099f3300e9c2f13ea9e11384199c6fdaf4f963253be614c98199775f7b` |
| `baseline/paperman-xii.pdf` | `ef158e1f883a26e3b703dec7f14929cac19d4f660abaa416899dcace71ff9e8a` |
| `../../paperman-xii.tex` | `b1e14985ada6416ee6ff360ac07294a9ecc21837bae129b26d519abb3527ac22` |
| `../../paperman-xii.pdf` | `f886097ce408b0e91e041fbe9906c0df3724f6ae5295b9f30dbdf13acb43ea7a` |

## Student reading

A fresh independent `tcs_student` read all nine rendered pages in order and checked §3 against the revised TeX above. The reader reconstructed the strict increase in the number of equations, the bound within groups, the outer induction at $d$, transfer of the enlarged tuple to $h$, merging and return to the prescribed source. No inference required repair at expert-note level. This was a focused mathematical revision, with no full-paper review.

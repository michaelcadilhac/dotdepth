# Paperman XII · Five local edits

[Brief](brief.md) · [Baseline](baseline/) · [TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Diff](paperman-xii.diff) · [Previous review](../groups/README.md)

## Scope

Section 3 explains why all copies of a missing type are appended together and why mutual reachability is excluded only within a group. At a split, one direction of the calculation identifies the prefix of the source parent and the suffix of the target parent. Exchanging the indices gives the converse calculation. At a cut, the same indexing identifies the factors to restore. The proof of splitting chooses one maximizing cut over all representatives for each finite list of languages. Section 4 takes one factor per affected source branch in a fixed order, even when several branches have the same image.

The [writing guide](../../ONE-TO-MANY.md) applies to the calculations. The proof still needs one word carrying all solutions. Separate applications of goodness can give different words in the same finite class. The proof for a missing type also loses its hypothesis after the first copy. The statements, inductions and multiplicity bound are unchanged.

## Review and build

The installed profiles were used directly, without substitutions. The `tcs_writer` revised the text. The `tcs_scientist` checked the simultaneous choices and bound, and the `tcs_auditor` independently checked the five changes and their later uses. Both cleared the final source. The returning `tcs_student` flagged that the two parents can have different middle factors. The revision distinguishes them by index. The student checked the final passages and reflow on pages 2–9 and passed the expert note.

The `tcs_build` profile regenerated the PDF. The LaTeX log has no warnings, unresolved references or box diagnostics. The PDF passed qpdf. Both versions have nine A4 pages and 24 displays with unchanged typography. TeXcount text words fell from 5,060 to 5,034. Inline math occurrences rose from 853 to 857.

| File | SHA-256 |
| --- | --- |
| Baseline TeX | `ccbc45f2a4f7e69b605f54baaf4a705f8012c2346185619ca295a16bcb18a241` |
| Revised TeX | `8edbdbe49375f9541f976f0eb9a9da885049f518332d1ac8392d6ec45e3b89f1` |
| Revised PDF | `de4268b29cd1eb636d8778edd1a3d28c3c40928845493298f62e33e15aa841d6` |

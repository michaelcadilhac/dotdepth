# Paperman XII · Cutting without colors

[Brief](../README.md#brief) · [Previous TeX](baseline/paperman-xii.tex) · [Previous PDF](baseline/paperman-xii.pdf) · [Revised TeX](../../paperman-xii.tex) · [Revised PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Science](science.md)

Only the proof of the profinite factorization theorem changed, at lines 211–223. The `tcs_writer` replaced the chain coloring with greatest elements of nested finite classes. The same observation gives the bound on idempotent preimages. The statement, its application to attainment and the rest of the manuscript are unchanged. The [previous review](../factorization/README.md) concerns the frozen version.

The `tcs_scientist` checked the proposed mathematics and verified the written versions. The independent `tcs_auditor` attempted the lemma before reading the proof. The auditor verified that a variable precision at each child is legitimate, the successive subsequences preserve earlier cuts, and no first-limit membership set can repeat. At each Simon height the number of additional levels is bounded by the number of realized membership sets. The auditor checked the use of the theorem at the split and cleared the tightened proof.

The fresh `tcs_student` read all nine rendered pages and reconstructed the comparison of the two limits and the bound on the number of pieces. The `tcs_argument` reviewer found the purpose of the last qualifying cut clear across the page break on pages 4–5. Both accepted the proof at expert-note density.

The `tcs_build` profile used the [usual commands](../README.md#final-revision-and-build). Nine A4 pages before and after. TeXcount gives 5,005 text words, down from 5,021. The final LaTeX log has no warnings or box diagnostics. The PDF passed `qpdf --check` and pages 4–9 were inspected for reflow. Applying the patch to the baseline reproduces the source.

## Separate review of iteration

The student, argument reviewer and scientist examined the manuscript independently and compared their findings in [ONE-TO-MANY.md](../../ONE-TO-MANY.md). The argument reviewer proposed using existing copies to handle one request at a time. A second `tcs_auditor` derived this step independently, then checked the proposed proof and the induction on nonsingleton blocks. These alternatives remain outside the manuscript. All roles used the installed profiles without substitutions.

| File | SHA-256 |
| --- | --- |
| `baseline/paperman-xii.tex` | `b1e14985ada6416ee6ff360ac07294a9ecc21837bae129b26d519abb3527ac22` |
| `baseline/paperman-xii.pdf` | `f886097ce408b0e91e041fbe9906c0df3724f6ae5295b9f30dbdf13acb43ea7a` |
| `../../paperman-xii.tex` | `b97c0ad50714919eb7a885487c5a78306cac8e15a76cacae1855a72135240e56` |
| `../../paperman-xii.pdf` | `a849fce5774bd75fd75a7b052f16b6b377723ecdb358b1b213c43040b6c9a68d` |

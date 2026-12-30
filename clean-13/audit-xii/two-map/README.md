# Paperman XII · Two maps and the structure of the note

[Revised TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Baseline TeX](baseline/paperman-xii.tex) · [Baseline PDF](baseline/paperman-xii.pdf)

[Project brief](PROJECT-BRIEF.md) · [Scientific record](science.md) · [Inventory](inventory.md) · [Statement checks](review/initial.md) · [Earlier revision](../equal-ends/README.md)

## Mathematical scope

Corollary 5.1 (Repeated ends) compares two maps with closed graphs. The proof fixes the precision used to enlarge the second map, then applies direct induction on depth for finer projections. Lemma 5.4 (Failure of attachment) takes the permitted and jointly generated lists as its two values. One late index suffices for all three inclusions. One list supplies both the contradiction at the limiting idempotent and the strict growth needed for the induction. The unlabelled specialization is in the [separate research record](repeated-ends.md#what-becomes-of-the-original-unlabelled-statement), whose numbering refers to the older note. The [compared passages](compared-passages.tex) were trial text.

The introduction is the original first paragraph and theorem. Section 2 collects the prerequisites through Equal ends. Section 3 defines the trees and reduces each labelled input after normalization. Section 4 distinguishes the bound for generation from the bound after reduction, gives the one-vertex and bidirected examples, then states detachment, splitting, merge at an idempotent and attachment as inference rules. Section 5 proves admissibility. Section 6 augments the given morphism before enumerating candidates and reducing in the augmented image. Both decision procedures and the covering applications retain their original hypotheses.

## Review procedure

The installed TCS-writer revision was 32a693f. The assignment was an expert note with a structural revision. The earlier independent comparison was reused. All named profiles were instantiated directly. No substitutions were made.

- The scientist (`tcs_scientist`) cleared the mathematical change before editing, then reviewed all eight sections, including the hypotheses of the rules, quantifiers, scope of the reduction and both procedures.
- The argument reviewer (`tcs_argument`, architecture mode) reconstructed the argument from a statement extract before comparing it with the proofs. The final proof already supplies the common witness and star reduction for covering.
- The sole writer (`tcs_writer`) made the source changes and updated the notation, definition, terminology and computation inventory.
- The proof auditor (`tcs_auditor`) first derived Repeated ends and Failure from statements alone. The audit of the actual proofs checked that the two maps may have empty values, generator failures use only preceding rules, all limits retain the required old label, and no attachment theorem is used circularly.
- The fresh student (`tcs_student`) read the ten rendered pages sequentially at the agreed specialist level. The student reconstructed lifting and normalization on pages 1–2, the joint merge and bound on pages 3–5, both rank decreases and the common root on pages 6–8, and compression and covering through page 10. The student recovered when to reject, continue, stabilize and accept before reading the termination argument. No mathematical or expository repair was requested.
- The build agent (`tcs_build`) compiled with the project toolchain. From clean-13 the command was `latexmk -norc -pdf -outdir=build/two-map -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex`. The PDF in clean-13 is a byte-for-byte copy of the successful output.

The scientist, proof auditor and student checked revision `269a71619ed8051c649e0b332d5daf973c48d65f6afc2ed83202486b153fee90` with PDF `1b3764cdb17f68b557084a7f1c58be867ea537864c8c7c3bafbe90dab713104f` used for the student reading. All three passed the expert note. The scientific review and audit traced both algorithms including the restrictions for varying bases. This review did not repeat the external bibliographic checks or seek a referee decision on a full paper.

## Build, layout and comparison

The only edit after the complete reading was a page break before §6, keeping the heading with the first paragraph on page 6. Removing that line recovers the audited source byte for byte. The scientist and auditor each confirmed the identity. The coordinator inspected all pages of the first reviewed PDF and the new rendering of pages 5–10. The same student reread pages 5–10 of the final PDF and accepted the changes in pagination, including the breaks in Lemma 6.5, Definition 8.2 and the proof of Lemma 8.6. There were no font, margin or line-spacing reductions. The tests and decisions after the paragraph on augmentation are unchanged except for the corrected reference to the start of §6.

The final log has no errors, warnings, unresolved references or box diagnostics. All 76 internal references resolve among 48 labels. The PDF passed qpdf --check. Applying the diff to the frozen baseline and reversing it on the final source, each with zero fuzz, reproduced the respective targets byte for byte.

| Measure | Frozen XII | Revised XII |
|---|---:|---:|
| Pages | 9 | 10 |
| TeXcount words of text | 5,193 | 5,198 |
| Separately counted subsection heading words | 0 | 6 |
| Sections | 6 | 8 |

The two new numbered subsection headings are counted separately. The additional headings and displayed inference rules contribute to the change in pagination.

| File | SHA-256 |
|---|---|
| Baseline TeX | `d10659190e729a6c148bf186926841f8d8deb80979d7bd8d8e197cf468a3b188` |
| Baseline PDF | `129f8e18ff1b75c63864be8862c7b6f574de6ede68c060498da52bd3e86b1cd7` |
| Final TeX | `a07b1f019e71553a8d2e8d1059517d2cf0430c38d8b5b66b94c96cc40531884d` |
| Final PDF | `69878caa10fd8d45caf901394bd445642b0139d8a586f2b3dee60fe6ca0c4e04` |
| Diff | `5aab9d502709c8f4249d5d9dd609d1c34a7d2074801e88f522223da9ed99ba81` |

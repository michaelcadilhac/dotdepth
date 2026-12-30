# Paperman XII · Equal ends

[Revised source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff)

[Brief](PROJECT-BRIEF.md) · [Scientific record](science.md) · [Definitions and notation](inventory.md) · [Previous review](../direct-induction/README.md) · [Baseline TeX](baseline.tex) · [Baseline PDF](baseline.pdf)

Only Lemma 3.2 and Corollary 3.3 on page 4 change. Equal ends takes two closed sets and has no morphism hypothesis. Corollary 3.3 uses it to express a single requested label as a product in the direct induction on depth. The statement used in Failure of attachment, the multiplicity bound and both decision procedures retain their scope.

## Build and comparison

Two pdfLaTeX runs with latexmk in a separate build directory produced a final log free of errors, warnings, unresolved references and box diagnostics. The build used tcs_build. The coordinator inspected rendered pages 4–9 after reflow and verified the patch in both directions with zero fuzz. All text outside the two results is byte-identical in the TeX.

| Measurement | Previous | Revised |
|---|---:|---:|
| Pages | 9 | 9 |
| Lines of Lemma 3.2 including proof | 10 | 9 |
| Lines of Corollary 3.3 including proof | 13 | 17 |
| Manuscript prose words by TeXcount | 5,157 | 5,193 |

| File | SHA-256 |
|---|---|
| Baseline TeX | e7ef9157b585e6e889094dfedf1ab7b14b751adaaa756323eb22d04de875fc46 |
| Baseline PDF | db59469e6fa7ada1b77abb2117423a6bc9ae0bb21f48612dea2e809c8c6e86ce |
| Revised TeX | d10659190e729a6c148bf186926841f8d8deb80979d7bd8d8e197cf468a3b188 |
| Revised PDF | 129f8e18ff1b75c63864be8862c7b6f574de6ede68c060498da52bd3e86b1cd7 |
| Unified diff | fd57c24d91d1124d0bd50ec87a364572df7b6938f1feb99e1365c8dd5a596d8c |

## Review

TCS-writer 32a693f, expert-note stage. The integration reused the prior comparison of proposals. The proof auditor and student worked independently in fresh contexts. All profiles ran as installed.

- The scientist (tcs_scientist) checked the mathematical change before writing and verified the actual proof, its dependencies and its consequences for both algorithms. The [scientific record](science.md) gives the full argument.
- The writer (tcs_writer) inserted the approved passage verbatim and traced notation, definitions, terminology and algorithmic status through the downstream uses.
- The proof auditor (tcs_auditor) first reconstructed the two results from their statements. The subsequent review accepted the written proof, including the closed condition at fixed \(y,X\), recovery of the label in order, the common idempotent image, and the use of Lemma 2.11 in the application to attachment. No repair was required.
- The independent student (tcs_student) read all nine pages in order. The bounded partition in Lemma 3.2 was sufficient to reconstruct both limits. The student recovered the closed condition in Corollary 3.3 on first reading and followed the use of the idempotent image, the alternatives in Failure of attachment and the subsequent arguments through covering. No repair was requested.

The verdicts cover this expert-note revision and the stated scopes. No outstanding objections were reported.

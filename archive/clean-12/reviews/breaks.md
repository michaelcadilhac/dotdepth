# Knuth review of clean-12 E and F

I checked the frozen PDF from d01e09ea in build/e against its text extraction, contact sheet and all 32 page images. I then compared the rendered pages 28–32 of F (c7952c55) with E. The scope was page breaks and legibility. The brief sets no numerical page limit.

**Verdict.** Both concerns in Section 7 are resolved in F. No display, table or algorithm is cut, and no heading or proof end mark stands alone. The reflow introduces no new legibility issues.

- **Pages 27–28, Lemma 36.** The last sentence of the statement now names \(h\leq_{\mathcal C}z\) at the top of page 28, so the reader can identify the redundant inequality without turning back.
- **Page 29, Section 7.4.** Both cases of the insertion test now fit with their lead-in and the resulting transition. The paragraph continues on page 30.

The statements of Lemmas 7, 14 and 28 end on pages 9, 12 and 21, with their proofs immediately following overleaf. The longer proofs crossing pages 24–25, 26–27 and 30–31 remain easy to follow. Examples 2, 12 and 33 continue across pages 4–5, 11–12 and 25–26 with their formulas intact. The tables in Examples 15 and 42 stay with the calculations on pages 14 and 31. The white space after the stopping rule on page 15 lets Algorithm 1 appear with its notation and all 28 lines on page 16.

Section 8 ends on page 31. In F the References heading and the complete entries [1] and [2] follow on that page. Page 32 contains [3] through [12] and ends cleanly.

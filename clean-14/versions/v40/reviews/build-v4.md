# Final build · structured note v4

| Revision | Source SHA-256 | PDF SHA-256 |
| --- | --- | --- |
| v2 | `e789afeabcd8de3109591299eecdcfc772a456898b434724642c61c01a19e9de` | `cd0eda12306c3c61acd46c61d4fdc750a2b8768d401bd2010282493e97c41f2f` |
| v3 | `5117e64c23847bf26475ba05d54e1f0d185cdda4d6954af88083d85e12efa82a` | `ea9914e75fc7486c2e8b8717c73486238fb46890099497110b0f4d39458011ff` |
| [v4 source](../versions/v4/structured.tex) and [v4 PDF](../versions/v4/structured.pdf) | `d79cfbb6a351da246014e1e40e01b77619d600d5df2f480626b93c3a4ef2273e` | `cfcb7f3789dfc1f9a4bf03282a11ef7623cb97ae80239a16d031e628e54caae9` |

The [first build](build-v1.md) was the full review copy. The writer implemented C1–C4 in v2. The instruction to keep successful merges fell on a separate page. In v3 the writer moved it before the two tests. In v4 the shorter wording kept both tests together on p. 5. Each of v2–v4 has ten pages, with 5,709, 5,712 and 5,709 whitespace-separated source tokens respectively. These reflows preserve the test and its output. The [source diff](v1-to-v4.diff) identifies every change from the full review copy to the rechecked version.

## Build and verification

From `clean-14/` the build used

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build structured.tex
cp build/structured.pdf structured.pdf
```

- The final log has no LaTeX or package warnings, missing characters or box warnings. The 49 labels are unique and all 107 source references resolve.
- The 119 named PDF actions reference 41 distinct existing destinations. The direct page action targets an existing page. The external URL set matches the four destinations in Paperman V. This comparison did not access any external publication.
- The PDF passed qpdf's structural checks. Pages were rendered with pdftoppm. The layout retains A4, 11 pt and 20 mm margins. Both test cases now appear together on p. 5, termination starts p. 6, and the proof of attainment ends on p. 9 before uniformity.
- Both Paperman V files still match commit `eeb8153` and the [recorded SHA-256 values](../science/paperman-v-eeb8153.md).

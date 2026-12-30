# Focused revision of §2.2 in v75

[Paper](../../versions/v75/paper.pdf) · [Source](../../versions/v75/paper.tex) · [Scientific check](../../science/overview-v75.md) · [Comparison with v72](references-v75.md#length)

The source changes are confined to two passages in §2.2. Everything through §2.1, the entire passage from “Attaching a subtree” through \(x(pdq)=y\), and everything from §3 onwards agree with v72 byte for byte.

Page 5 explains the problem with termination immediately after the comparison on the new edge. The shorter explanation of level one retains the reason for using \(\omega+1\), the recognizable superset and the order of the languages given to either separation procedure. Page 6 gives the equation that gains a solution at the limit before explaining how Simon’s theorem handles unbounded products.

The scientist, adversarial reviewer and student identified the missing qualification in [v73](overview-v73.md) and verified its [repair in v74](overview-v74.md). The language editor then asked for two clarifications. The final text places the erasure in the induction step and specifies the map to sets of occurring letters. The scientist, language editor and independent student checked those lines in print. The student found the text acceptable following the [complete reading of v70](overview-v70.md) and subsequent local checks. No objections remain within this scope.

The two revisions have the same 36 pages and an overview of approximately 2.48 pages. In v75 the comparison ends on page 5. Page 6 begins with “Attaching a subtree”. Pages 4–7 were inspected at reading size. The rendered images of all 34 pages outside pages 5–6 are identical to v72. The final latexmk log contains no warnings or bad boxes. All 302 cross-references to 73 labels, 35 citations to 18 entries, 35 printed contents entries and 41 bookmarks resolve. The PDF passed qpdf.

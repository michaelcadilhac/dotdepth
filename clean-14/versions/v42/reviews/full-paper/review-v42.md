# Full-paper assessment of v42

[Fixed PDF](../../versions/v42/paper.pdf) · [Source](../../versions/v42/paper.tex) · [Structure and rationale](structure-v42.md) · [Numbering and length](references-v42.md) · [Scientific assessment](../../science/check-v42.md)

The [previous full paper](../../versions/v41/) retains its PDF, source, brief, scientific notes and reviews. The architect first reconstructed the argument from the statements, then compared it with the proofs. The scientist and simplifier checked the dependency changes. One writer implemented them.

## Science and independent review

The scientist compared the entire revision with v41 and checked the six appendix sections against the uses in §§2–7. The mathematics passed. Two clarifications concern the scope of Corollary 4.3 on p. 8 and which part of the proof of Lemma 5.5 is needed on p. 19.

The independent adversarial reviewer read the 3,122 source lines and inspected the 32 pages, including Appendix A. No missing proof step or blocking citation problem was found. Theorem 4.12 is completed by Proposition 6.3 on p. 26 independently of the computation in §5. Lemmas 6.7 and 6.8 use the smaller induction parameter and the zero case is covered. The reviewer checked all 34 formal results, four definitions and three examples and suggested specifying the closure conditions on the base in the abstract. The reviewer worked from the fixed text. Earlier drafts, prior assessments and external publications were outside this independent reading.

## Build and navigation

The full latexmk build has 32 pages. The separate builds starting at the Introduction and Preliminaries have 31 and 27 pages. All three final logs are clear of warnings, undefined references and bad boxes. The coordinator checked the first page at reading size and the layout of the full set of page renderings. A provisional build placed the References link one page early. The frozen copy has all 34 printed contents entries on p. 1 and each printed heading matches its link and page number. The six individual parts of Appendix A have PDF bookmarks and direct links from §2.

All 40 bookmarks match their pages. All 41 statement headings match their PDF destinations. The 66 labels have distinct targets and all 235 source references resolve, including 175 references to formal statements. The checks include 21 citation uses, 13 bibliography entries, text extraction and the PDF structure. The source and PDF for v13 and v27 match their archived counterparts. All v41 labels are retained.

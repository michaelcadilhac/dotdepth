# Build and comparison of v39

[Source](../../versions/v39/paper.tex) · [PDF](../../versions/v39/paper.pdf) · [Earlier boundaries](structure-v38.md) · [Section numbers](numbering-v39.md)

The v39 source has SHA-256 41236e60aee0b9e0f457c296f31507781682b4687b8c0ab20863f6ff823b3952 and the PDF has SHA-256 8f4023b11cb7655e0449c4a166051d54141ba73f4b147393e227316130993d17. The full build with latexmk gives 31 pages. The build starting with the introduction gives 30 and the one starting with the preliminaries gives 26. All three logs are free of warnings and bad boxes. The PDF passed qpdf checks and text extraction.

Each of the 33 printed entries on the first page agrees with the section number where applicable, title and page in the generated contents file. Each has a distinct target, with the printed heading within 27 points of that target. The introduction starts on p. 2. The 48 labels have 48 distinct destinations and 169 reference uses. The check against printed theorem headings found 34 numbered items, including examples and remarks. The writer attached the labels of Definition 4.1 and Lemma 6.8 to the first words of their text, bringing the auxiliary page fields into agreement with the headings and destinations. A first comparison script assumed every label immediately followed an environment heading. Checking the whole environment recovers all 30 labeled statements. The bibliography is identical to v38, with 21 citation uses for 13 entries.

The source comparison retains the same 97 statement, example, remark and proof environments in order and the same sequence of labels, citations and references. There are 44 proofs and 16 facts. Theorem 4.9 names the multiplicity bound in its existing reference, and Lemma 5.4 recalls the edge label. Seven proofs gained local reminders or wording clarifications. The changes preserve the hypotheses and order of implications. The coordinator checked all 31 pages for reflow, with a separate first-page inspection.

## Length at equivalent boundaries

All versions below use 11-point text and the same A4 dimensions and margins. Counts are whitespace-separated fields within the document, including mathematics and commands. The v36 and v37 columns assign the merge material and attachment result to their current section for comparison. The contents commands count as fields, but the automatically generated lines in the PDF are not repeated in the source. The spans use vertical positions of headings on the rendered pages, rounded individually.

| Part | v36 | v37 | v38 | v39 | v39 pages |
| --- | ---: | ---: | ---: | ---: | ---: |
| Front matter | 243 | 243 | 163 | 191 | 1.00 |
| 1 Introduction | 2472 | 2504 | 2744 | 2827 | 3.53 |
| 2 Preliminaries | 2461 | 2690 | 2691 | 2690 | 3.78 |
| 3 Separation and trees | 1554 | 1650 | 1659 | 1668 | 2.49 |
| 4 Generation | 2952 | 3064 | 3119 | 3152 | 4.99 |
| 5 Algorithm | 3398 | 3480 | 3484 | 3488 | 5.33 |
| 6 Attachment proof | 3439 | 3778 | 3786 | 3824 | 5.44 |
| 7 Uniformity and applications | 1905 | 1988 | 1995 | 2001 | 2.96 |
| 8 Conclusion | 124 | 124 | 126 | 125 | 0.20 |
| References | 265 | 265 | 266 | 266 | 0.67 |
| Total fields | 18813 | 19786 | 20033 | 20232 | |
| PDF pages | 28 | 29 | 31 | 31 | |

The sequence arguments increased the length from 28 to 29 pages. The contents page, expanded introduction and reflow increased it to 31 pages. Numbering the introductory sections did not add a page. The [earlier comparison](build-v37.md) includes the 25-page v32 and the accepted complete proof.

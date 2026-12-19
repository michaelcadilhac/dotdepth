# Complete proof v26 · final layout and checks

[Source](../../versions/v26/complete.tex) · [PDF](../../versions/v26/complete.pdf) · [Previous build and section comparison](build-v25.md) · [Local rechecks](recheck-v25.md)

| File | SHA-256 |
| --- | --- |
| Source | 6fb3897875790b14df4f4e4c151404b8bf9bc6109dd935b7044e65df9258cc21 |
| PDF | b788d23f36ae1a5a0345a9951e79fb0ad45a41424e9f64ef22ca7550c3fe43b0 |

In v25 the diagram in §4.2 fell at the bottom of p. 10 with the two equations at the top of p. 11. The writer protected the [paragraph containing both](../../versions/v26/complete.tex#L1038-L1056) with `samepage`. Removing the two control lines restores v25 byte for byte. The calculation and equations now appear with the diagram on p. 11. No change to type, spacing, margins or mathematical content.

The same latexmk command and PDF checks as [v25](build-v25.md) give 17 A4 pages with clean diagnostics. All 47 labels, 137 uses, 11 bibliography entries and 12 citation uses resolve. There are no missing named or direct PDF link destinations. The ten external URL targets match the source. Text extraction and the PDF syntax check passed. At the comparison resolution, the rasters of pp. 1–9 are identical to those already inspected in v25. The complete reflow on pp. 10–17 was inspected. The split between pp. 11 and 12 puts the definition of goodness immediately after the explanation of class-wide exclusions. The maximum multiplicity reminder is on p. 14. The last application fits on p. 16, followed by four references there and seven on p. 17.

The scientist verified the source diff and confirmed that the [v25 scientific verdict](../../science/complete-v25.md) stands. The independent student and adversarial reviewer each checked the affected breaks and the source change. The diagram issue is resolved and neither found a new difficulty. Their acceptance is based on independent full readings of v24 followed by focused v25 and v26 checks.

| Section | v23 fields | v26 fields | v23 page span | v26 page span |
| --- | ---: | ---: | ---: | ---: |
| Preamble and title | 72 | 73 | | |
| §1 Separation and tuples of witnesses | 1,595 | 1,750 | 2.29 | 2.51 |
| §2 Generating tuples at a prescribed root | 1,298 | 1,294 | 1.99 | 2.01 |
| §3 Computing the image | 2,877 | 3,031 | 4.44 | 4.75 |
| §4 Proof of the attainment theorem | 2,604 | 2,672 | 3.84 | 4.08 |
| §5 Uniformity and applications | 1,612 | 1,601 | 2.38 | 2.36 |
| References | 0 | 220 | 0 | 0.56 |
| Total including document terminator | 10,059 | 10,642 | | |
| PDF pages | 15 | 17 | | |

The measure uses whitespace-separated source fields and the approximate vertical spans defined in the [build comparison](build-v25.md). The increase is 363 fields outside the bibliography, including the two layout controls, plus 220 for the references.

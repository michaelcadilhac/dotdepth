# Complete proof v25 · build, preservation and length

[Previous proof](../../versions/v23/complete.pdf) · [First implementation](../../versions/v24/complete.pdf) · [Revised source](../../versions/v25/complete.tex) · [Revised PDF](../../versions/v25/complete.pdf)

The v23 archive contains 119 files, including source, PDF, brief and scientific and review records before this revision. All builds here use the same 11-point article on A4, with 20 mm margins and the same spacing. The sole preamble change from v23 declares an unnumbered remark for covering. The writer made nine local changes between v24 and v25. Version 24 is preserved with its own [reading record](readings-v24.md).

| Version | SHA-256 of source | SHA-256 of PDF |
| --- | --- | --- |
| v23 | 50b3c8f9b20d6c9216f88cc43b14e08f8ada363342336f4def558578d49044fb | abe36dff63e02d40f12c72ac3804b95399f7bdea719b2263e28d035330eed137 |
| v24 | c787c29d87e0826caf38c4166bae7b6a7e3d59be45d72ef5d1973b67ee19f507 | 45e4b261688741904964c52cbe5fac9fab0c6cab8e60991691bfd31ad8a514d0 |
| v25 | f20352a79803ad4c1f93f18b6b39a429f46cfd97b640216784c33f66a1fcccf5 | e034d1a1cb0cbd86869dda339b7eaaa875482c4b314e84848ed50141de795239 |

## Build and checks

From `clean-14/` run

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build complete.tex
cp build/complete.pdf complete.pdf
```

A second run reported all targets up to date. The active source and PDF compare byte for byte with the v25 files. The log is free of unresolved references and citations, multiply defined labels, missing characters, and overfull or underfull boxes. All 47 labels resolve in order, with 137 cross-reference uses. The 11 bibliography entries are all cited, with 12 citation uses. The PDF has 47 distinct label destinations and all 162 named link actions and one direct destination resolve. Its ten distinct external URLs agree with the source. The external [publication checks](sources-v24.md) concern the statements, editions and scope. The PDF passes `qpdf --check` and text extraction yielded no double question marks or stray control characters.

All rendered pages of v24 and the reflow of v25 were inspected. The first page is identical at the comparison resolution. The diagram, formulae, numbered results and bibliography remain legible. The two branches of the recursive comparison meet at the break between pp. 6 and 7. The proof of the reverse implication for the outputs begins on p. 8. The split in §4.2 is displayed at the foot of p. 10 and its two equations appear at the top of p. 11. The last page carries the final four references.

## Preservation

Comparing v23 with v25, only Lemma 3.5 changes among the 30 theorem, proposition, lemma, definition and corollary blocks. The transfer deduction, Example 3.3, the termination proof, the product calculation starting at the ordered replacements and continuing through compactness, the projection proving Theorem 1.4, §4.2 and all of Lemma 4.8 are byte-identical. The other example changes the justification for membership of \(a\) and clarifies which profinite words have capped length. The v24 and v25 numbered blocks agree exactly.

## Length

The source counts below are whitespace-separated fields, including TeX notation. Section counts include headings and omit the final document terminator. The approximate vertical spans are measured from successive displayed headings in units of a page's text height. The last span ends at the last line above the footer. Page breaks and displays affect these spans.

| Part | v23 fields | v24 fields | v25 fields | v23 span | v25 span |
| --- | ---: | ---: | ---: | ---: | ---: |
| Preamble and title | 72 | 73 | 73 | | |
| §1 Separation and tuples of witnesses | 1,595 | 1,713 | 1,750 | 2.29 | 2.51 |
| §2 Generating tuples at a prescribed root | 1,298 | 1,294 | 1,294 | 1.99 | 2.01 |
| §3 Computing the image | 2,877 | 2,998 | 3,031 | 4.44 | 4.75 |
| §4 Proof of the attainment theorem | 2,604 | 2,662 | 2,670 | 3.84 | 3.96 |
| §5 Uniformity and applications | 1,612 | 1,601 | 1,601 | 2.38 | 2.35 |
| Bibliography | 0 | 220 | 220 | 0 | 0.56 |
| Total including the terminator | 10,059 | 10,562 | 10,640 | | |
| PDF pages | 15 | 16 | 17 | | |

The increase from v23 is 361 fields outside the bibliography and 220 for the references. The covering remark and historical credit account for much of §1. Section 3 now contains the explanation of level-one comparison and the new induction conclusion. Section 4 explains the class-wide condition and recalls the bound. The main argument ends on p. 16. Reflow puts the last four references on p. 17.

# Separation in the Alternation Hierarchy of First-Order Logic on Words

Read the [article](main.pdf) or open the [LaTeX source](main.tex). To build it, run `./build.sh` from this directory with latexmk, pdfLaTeX and Biber installed. The script uses the local [macros](define.orgtex) and [bibliography](bib.bib). It writes intermediate files to `build/` and produces both PDFs from the same source.

**Sections I–IX contain the complete proof for first-order logic with order.** A [standalone PDF](logic-only.pdf) contains just these sections and their bibliography. The opening gives a unary example of the insertion rule. Section III states the expansion theorem. Sections IV and V derive completeness, Section VI proves closure under requests, Section VII computes a finite table of occurrences, and Section VIII gives the algorithm. Section IX derives separation and membership and explains the correspondence with quantifier alternation.

**Section X extends the result to bases of group languages.** It shows how to compute the occurrence tables needed by the same algorithm using regular languages. Section XI discusses general bases and the size of the recognizing monoid.

The [brief](brief.md) identifies the source and the [tcs-writer harness](https://github.com/michaelcadilhac/tcs-writer/tree/72c834e3cb38755985bda9aec516070f9fd87274). The [revision record](records/revisions.md) links frozen manuscripts and reviews. The [scientific record](records/science.md) gives the dependencies and supporting arguments. The starting [Markdown proof](records/insertion-quotient-proof.md) and its [earlier audit](records/audit.md) are included for comparison.

[Revision 9](records/v9/SHA256SUMS) follows a review of overloaded terminology. Compare the [previous manuscript](records/v6/main.pdf), the [repair of “expression”](records/v7/main.pdf), the [simpler cut and gap arguments](records/v8/main.pdf) and the [reviewed manuscript](records/v9/main.pdf). The [review history](records/revisions.md#revision-9) explains the final edits and the tradeoff in the gap search.

[Revision 10](records/v10/main.pdf) uses “preimage” throughout.

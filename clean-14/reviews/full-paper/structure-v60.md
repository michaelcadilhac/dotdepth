# Final review of v60

[PDF](../../versions/v60/paper.pdf) · [Source](../../versions/v60/paper.tex) · [Preserved v55](../../versions/v55/) · [References and lengths](references-v60.md) · [Scientific verification](../../science/structure-v60.md)

**The manuscript is ready for the authors’ assessment.** The two passes used the installed TCS-writing framework. One writer edited the manuscript. The [notation and diction convention](../../PROJECT-BRIEF.md#notation-and-diction) and [rule for statements and proofs](../../PROJECT-BRIEF.md#statements-proofs-and-section-openings) are now part of the project brief.

## What changed

The [first pass](notation-v56.md) uses \(\mathcal B\) for the base, \(\mathcal V_i\) for hierarchy level \(i-\tfrac12\), and \(\mathcal V,\mathcal W=\operatorname{Pol}(\mathcal V)\) independently of a hierarchy. Section 6 states exactly where independently chosen lattices suffice. Phrases such as “the data” now give way to the particular morphism, comparison, hypothesis or input that matters.

The [architect’s reconstruction and the simplifier’s recommendations](architecture-v56.md) motivated the structural pass. The [account of v57](structure-v57.md) follows each proof from its statement to its conclusion. On p. 11 the missing triple in Example 3.3 raises the question in Theorem 3.5. The next paragraph locates its proof in §5.5 and identifies the result needed for attaching a subtree. Section 3.3 explains why one edge suffices for separation, then gives the proof of Theorem 3.1 from Theorem 3.5. Several edges give covering. Place’s argument has its own §3.4.

Appending now follows the identity on the flanks that proves it. It is Lemma 4.9, followed by Approximating a cut and Splitting as Lemmas 4.10 and 4.11. All other statement numbers are unchanged. Theorem 4.12 distinguishes its immediate inclusion from the converse proved in §6. Section 5.4 completes the joint induction for the algorithm and the recognizable supersets. Section 5.5 projects away the extra component. Section 6 returns to the fixed root before deducing the deferred inclusion from a single equation.

## Independent findings and disposition

The [local revisions in v58](structure-v58.md) and the [recheck of v59](structure-v59.md) retained the structure of v57. Only pp. 26, 28 and 29 changed from v59 to v60. No page break moved in that last pass.

- **Architect.** Reconstructed the argument before reading the proofs, then approved the revised order. Confirmed the explicit reference to Theorem 3.5, the distinction between an edge index and a hierarchy level, and the project rule.
- **Scientific author.** Read the entire v57 manuscript and checked the subsequent changes and their dependencies. The statements, hypotheses, direction of the comparisons, common witnesses and uniformity claims are preserved.
- **Independent student.** Read v57 in order, including the appendices, without earlier drafts or reviews. The student initially withheld approval over Place’s syntax and reminders for returning symbols. After focused readings of v59 and v60, the same reader approved the paper for a first-year TCS doctoral student. The final three reminders identify the extra position on the old edge, the permitted child tuples and the base image.
- **Adversarial reviewer.** Independently read v57 in full, checked the 22 changed pages of v59 and rechecked the final three pages affected in v60. The pointer to §1.1 respects the authors’ preference for a results-only abstract. Section 3.4 identifies the sufficient prenex family without assuming preservation of rank. No objection remains.
- **Language editor.** Approved the notation pass, read the structural revision and checked all subsequent changes against v57. The editor confirmed the references to proofs, the choice of lattice, the induction hypotheses and the two conditions for a joint solution.

The final verdict combines complete readings of the structural revision with focused checks of the local corrections. We relied on the earlier verification of the unchanged external results.

## Production

The manuscript grew from 33 to 34 pages with the same class, fonts and margins. The [section comparison](references-v60.md#length) counts 730 additional whitespace-separated fields including LaTeX, about 3.3%. The forced page break before References was removed to keep the last paragraph of the conclusion from occupying a page on its own.

The full PDF and both standalone variants built with latexmk. All 41 numbered statements are referenced. The 70 labels, 284 reference uses, 22 citations to 13 entries, 35 links in the first-page contents and 41 bookmarks were checked. The coordinator inspected the rendered pages, including the main changes of goal and final reflow. The PDF passed qpdf checks. All 202 files in the v55 archive matched their checksums. The accepted v13 and v27 source and PDF pairs also match their archives.

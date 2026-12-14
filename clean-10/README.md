# Separation in the Alternation Hierarchy of First-Order Logic on Words

| Complete manuscript | LaTeX | When to stop |
| --- | --- | --- |
| [Counter proof](counter.pdf) | [counter.tex](counter.tex) | The computed tables admit no sequence of unresolved choices as long as the current depth limit. |
| [Upper and lower bounds](upper-lower.pdf) | [upper-lower.tex](upper-lower.tex) | The pairs obtained by insertion are exactly those that survive the current finite refinement. |

Both papers ask which images can occur above **one common first witness**. Both compute the same finite relation $\mathcal T$, construct separating sentences and extend the result to the stated bases of group languages. Each paper stands on its own. To compare the procedures, read Algorithm 1 in each paper. The [first fifteen lines](common/table-steps.tex) are identical. Sections 3 and 4 explain the main difference, and Section 7 adapts each stopping rule to paths.

## Reading the two arguments

* The counter proof uses the products and power monoids of Section 3 without a separate computation on refinements. Section 3.3 counts distinct input sets of unresolved insertions. A choice decreases one count and saves the row. The next comparison starts from the row for the middle, with a new coordinate at a lower level. Section 3.4 proves termination even though the sum of the counters can increase.
* Section 4.3 shows why every missing pair would permit another choice until the depth limit. The number of right products explains why we can still derive an input after disabling it. The algorithm only needs to count the distinct inputs.
* Appendix A.1 of the counter paper uses the level-one answer in the same tables to exclude impossible comparisons. This optional improvement also applies in the group extension. Appendix A.2 bounds the cost of a stopping test in the size of the tables already built. The bound does not cover constructing the tables, reaching the stopping depth or enumerating all subsets in the answer.
* The upper/lower proof retains the two computations of [clean-9](../clean-9/README.md). Section 3.1 excludes false pairs by finite preorders. Section 4 proves that every genuine pair eventually appears in the lower bound. Neither route relies on equality of two successive lower bounds.
* In both papers the greatest-set theorem in Section 5 explains why we can collect all the desired images while retaining the first witness. Finite approximation in this proof is distinct from enumerating refinements as an algorithmic stopping rule.

## Sources, checks and reviews

Run `./build.sh` here with TeX Live, latexmk and Biber. To build one version, pass `counter` or `upper-lower`. Each entry file includes the unchanged passages they share from [common/](common/). Compare the two entry files for the route-specific passages. The files in `build/` are disposable. Run `sha256sum -c records/current.sha256` before rebuilding, since PDF metadata can change.

Run `python3 -B records/check-examples.py` and `python3 -B records/check-counters.py` with Python 3.9 or later and assertions enabled. The [scientific record](records/science.md) describes what these checks establish. The [brief](brief.md) and [change log](records/revisions.md) give the review scope and the changes to the two manuscripts.

The independent reviews cover revisions A through D. Read the [mathematical referee](reviews/referee.md), [James](reviews/james.md), [joint Blondin–Pérez](reviews/blondin-perez.md) and the two student reports on the [counter](reviews/student-counter.md) and [upper/lower](reviews/student-upper-lower.md) proofs. The [revision E notes](records/revisions.md) describe the subsequent algorithms and appendix. There was no typesetting review.

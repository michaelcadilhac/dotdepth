# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full manuscript](main.pdf) · [Sections 1–6](logic-only.pdf) · [LaTeX source](main.tex)

Which images can occur together above a single profinite word of a given image? The finite relation $\mathcal T$ records all such choices. Section 3 computes it from two sides. A pair enters the lower bound once a finite calculation supplies its witnesses. A pair leaves the upper bound once a finite refinement rules it out. When the two sets agree, the calculation is finished.

## Reading the proof

* Sections 1–2 explain why the first witness must be shared. Theorem 5 identifies the greatest set of images obtainable at a given profinite word.
* Section 3 gives the entire algorithm. It builds the same sequence of products and power monoids for every input with the same bottom monoid and number of levels. Example 14 follows two reversals in the cyclic group of order four. Lemma 13 shows how refinements eventually exclude every false pair.
* Section 4 proves that every true pair occurs at finite depth. A strict insertion from a set $E$ decreases its number of right products. We can therefore disable that insertion when deriving its input. This argument concerns the proof alone. The computation never needs the families at individual profinite words.
* Section 5 proves Theorem 20, which supplies the greatest set above each witness while retaining the original tuple. The proof uses the same deletion argument at insertions. Finite approximation and Simon’s theorem handle limits.
* Section 6 obtains separating sentences. Section 7 extends both computations to bases satisfying the stated hypotheses on group languages and comparisons at the empty word. Section 8 lists open questions.

The stopping rule gives no useful advance bound on depth or refinement size. Agreement at two successive depths on just one side would not certify termination.

## Build and verification

Run `./build.sh` here with TeX Live, latexmk and Biber. Both editions come from the same source. The shorter edition ends after Section 6 and has its own bibliography. Intermediate files in `build/` are disposable. Check the supplied files before rebuilding with `sha256sum -c records/current.sha256`. PDF metadata can change on a rebuild.

Run `python3 -B records/check-examples.py` for the [finite examples](records/finite-checks.md). See the [brief](brief.md), [mathematical record](records/science.md) and [revision history](records/revisions.md) for the scope and provenance of the argument.

The reviews cover [mathematics](reviews/referee.md), [narrative](reviews/james.md), [precision and economy](reviews/blondin-perez.md), [first-year readability](reviews/student.md) and [layout](reviews/layout.md).

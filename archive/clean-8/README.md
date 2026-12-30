# Separation in the Alternation Hierarchy of First-Order Logic

[Full paper](main.pdf) · [First six sections](logic-only.pdf) · [LaTeX source](main.tex)

The finite output $\mathcal T$ asks which images occur together above a **single profinite word** of a prescribed image. The families $P_X(u)$ describe the proof at an individual profinite word. The algorithm computes $O(X)$, the tuples that occur somewhere.

## Reading the proof

* Sections 1 and 2 explain the common witness and the insertion rule.
* Section 3 follows the same cyclic example through two reversals. At a reversal the lower tuple stays in $N$ and the tuples above its profinite witness form a subset of $H$. This gives $N\times 2^H$. Each added coordinate retains the problem that supplied it, its level and a bound on insertion. The bare monoid would lose these distinctions.
* Section 4 proves that increasing the bound to $c(E)=|E2^H|$ in the power monoid of $H$ preserves the input set $E$ at every profinite word. It reduces correctness to Theorem 21 about attaining the greatest set.
* Section 5 proves Theorem 21 for fixed problems. The count of right products applies to the entire old tuple when repeating an insertion and to the new coordinate alone in the finite approximation lemma. Simon's factorization forests enter only in the passage to limits.
* Section 6 gives separation and sentence construction. Section 7 treats group languages and the more general bases in Theorems 32 and 33. Section 8 states the remaining questions.

The [proof proposal](../../proof-search/clean7-products.md) explains the change from [clean-7](../clean-7/main.tex). Numerical bounds cover the calls made by the algorithm. They do not encode arbitrary lists of allowed insertions.

## Build and checks

Run `./build.sh` here with TeX Live, latexmk and Biber. The script builds both editions from one source. Intermediate files in `build/` are disposable. Use `sha256sum -c records/current.sha256` to check the supplied files before rebuilding. PDF metadata can change on a rebuild.

The [brief](brief.md), [mathematical record](records/science.md), [finite checks](records/finite-checks.md) and [revision history](records/revisions.md) record the scope of the work. Run `python3 records/check-examples.py` for the finite examples.

The independent reviews through revision F cover [the argument as a whole](reviews/james.md), [precision and economy](reviews/blondin-perez.md), [a first reading](reviews/student.md), [the proof audit](reviews/referee.md) and [layout](reviews/layout.md).

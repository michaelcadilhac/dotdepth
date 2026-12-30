# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full manuscript](main.pdf) · [LaTeX](main.tex) · [Changes and review history](records/revisions.md) · [Proof search](../../proof-search/clean11-architecture.md)

Starting from [clean-11](../clean-11/main.tex), we kept Algorithm 1 on page 16 byte for byte. Its output \(\mathcal T\) records which images can occur above **one common first witness**. The input is a level and a finite morphism.

## Reading the proof

- **§3.** The upper computation excludes pairs by refining a finite morphism. The lower one produces pairs by multiplication and insertion in finite monoids. Stop at equality.
- **§4.1–4.2.** Theorem 18 lets us fill one set of a tuple while keeping the others at the same profinite word. Repeating this in the same monoid gives the greatest generated tuple, Theorem 19. Corollary 20 explains which smaller requests can be realized there.
- **§4.3–4.5.** If an insertion is missed at every depth, disabling its input preserves the premise and forces another failure one depth further. Lemma 24 excludes infinite repetition. At depth one this proves termination. Corollary 26 describes the union of the lower computations continued to arbitrary depths. Algorithm 1 can stop earlier.
- **§5.** To prove Theorem 18 at limits, approximate by finite morphisms while keeping all tuples at one prescribed profinite word unchanged. The factorization forest argument then supplies the whole set there. None of these steps requires evaluating a profinite word in the algorithm.
- **§§6–7.** The singleton requests decide ordinary separation. The extension to group languages uses the same two proofs with the additional comparisons and path languages of §7.

## Review and reproduction

The [scientific record](reviews/science.md) continues the [earlier audit](../clean-11/reviews/science.md). See the [brief](brief.md), [student scope](harness/STUDENT.md), [James](reviews/james.md), [Blondin–Pérez](reviews/blondin-perez.md), [student](reviews/student.md), [Track B](reviews/track-b.md) and [rendered page checks](reviews/breaks.md).

Run the following commands from this directory, checking the supplied PDF before rebuilding it.

~~~sh
python3 -B records/verify.py
python3 -B records/check-examples.py
./build.sh
~~~

The first script uses the adjacent clean-11 source, GNU patch, sha256sum, qpdf and pdftotext. It replays each change and checks the source, Algorithm 1 and the delivered PDF. The second checks the worked examples and a small exhaustive case at depth two. The build uses latexmk, pdfLaTeX and Biber. A new PDF can have a different digest because of its creation date.

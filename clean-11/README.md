# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full paper](main.pdf) · [LaTeX source](main.tex) · [Comparison with clean-7](records/vocabulary.md) · [Revision history](records/revisions.md)

This version starts from [clean-10, upper and lower bounds](../clean-10/upper-lower.tex). Algorithm 1 on page 16 is unchanged. It computes the pairs of an image and a set of images with a common first witness. It stops when the finite upper and lower bounds agree.

## Where the proof changes

* **Pages 17–18.** At each coordinate the tuples to insert come from a family already defined at a smaller depth. Disabling one input preserves the entire tuple at the same profinite word. Theorem 20 allows us to keep a tuple while adjoining the greatest set of tuples available above its witness.
* **Pages 19–20.** Suppose a tuple is missing at every finite stage. Take a first failing depth, then a minimal choice of enabled inputs. Deleting one input and reversing its comparison gives another failure, one depth further. Lemma 21 rules out an infinite sequence of such steps. The rows count choices during the proof only.
* **Pages 20–21.** Corollary 23 characterizes all realizable tuples at each depth. For each profinite word one tuple in the union of the computed sets is realized there and dominates every tuple realized there. This does not provide an algorithm for evaluating a family at a given profinite word.
* **Pages 32–33.** The same argument applies to a missing transition. The stricter test with the empty word gives the analogous characterization for neutral witnesses.

## Checks and records

The [scientific record](reviews/science.md) continues [the earlier record](../clean-10/records/science.md). The independent readings are [James](reviews/james.md), [Blondin–Pérez](reviews/blondin-perez.md), [student](reviews/student.md) and [Track B](reviews/track-b.md). The [rendered break check](reviews/breaks.md) is separate. See the [brief](brief.md) and the [scope of student review](harness/STUDENT.md).

From this directory, run `python3 -B records/verify.py` on the supplied files to check the hashes and replay the revisions. This requires the adjacent clean-10 sources, GNU patch, qpdf and pdftotext. Run `python3 -B records/check-examples.py` for the finite examples and the exhaustive depth-two check. These checks supplement the proofs.

Run `./build.sh` to rebuild with latexmk, pdfLaTeX and Biber. The PDF is copied from the ignored build directory to this directory. A fresh build can change the PDF hash because of the build date.

# The Alternation Hierarchy of First-Order Logic on Words is Decidable

Read the [paper](paper.pdf) or start at [paper.tex](paper.tex). The main file inputs the sections in reading order. The [source archive](paper-source.zip) contains the complete build inputs, including the unmodified LIPIcs class distributed in this repository and [references.bib](references.bib).

## Build

Run `make` from this directory with TeX Live, latexmk, pdfLaTeX and BibTeX. The target builds into `build/` and copies the completed PDF to `paper.pdf`. The draft uses the LIPIcs class with the four authors and their ORCID links, without a conference imprint.

## Reading paths

* [Introduction](introduction.tex) and [proof overview](overview.tex) start with quantifier blocks and separation.
* [Preliminaries](preliminaries.tex) and [factorization](factors.tex) develop the facts about limits from finite recognition. The [appendix](background.tex) discusses quantifier blocks, the empty word and polynomial closure.
* [Trees](trees.tex), [generation](generation.tex) and [attachment](attachment.tex) characterize the finite projections to be computed.
* [Algorithm 1](roots.tex) computes all projections using [Algorithm 2](ordinary.tex) on ordinary trees or [Algorithm 3](arbitrary.tex) on arbitrary trees. Section 8 gives the multiplication automaton used in both decisions.
* [Soundness](soundness.tex) and [finite replacement](replacement.tex) complete the proof for arbitrary trees. The [applications](applications.tex) return to separation and covering.

## Working records

The [brief](PROJECT-BRIEF.md) fixes the mathematical source and editorial conventions. See the [notation and definition inventory](inventory.md), [scientific record](science/README.md), [reading and verification record](reviews/README.md) and [original source checksums](versions/SOURCES.sha256). Intermediate snapshots in `versions/` document readings during expansion. They may include only the sections available at that point.

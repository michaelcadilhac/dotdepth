# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full paper](main.pdf) · [Logic only](logic-only.pdf) · [LaTeX](main.tex)

The paper gives a procedure for deciding whether two regular languages can be separated by a first-order sentence with a prescribed number of alternating quantifier blocks. The full edition also treats positive half-levels over group bases under the hypothesis in Section 8.2.

## Reading the proof

* **What has to be computed?** Theorem 3 asks for all pairs $(s,F)$ for which a single word of image $s$ has words of every image in $F$ above it. Example 2 separates this requirement from checking each upper image separately. Theorem 5 identifies the greatest set obtained at each word by products, limits and insertion.
* **Why do the rules suffice?** Theorem 16 reduces the question to the generators. Lemma 17 bounds the number of rounds. Lemma 18 shows how to obtain one common witness by refining a finite morphism. Lemma 19 uses this to express a closed stable submonoid as an intersection of recognizable stable submonoids. Section 4.3 applies Lemma 18 again and uses factorization forests to bound the number of preimages in a product. It is this bound that allows passage to limits.
* **What does the recursion have to preserve?** Theorem 5 gives a greatest set at each word. Lemma 13 gives the same description when we also prescribe a value at that word. Its equivalent formulation (8) asks whether all the requested values occur together above that word. Proposition 24 constructs rounds that preserve this property.
* **How are the answers computed?** Theorem 25 computes which values occur. Lemma 29 proves termination. Only at the end, in Section 7, do we take subsets. Example 30 returns to the factor monoid of Example 2. Proposition 31 and Remark 32 address the logical interpretation and the empty word.
* **What changes over a different base?** Theorems 34–36 give the hypotheses, decision results and the computation with prescribed group images. Example 37 shows why a reversed comparison alone can fail.

## What changed from clean-4

The [previous manuscript](../clean-4/main.tex) combined approximation and stabilization. Here the bound follows directly from the number of distinct right products. Approximation uses finite morphisms, and the same refinement argument supplies the two kinds of witnesses needed in the forest proof. The recognizers in Section 4 are existential. The input to the algorithm and the round bound are unchanged.

The [second pass](records/terminology.md) also gives a direct proof for letters using marked factorizations and simplifies the passage to a recognizable submonoid by fixing one word. It records the alternatives considered and which terms remain useful.

## Build and review

Run `./build.sh` with pdfLaTeX, latexmk and Biber. Both editions use the same source and bundled LIPIcs class. The shorter edition ends after Section 7 with its own references. Run `python3 records/check-examples.py` for independent finite checks.

See the [brief](brief.md), [proof record](records/science.md), [revision history](records/revisions.md), [readings](reviews/) and [checksums](records/current.sha256). Rebuilding may change PDF timestamps.

# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full manuscript](main.pdf) · [Through Section 7](logic-only.pdf) · [LaTeX](main.tex)

Given regular languages of nonempty words and a positive number of alternating quantifier blocks, the paper gives a decision procedure for separation and constructs a separating sentence when one exists. Section 8 treats positive half-levels over group bases under the hypotheses of Theorem 34.

## One insertion

At a word $h$, let $F$ be an available set of images with $F^2=F$. If $h\leq_{\mathcal V}z$ and $m$ is the image of $z$, obtain

$$
                 F\cup F\{m\}F \qquad\text{at }h^\omega.
$$

One copy of $h$ can be replaced by $z$. Multiplication at the idempotent word accounts for repetitions. When further coordinates $l$ accompany $F$, they become $l^\omega$. The word and these coordinates need no idempotence test.

* **What is obtained?** Theorem 5 identifies the greatest available set at each word. A single first witness must work for every requested image. Theorem 3 computes all such pairs.
* **Why does one insertion suffice?** Proposition 10 proves the upper bound. Lemma 15 gives a set containing the contributions of several middle values. This suffices in the forest argument of Theorem 16. Lemmas 17–19 bound the rounds and justify finite approximation.
* **How is the recursive question answered?** Proposition 24 copies a round after adding a set coordinate. The example on page 22 explains why multiplying by an old pair at the limit can recover missing images. Lemma 26 now reads the witnesses directly from Definition 14. Theorem 25 computes exact occurrences for arbitrary finite sequences of rounds at the logical levels. The bound (11) is proved where it gives the greatest set.
* **What changes for groups?** Section 8 restricts both witnesses throughout the construction to words agreeing with the empty word on the group base. Theorem 35 preserves the possible group images with regular languages.

## Research notes

The [independent proof](records/independent-proof.md) preceded the [audit of the proposed arguments](records/science.md). The [three-point example](records/cycle.md) rules out two intermediate variants in the general polynomial-closure setting. Its [enumerator](records/cycle.py) finds 546 nonempty products. The [alternative for arbitrary sets](records/alternatives.md) works too, but can discard elements of the input set. See [G6](records/science.md#g6-a-different-possible-operation) for the distinction.

The [audit checklist](records/decision.md) maps each proof obligation to its place in the paper. The [previous manuscript](../clean-5/main.tex) and this one can produce different intermediate sets. For the factor monoid in Examples 2 and 29 the number of occurring pairs goes from 95 to 119, with 430 pairs in both outputs after taking subsets.

## Reproduction

Run `./build.sh` with latexmk, pdfLaTeX and Biber to build both editions. Run `python3 records/check-examples.py` and `python3 records/cycle.py` for the finite checks. The [brief](brief.md), [revision record](records/revisions.md), [readings](reviews/) and [manifest](records/current.sha256) identify the reviewed files. Rebuilding may change PDF timestamps.

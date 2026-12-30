# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full paper](main.pdf) · [Through the logical hierarchy](logic-only.pdf) · [LaTeX](main.tex)

Given a morphism $\mu$ into a finite monoid and a positive level $j$, which sets $F$ of images occur above a single word of image $s$? Theorem 3 computes these pairs $(s,F)$. Testing the singleton cases decides separation. Theorem 1 gives a separating sentence when one exists.

## Reading the proof

* **Sections 1 and 2** introduce the pairs $\mathcal T$ and the greatest set of images above a word. Example 11 explains why computing occurrences differs from evaluating at an arbitrary profinite input.
* **Section 3** gives the finite algorithm. To test a strict insertion from $F$, first forbid insertion from this particular $F$ on the chosen edge. The number of distinct right products would drop and could never recover. Examples 13 and 14 work through two successive reversals of a comparison. The trees in the diagram specify the finite monoids and the remaining choices. Lemma 16 proves termination.
* **Section 4** defines $P_X(u)$, the family of tuples obtainable at a word. The algorithm computes $O(X)$, their union over all words. Lemma 18 justifies deletion at every word. Theorem 21 explains why the recursive test keeps the same first witness. Its one-edge instance gives the greatest set in Theorem 5.
* **Section 5** proves Theorem 21. The argument obtains the whole set at the generators. Lemma 26 and a factorization forest then let the bound survive limits of products. The finite morphism in this argument is needed only for its existence.
* **Sections 6 and 7** return to separating sentences and treat group bases. The group extension uses one regular language per tuple to retain the possible group images. The assumptions on the base are in Theorems 32 and 33.

This version uses a single input morphism throughout the trees. The separate results about arbitrary prescribed sequences of rounds remain in [clean-6](../clean-6/main.tex). The new algorithm does not require those results. No running-time improvement is claimed.

## Reproduction and review

Run `./build.sh` in this directory with latexmk, pdfLaTeX and Biber. The shorter edition is compiled from the same source, ending before the group extension. Run `python3 records/check-examples.py` for the [finite checks](records/finite-checks.md). They do not replace the proof.

[Brief](brief.md) · [Scientific record](records/science.md) · [Revisions](records/revisions.md) · [Reviews](reviews/) · [Reviewed files](records/current.sha256)

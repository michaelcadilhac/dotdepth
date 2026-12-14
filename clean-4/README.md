# Separation in the Alternation Hierarchy of First-Order Logic on Words

[Full paper](main.pdf) · [Logic only](logic-only.pdf) · [LaTeX](main.tex)

Can a sentence with a prescribed number of alternating quantifier blocks separate two regular languages? The paper gives a decision procedure for each positive level. The full edition also treats concatenation hierarchies over bases of group languages under an empty-word separation hypothesis.

## Reading the proof

1. **What must share a witness?** Sections 1–2. A pair $(s,F)$ belongs to $\mathcal T$ if one profinite word of image $s$ has words above it of every image in $F$. Example 2 shows why the first word must stay fixed. Theorem 3 asks to compute this finite relation. Theorem 5 identifies the greatest set generated at a fixed word by products, limits and insertion. Example 11 shows why limits alone miss images.
2. **What happens at a limit of products?** Sections 3–4. Reversing the comparison for insertion requires the earlier set and the image at the same word. Definition 13 retains this old value while collecting all values above that word. Theorem 16 propagates full supports from generators. Lemma 17 bounds the number of rounds and supplies clopen approximations for the factorization forest proof.
3. **How do we compute the answer?** Sections 5–7. Exact factorization lets us repeat the construction. Proposition 22 interleaves insertion rounds on different coordinates. Theorem 23 computes the resulting finite image by recursion. Lemma 27 proves termination. Only the final output takes subsets. Example 28 returns to the eight-element monoid. Proposition 29 translates the result to sentences, and Remark 30 handles the empty word.
4. **What changes with the base?** Sections 8–9. Theorem 33 specifies the extra hypotheses on the base. Theorem 34 expresses occurrences with prescribed group images by regular languages. Example 35 shows why reversing the comparison by itself can fail at the second level.

## What changed from clean-3

Theorem 3 computes $\mathcal T$. For separation we read off the singleton entries. The recursion needs the larger entries because several images must be possible above **one and the same word**. Once separation is decided positively, enumerating sentences and testing them with automata produces a separator. The algorithm no longer constructs a simultaneous family of languages $B_m$ for the morphism.

The proof keeps exact sets under multiplication and insertion. It proves that the greatest attainable set at $u$ is the full set of images above $u$. Taking subsets at the end then gives every entry of $\mathcal T$. One argument using factorization forests suffices. The bound $2^{|M|}-1$ for the outer computation can be coarser than the earlier bound. It counts rounds, not the cost of the recursive calls.

## Building and checking

Run `./build.sh` with latexmk, pdfLaTeX and Biber. Both editions use the bundled LIPIcs class and the same source. The shorter edition ends after Section 7 with its own references. Run `python3 records/check-examples.py` for independent finite checks. The scattered-subword calculation and the level-one insertion algorithm give the same 430 pairs, obtained from 95 generated pairs before taking subsets.

See the [brief](brief.md), [scientific record](records/science.md), [revision history](records/revisions.md), [independent readings](reviews/) and [previous manuscript](../clean-3/README.md).

The [checksums](records/current.sha256) identify both rendered copies, their source and the build inputs. A rebuild can change PDF timestamps.

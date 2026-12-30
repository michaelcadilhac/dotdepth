# Paperman XII · Shorter proofs and monoid notation

This update to the [previous inventory](../x1-agreement/inventory.md) follows the [brief](PROJECT-BRIEF.md) and [scientific record](science.md). Lines refer to the [revised TeX](../../paperman-xii.tex), SHA-256
`8c938717a4a67b25e212b9412dc8ebdbb964326f9700e724757fb9ebe9d8125d`.
The [baseline](baseline/paperman-xii.tex) has SHA-256 prefix `02f387d6`.

## Three passages

TeXcount text words include each statement and proof, omitting the optional theorem heading. For §6 the counts cover the two paragraphs on varying bases.

| Passage | Earlier comparison | Baseline | Revised | Revised lines |
| --- | ---: | ---: | ---: | --- |
| Lemma 2.6 | 110 | 135 | 116 | 117–124 |
| Corollary 5.1 | 159 | 188 | 154 | 270–286 |
| Varying bases | 84 | 153 | 94 | 358–360 |

* **Equal ends.** The partition uses the first $j$ word coordinates from line 62 and the $N$-component. Joining blocks with ends in one part bounds their number even after splitting blocks of length two. The first extraction retains all pieces. The second retains both contexts as the ends converge to the same limit.
* **Factors with a common idempotent limit.** The proof defines $\beta_j$ and $Q_j$ together, then fixes $m$ with $Q_m(x)=Q(x)$. The complement of $F$ is closed under products on the whole domain. The depth induction stays in $F\cap\overline{G^*}$ and returns both pieces in $\overline{G^*}$. In the ternary case the two ends put the whole node in $\overline{X^+}$. Equal ends gives the smaller-depth $p$. Eventual agreement on each coordinate gives a common idempotent limit, and the $Q_m$ equality gives the exclusion. These choices serve only in the proof.
* **Varying bases.** With a supplied finite $\eta$ satisfying $(*)$, either separation procedure suffices. With $\mathcal V$-separation and the exact class count, the algorithm enumerates onto morphisms and tests each element preimage by separation from its complement. Powering preimages gives surjectivity from the classes of idempotent profinite words to target idempotents. Equal counts give injectivity. The product of the syntactic morphisms from line 354 separates those classes. Its preimages belong to $\mathcal V$ by Boolean and quotient closure, so the same surjection gives the count required for termination.

## Notation and dependencies

* **52–78, 104–121, 270–283, 315–326.** $L$ denotes a language, including the indexed test and input languages in §§6–8. Definition 2.1 uses $M,N$ for the two structures, with $1_N\in R(1_M)$ for monoids. Theorem 2.5 uses $\beta$ from $\widehat{A^*}\times N$ to $M$ and bounds depth by $3\lvert M\rvert$. In Lemma 5.4 the substitution is $N=K_U$ and $K=K_S^n$ for the finite semigroup in Corollary 5.1. Graph pairs still have the word first. Membership of $(p_j,s)$ in $\overline{G^*}$ gives $s\in D_U(p_j)$ for attachment of the flanks.
* **289–294, 332.** Growth uses subsets $P,F,B,Q$ of a monoid $M$. Only in this lemma is $Q$ the right context. The four subsets in order are the images of $\ell,p,z,r$ in the application, where the strict enlargement still gives the bound for doubling.
* **130, 153, 161, 253–266, 305, 336–343, 356, 403.** $K_T=M^{V(T)}$ for the input morphism into $M$. Reduction bounds multiplicity by $\lvert K_S\rvert$. Generation allows $C=\lvert K_S\rvert 2^{\lvert K_S\rvert}$ even in premises. Attachment with fewer than $\lvert K_S\rvert$ existing copies uses simultaneous attachment at $n=r+1\le\lvert K_S\rvert$. After reduction and passage to the product image, both bounds use that image. The same count applies to the moved copies of each $J$.

The eight sections, ten numbered definitions, 50 labels, 84 references, illustration and three external links remain in order. Both versions have eleven pages. The ordinary radius, the general stabilization test and the applications are unchanged.

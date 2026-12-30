# Paperman XII · Multiplicity and augmentation

Proposed text for [Paperman XII](../paperman-xii.tex) at revision a30402b4, using [V1](V1.md). The numbering assumes the current theorem counters. The TeX remains unchanged.

## End of §3, immediately after Normalization

**Definition 3.4 (Multiplicity).** Two trees have the same *shape* if they are isomorphic as rooted trees with levels, edge kinds and child order. The *multiplicity* of a shape \(S\) at a vertex is the number of copies of \(S\) attached there by ordinary edges. We call \(t\in K_T\) *reduced* if, at each vertex and for each shape \(S\), the restrictions of \(t\) to these copies are pairwise distinct under the ordered identifications.

**Lemma 3.5 (Reduction).** If \(t\in K_T\) is reduced, each shape \(S\) has multiplicity at most \(N=|K_S|\) at every vertex. Given a normalized tree \(T\) and \(t\in K_T\), we can delete subtrees to obtain a reduced restriction \(t'\in K_{T'}\) such that \(t\) is a projected realization of \(T\) iff \(t'\) is a projected realization of \(T'\).

*Proof.* The restrictions are distinct elements of \(K_S\), giving the bound. For the reduction work from the leaves up. At each vertex, among subtrees attached by ordinary edges keep one copy for each shape and restriction of \(t\). A realization restricts to the remaining tree. Conversely, restore the deleted copies in reverse order, copying the profinite words from each survivor. The parent and attachment level are the same. \(\square\)

## Beginning of §6, before Formal merges

To append idempotents at the common root in the proof of soundness, we need the image of a word to determine the image of its \(\omega\)-power in \(P\).

**Lemma 6.1 (Augmentation).** If \(P\) has finitely many idempotents, there is a morphism \(\eta\) from \(A^*\) into a finite monoid, depending only on \(\mathcal V\), such that for all profinite words \(u,v\),
\[
 \eta(u)=\eta(v)\quad\Longrightarrow\quad \pi(u^\omega)=\pi(v^\omega).
\]
Given \(\mathcal V\)-separation and the exact number of idempotents of \(P\), we can compute such a morphism.

*Proof.* For each pair of distinct idempotents of \(P\), take the syntactic morphism of a language in \(\mathcal V\) distinguishing them. By quotient closure these morphisms factor through \(\pi\). Their product distinguishes the idempotents of \(P\). Apply this to \(u^\omega,v^\omega\), whose images under the product agree whenever those of \(u,v\) agree.

Enumerate finite morphisms whose individual preimages belong to \(\mathcal V\), testing membership by separation from the complement. Take successive products onto their images until the prescribed count is reached. Each image is a quotient of \(P\), and each idempotent lifts by powering. Equality of the counts thus gives injectivity on idempotents. The search terminates since the syntactic morphisms above occur by Boolean and quotient closure. \(\square\)

**Both algorithms.** Fix \(\eta\) once for the given base. For varying bases supply \(\eta\) or compute it as in Lemma 6.1. Write \(\mu,M\) for the product of the given morphism with \(\eta\) and its image. Use this \(M\) in \(K_T,N,C\).

Enumerate \(t\in K_T\) on the input tree. Copy its values to the new parents of Lemma 3.3 and reduce the extension by Lemma 3.5. If the algorithm accepts the resulting restriction, output the original \(t\) with the extra coordinate omitted. By the two lemmas the restriction is a projected realization iff \(t\) is. Every realization of the input tree gives such a \(t\) under the augmented morphism.

## Consequential edits

- Keep \(C=N2^N\) where merge premises are introduced in §4. Cite the first sentence of Lemma 3.5 in Corollary 4.7 for an arbitrary reduced \(t\).
- Delete the separation sentence at the start of §6. The ordinary edge in §7 and the bidirected edge in §8 already apply the pairs criterion.
- Keep the scope conventions for tests, ordinary sources and targets immediately after the common instructions. Begin “We understand \(T\) to be given with \(t\in K_T\).”
- In *Actual merges* keep the direct count for the lower copies at one parent. The other subtrees of a comparison need not be reduced.
- At the common root in Soundness cite Lemma 6.1. The augmented equality \(\mu(dh)=\mu(d)\) persists under multiplication on either side, so the lemma applies to \(dhy,dy\) and \(ydh,yd\).
- In §7 start directly with the reduced input and the ordinary radius. In §8 apply the modified tests to each reduced input from §6. Passing one radius test does not suffice for acceptance there. Delete the final restoration instructions in both proofs. Refer to the common reduction in §6 to conclude Theorem 3.2.

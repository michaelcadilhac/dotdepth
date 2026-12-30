# Paperman XII · Notation for the quotient by the base

Literature comparison for [Paperman XII](../paperman-xii.tex). The recommendation below is independent of [V2](V2.md).

## Notation in the literature

| Source | Object and notation |
| --- | --- |
| [Pin and Straubing, *Some results on C-varieties*, §2.2, pp. 246–249](https://www.numdam.org/item/10.1051/ita%3A2005014.pdf#page=8) | For a variety of stamps they write \(\widehat F_{\mathbf V}(A)\). The map \(\pi_{\mathbf V}\) on words extends to a surjection from \(\widehat{A^*}\) by Corollary 2.6. They keep \(\pi_{\mathbf V}(u)\) for profinite words in Proposition 2.9. |
| [Almeida and Steinberg, *Rational codes and free profinite monoids*, pp. 8–9](https://www.cmup.pt/sites/default/files/publications/RationalCodes.pdf#page=9) | They use \(\widehat{A^*}_{\mathbf V}\) for a free pro-\(\mathbf V\) monoid, alongside \(\widehat{A^*}\) for the free profinite monoid. |
| [Almeida, Klíma and Kunc, *The omega-inequality problem for concatenation hierarchies of star-free languages*, p. 3](https://arxiv.org/pdf/1601.08237#page=3) | They use \(\overline{\Omega}_A\mathbf V\) for the free pro-\(\mathbf V\) monoid and \(\widehat\varphi\) for the continuous extension of a morphism \(\varphi\) on words. |
| [Henckell, Rhodes and Steinberg, *A profinite approach to stable pairs*, §2](https://arxiv.org/pdf/math/0612497#page=2) | They write \(\widehat F_{\mathbf V}(X)\) and denote the image of a profinite word \(\gamma\) in it by \([\gamma]_{\mathbf V}\). |
| [Gehrke, Grigorieff and Pin, *A topological approach to recognition*, §§3–5, pp. 158–160](https://dept-info.labri.fr/~gavoille/article/AGKMS10b.pdf#page=181) | For a Boolean algebra \(\mathcal L\) closed under quotients, they distinguish the syntactic monoid \(M_{\mathcal L}\) of finite-word classes from its completion for the uniformity determined by \(\mathcal L\). For regular languages this completion is the profinite monoid attached to the algebra. This is the setting closest to XII. |
| [Ayyer, Schilling, Steinberg and Thiéry, *Directed nonabelian sandpile models on trees*, p. 19](https://arxiv.org/pdf/1305.1697#page=19) | \(E(M)\) denotes the set of idempotents of a monoid \(M\). |

## Recommendation for XII

The base \(\mathcal V\) is a quotienting Boolean algebra on the given alphabet. The note does not assume that a pseudovariety of finite monoids or a variety of stamps has been supplied. Use the completion notation of Almeida and Steinberg with a language algebra as subscript, defining the quotient explicitly. This adapts their convention to the fixed alphabet. No freeness assertion is needed.

> Fix a quotienting Boolean algebra \(\mathcal V\) of regular languages over \(A\). Write
> \[
> \pi\colon\widehat{A^*}\twoheadrightarrow\widehat{A^*}_{\mathcal V}
> \]
> for the quotient by agreement on \(\mathcal V\).

In Theorem 1.1 and Augmentation write “if \(\widehat{A^*}_{\mathcal V}\) has finitely many idempotents”. Use \(\pi(u)\) in calculations and keep \([u]_i\) for the sets of representatives used in cut lifting. Keep \(\mu\) for the finite morphism of the computation and \(\eta\) for the extra finite coordinate in V2. In prose “the base quotient” suffices after the declaration. There is little use for an additional symbol for the idempotent set in this note.

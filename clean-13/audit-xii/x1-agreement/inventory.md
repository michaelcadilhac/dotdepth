# Paperman XII · Factorization and agreement

This update to the [previous inventory](../terminology/inventory.md) follows the [brief](PROJECT-BRIEF.md), [X1](../X1.md) and [scientific record](science.md). Lines refer to the [revised TeX](../../paperman-xii.tex), SHA-256
`02f387d654cb6ac1f80b220fe0fa1ba3e1214f3e40cf55edf49f53fa22b8f7c1`.
The [baseline](baseline/paperman-xii.tex) has SHA-256 prefix `ea7453e3`.

## Factors and generation

| Lines | Definition and use |
| --- | --- |
| 62–64, 104, 117–125, 233 | The enumeration $\alpha_i$ fixes the word coordinates for convergence, Equal ends and Splitting. A factor and both contexts lie in $\widehat{A^*}\times L$ for a finite monoid $L$. With $L$ trivial these are word factors. Equal ends partitions $X$ by the first $j$ word coordinates and the finite component. |
| 36, 68–71, 165–180, 204 | The graph of a map to $\mathcal P(K)$ has its argument first. Closedness is separate from the relational morphism conditions. Generation starts with the ordinary arrow into $\mathcal P(K_T)$. Lemma 4.2 uses `\relto` for $D_T$ and proves both relational morphism assertions. Graph pairs $(u,t)$ include the unit, diagonal letters and merge pairs $(h,g)$. The premise $(t,e,e')$ and output $g=(t,eme')$ have only finite entries. |
| 106–114, 272–287 | Theorem 2.5 takes $\beta$ on the product and defines depth on $\overline{G^*}$. In Corollary 5.1 the maps $R,Q$ may have empty values and satisfy opposite product inclusions. The proof alone uses $\beta_j$ and fixes $m$ for $Q_m$. The complement of $F$ is closed under products in the whole product, giving the entry condition of Equal ends. Induction on factors in $F\cap\overline{G^*}$ keeps both $p,z$ in $\overline{G^*}$. |
| 300–334, 401 | For a singleton root block, Lemma 5.3 identifies $\overline{G^*}$ with the graph of $D_U$. In Lemma 5.4, $L=K_U$ and $K=K_S^n$. Both maps take $(v,s)$ on the whole product. The finite tuple $(s,b)$ keeps its order. Detachment makes $Q$ empty off the graph. A generator factor projects to a word factor. Otherwise $(p_j,s)\in\overline{G^*}$ gives $s\in D_U(p_j)$ for joint attachment of the flanks. Lemma 6.5 still uses the graph equality for substitution. |

## Agreement and finite tests

| Lines | Definition and use |
| --- | --- |
| 52–66, 81–87, 135–136, 473–477, 560–566 | Agreement means membership in the same language closures. It is the equivalence induced by the lattice preorder and coincides with the preorder for the Boolean base. Theorem 1.1 counts classes among idempotent profinite words. Theorem 3.2, Corollary 7.2 and the applications retain its hypotheses. Lifting uses agreement of $(\omega+1)$-powers at level one, then powers to obtain agreement of $\omega$-powers. |
| 349–358 | For the fixed base choose one language per pair of distinct classes of idempotent profinite words. This gives a product $\eta$ of syntactic morphisms. The empty product is trivial. Condition $(*)$ concerns $\omega$-powers. Normalize and reduce before trying all lifts to the product image. Subsequent bounds use this image. |
| 360–362, 384–391 | For varying bases a supplied $\eta$ satisfying $(*)$ works with either separation procedure. With $\mathcal V$-separation and the exact class count, enumerate onto morphisms with that many target idempotents and test each element preimage against its complement. Recognition makes the map on classes well defined. Powering preimages gives surjectivity onto the idempotents, so equal counts suffice. Boolean combinations of two-sided quotients justify membership for the syntactic product, which distinguishes the classes and attains the count. |
| 407, 417, 427–430, 455–461 | Lemma 6.5 uses $h\le_1 z$ and $h\equiv_{\mathcal V}z$ for the two oracles. Soundness uses agreement of contextual $(\omega+1)$-powers. For each affected subtree the two words given by inseparability lead to the hypothesis of Lifting. At the common root we apply $(*)$ in both rotations. Absorption of $h$ after $(ydh)^\omega$ and rotation of the powers are equalities of profinite words. |

The depths, finite coordinates $\beta_j$, limits and generation witnesses serve only in proofs. The ordinary radius in §7 and the rejection and stabilization tests in §8 are unchanged. All 84 internal references resolve among the original 50 labels. The two added references point to Lemma 5.3 and $(*)$. Both versions have eleven pages. The eight sections, ten numbered definitions, illustration and three external links retain their order and scope.

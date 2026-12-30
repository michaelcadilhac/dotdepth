# Paperman XII · From generation to finite tests

This continues the [augmentation inventory](../augmentation-lemma/inventory.md) under the [brief](PROJECT-BRIEF.md) and [scientific record](science.md). The [baseline](baseline/paperman-xii.tex) has SHA-256 prefix `f05929ba`. The [first inventory](reviewed/inventory.md) is preserved. Until the final section, line numbers refer to the [TeX as first read](reviewed/paperman-xii.tex), SHA-256
`6fc33307f80301146f8b213136d631bc42a1e96bf8962f584aa1e302135fc70d`.

## Inputs and generation

* **§6.1, lines 347–356.** Normalize once, then reduce each full map separately. For a reduced map $t$ on the normalized tree, Lemma 4.2 and Corollary 4.7 give the criterion $t\in D_T(u)$ for some profinite word $u$. The singleton root block permits Lemma 5.3. The finite component of approximating products stabilizes at $t$, and the empty product is allowed. A merge uses a single idempotent $h$ for the premise $p$ and generation of the middle above $h$. Separate comparisons may yield different premise roots. Idempotence of $p$ gives their common idempotent image, used for the insertions in Lemma 6.10.
* **Lemma 6.1 and lines 357–377.** The assertion, proof and fixed and varying base qualifications are unchanged. Each lift is a map into the product image with first coordinate the reduced map. For the tests only, $\mu,M,t$ denote the product morphism, its image and one such lift. This $M$ determines $K_S$, $|K_S|$ and $C$. One successful lift retains the full normalized map, including any deleted original vertices. The output consists of the restrictions of these full maps to the original vertices.

## Tests, completeness and soundness

* **Definitions 6.2–6.4, lines 381–399.** Formal merges specify finite data. Actuality also needs $h$. Substitution of premise languages defines $L_t(E)$ for a set $E$ of formal merges. Tree maps $f\colon U\to T$ pull a projection back to $t\circ f$. Test targets are normalized, rooted at zero and bounded in multiplicity. Ordinary sources for soundness are normalized, rooted at zero and unrestricted in multiplicity. Definition 6.3 also covers positive roots for Definition 8.2. At each possible image $a$ of an affected child, the comparison $q$ uses $m[a]$ and the higher subtrees of $a$. For $j>1$ the copied premise root supplies the lower comparison of Lemma 2.3. This construction uses only finite data.
* **Definition 6.5 and Lemma 6.6, lines 401–421.** Dependencies include all test languages, hence also $L_p(E)$ at level one. Root duplication lowers the total unused multiplicity, irrespective of orders. Each language depends on the intersection of $E$ with a computable finite set, is regular for arbitrary $E$ and can be computed for finite $E$. Substitution and inseparability are monotone. At radius $n\ge1$ take all merges within $n$ steps for $E_0$. Use either supplied procedure on $L_p(E_r),L_q(E_r)$ in that order at level one, and nonemptiness at higher levels. Round $r+1$ tests on $E_r$, so the query reads $E_{n-1}$.
* **Lemmas 6.7–6.8, lines 423–442.** The unused sum also governs substitution for the families $F_b$ of actual merges. Singleton-root invariance comes from the proof of Lemma 4.2. Actual witnesses give generated comparisons and level-one inseparability. Monotonicity gives survival by distance, with $F_\infty$ used in the proof. Lemma 8.6 uses finite $b$.
* **Definition 6.9 and Lemma 6.10, lines 444–491.** Costs enter the rank recursion on maps. The run-in heading at line 471 locates the computation of $r(f)$ from $f,k,\mu$ over every formal merge and every affected occurrence, independently of passage, $E_0,t,w$. Soundness at $r\ge r(f)$ gives the required projection and one root for all contexts. Condition $(*)$ applies to each image-preserving insertion and its rotation.

## Algorithms and references

* **Theorem 7.1 and Corollary 7.2, lines 493–508.** The input consists of any ordinary comparison tree and a finite morphism under Theorem 1.1, uniformly in $k\ge1$. On each reduced lift choose $n=r(\mathrm{id}_T)+1$. Generation implies survival. A word at $E_{n-1}$ gives a realization at the identity by Lemma 6.10. Theorem 7.1 returns all projections for the input morphism. On one ordinary $k$-edge Lemma 2.2 tests inseparability by intersection of the returned pairs with $P\times Q$, the accepting sets in input order.
* **§8, lines 512 and 581.** The opening identifies the reduced map under the product morphism and the decision procedure points to §6.1. The modified tests include replacement dependencies, check failure at $E_{n-1}$ and success at stabilization. Modified thresholds and the finite passing family are used only in the proof. All other text in §8 and all text through §5 match the baseline.

The new labels are `sec:reduction` and `lem:effective`. All 102 internal references resolve among 53 distinct labels.

In the [PDF as first read](reviewed/paperman-xii.pdf#page=6) at `5de99747` the test definitions occupy page 7, Lemma 6.6 starts page 8 and the computation of $r(f)$ appears on page 9. The ordinary procedure crosses the break before page 10. The last seven lines of §8 occupy page 12.

## Local revision after the first reading

The [final TeX](../../paperman-xii.tex) has SHA-256 `9bb218b094696b85abf06bc2d94649999b30676a7277247f3151bc32217b81c7`.

* Line 352 makes explicit that the product in $K_T$ uses the finite components of the generators of Lemma 5.3. At line 398 Definition 6.4 fixes a computable rule for ordering the children and choosing the surviving copies in each comparison. The orders and matchings enumerated for formal merges in Lemma 6.6 are unchanged.
* Lines 493–510 give §7 the same decision heading as §8. The radius is unchanged. A full map succeeds if some lift passes. The return instruction now gives the set of restrictions to the original vertices directly. This replaces one reference to §6.1, which remains cited at line 582. All 101 references resolve among the same 53 labels.
* In the intermediate rendering at `1c111a85` the heading of §7 remained on page 9. A page break before the heading puts all of §7 on [page 10 of the final PDF](../../paperman-xii.pdf#page=10) at `aed8b1dd`. I checked pages 6–12. The procedure for arbitrary trees ends page 11 and the proof of Theorem 3.2 starts page 12.

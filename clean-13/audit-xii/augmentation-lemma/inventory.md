# Paperman XII · Decision problem and augmentation

This continues the [previous inventory](../concise/inventory.md) and [normalization check](../normalize-first/science.md) under the [brief](PROJECT-BRIEF.md) and [scientific record](science.md). Lines refer to the [revised TeX](../../paperman-xii.tex), SHA-256
`f05929ba9124566ad52abc6aeb1450a528027f5e83cf3b7eb138343a4eef8386`.
The [baseline](baseline/paperman-xii.tex) has SHA-256 prefix `c9fc4881`.

* **347–350.** Theorem 3.2 asks for all projected realizations. The decision problem asks whether a reduced $t\in K_T$ is $\mu\circ\xi$ for a realization of a normalized tree rooted at level zero. Normalize the input once and reduce each full map separately. A positive answer retains the full map, including values on any deleted original vertices. The output is the set of restrictions to the original vertices.
* **352–357, 437–440, 467–471.** Lemma 6.9 appends idempotents to form a common root. For $h^2=h$ and $\mu(dh)=\mu(d)$ the two applications of $(*)$ give agreement of the contextual $(\omega+1)$-powers needed in Lemma 2.3. Condition $(*)$ itself concerns $\omega$-powers of arbitrary profinite words with equal images.
* **359–372.** Lemma 6.1 fixes one finite $\eta$ per base. Given any such $\eta$, compute the image of $(\mu,\eta)$ and test all maps on the same tree into this image with first coordinate $t$. Reduction persists and one success suffices. For varying bases a supplied $\eta$ works with either separation procedure. Computing one by enumeration uses $\mathcal V$-separation and the exact number of agreement classes of idempotent profinite words. The proof retains both the surjection by powering preimages and the existence of a qualifying syntactic product.
* **374, 477, 492, 561.** From the application of Lemma 6.1 onward, $\mu,M$ denote the product and its image for the tests, including the bounds on each tree. Both algorithms still receive reduced maps. Their stopping rules are unchanged.

Only the opening of §6 changed. Formal merges through Soundness now carry numbers 6.2–6.9. The text from Formal merges through §8 is identical to the baseline.

## Local recheck

The first revision, SHA-256 `3f4aa1809ecf9db841111a56fba798f85394492f5744c7a06c127497478e80d9`, had 91 internal references. The shorter wording changes only lines 350, 353 and 360. The output still uses the full maps. The motivation states sufficiency of $(*)$ and leaves the insertion formula at lines 469–471. The lemma names the product image explicitly and retains the first-coordinate condition and the test for a positive answer. The proof and varying-base qualifications are unchanged. One repeated reference to $(*)$ was removed. All 90 references resolve among the same 51 labels.

In the [revised PDF](../../paperman-xii.pdf#page=6) at `7718c5cb`, the statement and proof of Lemma 6.1 fit on page 6. Page 7 starts with the product image convention. The document remains eleven pages.

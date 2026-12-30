# Paperman XII · Reduction to an augmented morphism

The [baseline](baseline/paperman-xii.tex) is c9fc4881. Keep the [normalization and output argument](../normalize-first/science.md). For a normalized tree $T$ rooted at zero, a finite morphism $\mu$ and a reduced $t\in K_T$, decide whether $t=\mu\circ\xi$ for some realization $\xi$ of $T$.

Fix a coordinate $\eta$ satisfying $(*)$ for all profinite words. Compute the image of $(\mu,\eta)$ by closing the unit and letter images under products. The product satisfies $(*)$. On the same tree try all maps into this image with first coordinate $t$. Every lift is reduced since equality of restrictions projects to equality under $\mu$. A realization gives a successful lift by applying the product. Conversely forget the second coordinate. Thus one success suffices and an empty list fails. Both [procedures](../x1-agreement/science.md#decisions-and-examples) use the product image in $K_S$, $|K_S|$ and $C$. Output the successful full normalized candidates restricted to the original vertices.

The [finite-coordinate proof](../x1-agreement/science.md#finite-data-and-the-varying-base-search) fixes $\eta$ once per base. For varying bases either oracle suffices with supplied $\eta$. The exact-count search uses base separation to test each fibre against its complement. Passing maps respect agreement and powering preimages gives the surjection onto idempotents. Equal counts imply injectivity there. The distinguishing syntactic product onto its own image qualifies by Boolean and quotient closure.

The [common-root calculation](../x1-agreement/science.md#level-one-and-soundness-under-tree-maps) uses $(*)$ twice when $h^2=h$ and $\mu(dh)=\mu(d)$, giving $(dhy)^{\omega+1}\equiv_{\mathcal V}(dy)^{\omega+1}$. Equal images alone need not give agreement of $(\omega+1)$-powers. For group languages the trivial morphism satisfies $(*)$, yet parity distinguishes $a^{\omega+1}$ from $\varepsilon$.

## First integrated check

The first pass used source 3f4aa180 and PDF 1b3f7aa5. The references to Lemma 6.1 and the renumbered results through Lemma 6.9 resolved correctly.

Lines 347–374 implement the reduction above for Theorem 3.2, including recovery of the full output by Lemmas 3.3 and 3.5. Lemma 6.1 gives existence for the fixed base, both oracle choices with supplied $\eta$, and effective search with base separation and the exact count. Lemma 6.9 applies $(*)$ to $dhy,dy$ and $ydh,yd$ at lines 469–471, giving the contextual agreement required for lifting in Lemma 2.3.

The product image governs every multiplicity bound in §§6–8. Definition 6.5 and Lemmas 6.6 and 6.9 allow either oracle at level one. The ordinary test uses the identity map, and the modified test changes only the higher comparisons. Both decide the lifted queries. No scientific issue remains in the [approved scope](PROJECT-BRIEF.md).

## Final check

The [patch](paperman-xii.diff) reproduces the [source](../../paperman-xii.tex) at f05929ba. The [PDF](../../paperman-xii.pdf) at 7718c5cb contains all three changes on page 6. Only lines 350, 353 and 360 changed after the first pass.

Line 350 still tests the reduced restriction and returns the successful full map restricted to the original vertices. Line 353 refers specifically to the common-root insertions of Lemma 6.9. There $h=v_a^\omega$ and $\mu(dh)=\mu(d)$ in every left context, so the calculation at lines 469–471 applies for every right context. Line 360 preserves reducedness and the existential test over the product image, including the empty case. Both algorithms and the effectiveness qualifications stand.

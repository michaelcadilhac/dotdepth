# Complete proof v20 · verification of the product argument

**Verdict.** The frozen v20 implementation establishes Lemma 3.5 with the two stated recursive guarantees. It preserves the researcher complete-proof standard, with no open mathematical issue from this change. This is the scientific assessment of the implementation.

| Frozen item | SHA-256 |
| --- | --- |
| [Source](../versions/v20/complete.tex) | dadc53b62322ea34430cbccbddbb41bea51378aea52be8c42e3ee09ff84404e0 |
| [PDF](../versions/v20/complete.pdf) | 48621279392264d6fdb62735dac942ff2e54fae63ff540cf24a55e2c99ea53df |

Both hashes match the active files. I compared the entire source with the [reviewed v18 baseline](complete-v18.md) and checked the implementation against the [preimplementation derivation](product-v19.md). The v19 working snapshot was outside this comparison. Only §3.4 changed. All 30 statement blocks and the 47 labels are unchanged and the references resolve. Of the 15 pages, only pp. 8–10 differ in a page-by-page raster comparison. I inspected those pages. The restriction continues across pp. 8–9, the displayed equalities preserve the order of all factors and §4.1 now begins on p. 10 with Lemma 4.2 and its proof together.

## Verification of §3.4

Write $F(s)=\pi(s)^{\omega+1}$. The [augmented morphism](../versions/v20/complete.tex#L236-L281) records $\delta$. Thus equal $\mu$-images imply equal $\delta$-images of idempotent powers and hence equal $\pi$-images of those powers by Lemma 1.7. The product calculation uses this implication once for the whole product and once per merge occurrence.

1. [Restriction and reconstruction](../versions/v20/complete.tex#L761-L828). Each successful merge contributes the trace of the neighborhood for its premise $p$ on $T^+$ intersected with the root class of $p_0$. Deletion keeps the entire premise fiber inside the intersection. The two outer sets have equal $F$-images, so the restriction preserves coverage and (2) for arbitrary independent answers. The resulting trace has idempotent image $p_0$. For a chosen contribution at position $j$, (2) supplies $v'_j$ generating $p$ with $F(v'_j)=F(w_j)$. [Lemma 3.7](../versions/v20/complete.tex#L662-L752) supplies a rooted output $(h_j,g_j)$ from this same premise even if the middle changes. Thus [Lemma 2.5](../versions/v20/complete.tex#L461-L478) gives $g_j\in D_T(v_j)$ and $\pi(v_j)=F(w_j)$ for $v_j=v'_jh_j$. For diagonal letters $v_j=w_j$. Ordered products give $t\in D_T(v)$.
2. [Full products](../versions/v20/complete.tex#L830-L841). The merge preserves its premise's root entry. By deletion $\mu(v_j)=(g_j)_0=p_0$, and the restriction gives $\mu(w_j)=p_0$. Equality for letters is immediate. Therefore $\mu(v)=\mu(w)$ and the first application yields $\pi(v^\omega)=\pi(w^\omega)$. This gives $F(v)=\pi(w^\omega v)$ without assuming idempotence of the full finite image.
3. [One shift at each merge](../versions/v20/complete.tex#L843-L867). In the fixed word $w=xay$, the already replaced prefix is $x=w_1\cdots w_{j-1}$, the current factor $a=w_j$ and the original suffix $y=w_{j+1}\cdots w_d$. With $f=a^\omega$, recovery gives $\pi(v_j)=\pi(af)$ and idempotence of $\mu(a)$ gives $\mu(af)=\mu(a)$. The second application gives $E=\pi((yxa)^\omega)=\pi((yxaf)^\omega)$. Since $(yxaf)^n f=(yxaf)^n$ for $n\ge1$, continuity gives $E\pi(f)=E$. The displayed factorial limit yields $w^\omega xa=xa(yxa)^\omega$. Thus

   $$
   \pi(w^\omega xv_j)=\pi(xa)E\pi(f)=\pi(xa)E=\pi(w^\omega xa).
   $$

   The manuscript explicitly multiplies this equality on the right by $\pi(v_{j+1}\cdots v_d)$. This is exactly the [left-to-right sequence of equalities](product-v19.md#comparing-the-two-products), ending at $\pi(w^\omega w)=F(w)$. It needs no equality of unprojected idempotents or general identity in arbitrary contexts.
4. [Limits](../versions/v20/complete.tex#L869-L875). The variable $u$ is bound afresh over $L$. The closed fiber has compact $F$-image in Hausdorff $P$, so the inclusion just proved extends by continuity to $\overline L$. [Coverage](../versions/v20/complete.tex#L798-L808) gives the converse by approximating generator roots and using eventual constancy of the finite tuple. Empty fibers force empty answers. The empty sequence witnesses the unit, and empty factors, prefixes and suffixes satisfy the same equations with the unit. The empty alphabet has only the unit and allows no increase.

## Consequences and limits of this check

The [recursive calls](../versions/v20/complete.tex#L581-L652), the comparison with either oracle at level one, the higher test of $(m,p)$ and the extra requests for substitution retain the same hypotheses and termination argument. The proof requires no computation in $P$. [Example 3.4](../versions/v20/complete.tex#L530-L544) still separates generation from realization. [Example 3.8](../versions/v20/complete.tex#L877-L911) retains $a$ in the restricted trace with the power witnessed at $ah$, while $a$ itself cannot generate the tuple. The [matrix-unit example](powers-v17.md#omitting-the-intersection) still concerns omission for arbitrary recursive answers. It establishes no minimality property.

[Attainment](../versions/v20/complete.tex#L913-L1309) uses the semantic graphs independently of this substitution. Thus [input-tree completeness and projection](../versions/v20/complete.tex#L493-L528) and [transfer by the single-edge test](../versions/v20/complete.tex#L178-L190) remain valid. [Section 5](../versions/v20/complete.tex#L1311-L1540) uses the same finite $\delta$ data or exact count with base separation. The group, extension, finite-algebra, join, piecewise testable and commutative regular applications require no additional input. The [external evidence and its limits](../reviews/complete-proof/sources-v17.md) carry over, including the local monoid convention and the prior limitation on historical attribution. No new external theorem or independent review of the cited proofs was needed.

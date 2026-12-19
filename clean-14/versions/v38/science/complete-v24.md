# Complete proof v24 · scientific implementation check

**Verdict.** The revised proof establishes the stronger Lemma 3.5, direct substitution and the covering consequence under the full hypotheses of Theorem 1.1. I found no remaining mathematical step in this revision. Two local clarifications below would make the scope of the claims explicit.

| Frozen item | SHA-256 |
| --- | --- |
| [Source](../versions/v24/complete.tex) | c787c29d87e0826caf38c4166bae7b6a7e3d59be45d72ef5d1973b67ee19f507 |
| [PDF](../versions/v24/complete.pdf) | 45e4b261688741904964c52cbe5fac9fab0c6cab8e60991691bfd31ad8a514d0 |

I compared the implementation with [v23](complete-v23.md) and the [prior justification and author's notes](revision-v24.md), following changed claims through their uses. I read all 16 rendered pages. The 47 labels and the numbering of the statements are preserved. The new remark is unnumbered. References resolve and the page breaks preserve the arguments. The previous scientific checks and their stated limits continue to apply to unchanged arguments.

## Covering and common witnesses

The [remark](../versions/v24/complete.tex#L199-L229) uses the [bounded lattice and clopen facts](../versions/v24/complete.tex#L87-L131) correctly. A member whose closure contains the common witness $u$ must meet every $Y_i$. In the converse each $u$ has its own index $i$ and a finite intersection of tests excluding $\overline{Y_i}$. Compactness of $\overline X$ then gives the cover. One product recognizer onto its image and $n$ separate input edges test the required simultaneous assignment by Theorem 1.4. Independent pair tests could lose $u$. An empty $Y_i$ allows $A^*$, empty $X$ allows the empty cover, and for $n=0$ the tree is a single vertex whose test reports failure precisely for nonempty $X$. Repetitions and the empty alphabet cause no exception. This decides existence under either separation alternative, without a covering oracle.

**Clarification 1.** At lines 200–201 say explicitly that finite idempotent index is assumed along with either separation hypothesis. Theorem 1.4 invokes the full hypotheses. The standing assumption begins only at [line 300](../versions/v24/complete.tex#L300).

## Neighborhoods, comparison and substitution

The [new statement and motivation](../versions/v24/complete.tex#L571-L626) correctly use $F(s)=\pi(s)^{\omega+1}$. The group and aperiodic identities follow coordinatewise and impose no dichotomy on $P$. Inseparability by either class gives agreement on $\mathcal V$. Applying (2) separately recovers generating roots of $p,m$ with equal $F$-values. [Lemma 3.7](../versions/v24/complete.tex#L711-L801) fixes the edge, position and premise, permitting a changed middle. The higher comparison retains the order $(m,p)$. The [recursive calls](../versions/v24/complete.tex#L628-L701) still include the neighborhoods on $T^+$ at higher levels and the same termination proof applies.

**Clarification 2.** At lines 601–603 identify “the two roots” as those generating $p$ and $m$. The preceding appending calculation also mentions $h,v,vh$. The proof of Lemma 3.7 uses the intended pair.

- [Construction and coverage](../versions/v24/complete.tex#L809-L852). Every independent answer for $p$ lies in the prescribed root class. Every contribution to $g$ has image $g_0$, with $g_0=p_0=p_0^2$ for a merge. Thus each sequence giving $t$ contributes only words of image $t_0$, including the empty sequence for the unit. Clopenness extends this to $C$. The trace of each chosen answer is dense in it. Actual generators, finite products and their limits are covered, since the finite tuple coordinate eventually agrees. The direct regular substitution is effective.
- [Recovery and powers](../versions/v24/complete.tex#L854-L920). For a merge, (2) recovers $v'_j$ generating the same $p$ used at $h_j$, so appending gives $v_j=v'_jh_j$ with $\pi(v_j)=F(w_j)$. Letters are unchanged. Deletion and the new inclusion give $\mu(v_j)=\mu(w_j)$ throughout. This records the whole product's idempotent power. In the [ordered replacement](product-v19.md#comparing-the-two-products), $\mu(af)=\mu(a)$ for $f=a^\omega$ records the shifted power too. Right absorption uses the original suffix $y$ in $yxa$ and the unreplaced suffix $v_{j+1}\cdots v_d$ after the equality. Empty factors obey the same identities. Compactness of the exact fiber's power image and coverage give (2) in both directions. Empty fibers force empty answers.
- [Example 3.3](../versions/v24/complete.tex#L548-L562) is unchanged. In [Example 3.8](../versions/v24/complete.tex#L922-L956), coverage puts $a$ in the trace for $p$. It has the required content but the singleton test excludes generation of $t$ at $a$. Appending gives $t$ at $ah$ with $F(ah)=F(a)$. The [matrix-unit obstruction](powers-v17.md#omitting-the-intersection) allowed an extra class of image $e_{12}$ for a premise with root entry $0$. This violates the strengthened hypothesis.

## Further dependencies

The [motivation for Definition 4.5](../versions/v24/complete.tex#L1121-L1143) matches the [factor lists](../versions/v24/complete.tex#L1179-L1199). A left shortcut extends to $xbw$ in the class of $vbw$. The [two expansion cases](../versions/v24/complete.tex#L1273-L1285) distinguish class-wide exclusions for $r=n$ from exact induction at $v$ for $r>n$. Attainment remains independent of substitution.

[Projection](../versions/v24/complete.tex#L958-L965) preserves the realizing words. [Section 5](../versions/v24/complete.tex#L1370-L1594) retains uniform access to $\delta$ and either separation procedure, the stronger base separation input for the exact-count shortcut and the separate group-base covering inputs. No computation in $P$ has been added.

The [historical credit](../versions/v24/complete.tex#L140-L145) agrees with the [publication evidence](../reviews/complete-proof/sources-v24.md). The [future introduction](place-introduction-v24.md) fixes the shape, depth levels and vertex images before taking a single convergent subsequence of simultaneous assignments. This comparison supplies no algorithm for varying trees. The proof makes no such attribution. I used the supplied checks of external statements and pinpoints, without independently auditing the cited proofs. Tilson's precise historical unit convention remains unverified and the manuscript defines its own.

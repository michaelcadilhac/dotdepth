# Paperman XII · Lifting and the common limit

This [expert-note check](PROJECT-BRIEF.md) continues the [scientific record](../ordinary-direct/science.md) and [inventory](../ordinary-direct/inventory.md). The [baseline](baseline/paperman-xii.tex) has SHA-256 prefix `1acdd71db1dc`. The two moves leave the hypotheses, witnesses and computations unchanged.

## Dependencies before editing

**After Equal ends.** [Corollary 5.1 and its proof](baseline/paperman-xii.tex#L270) can move intact to §2 as Corollary 2.7. Definition 2.1 supplies closed graphs. Factors, Theorem 2.5 and Lemma 2.6 already use $\widehat{A^*}\times N$. In the [two-map proof](../two-map/science.md#two-maps) take this entire product as domain, allowing empty values and arbitrary contexts. Only the depth induction is restricted to factors of $x$ in $\overline{G^*}$ failing inclusion in $Q_m$. At a ternary node the smaller-depth set $X$ with the prescribed finite image is closed. The two ends and the approximants of the middle put the whole node in $\overline{X^+}$. Product closure of the complement of the failure set gives the hypothesis of [Equal ends](../equal-ends/science.md#equal-ends) for every factorization. The common idempotent is obtained by simultaneous limits as $j$ increases. At fixed precision $m$ the eventual common value of $Q_m$ contains both $R(p_j)$ and $Q(h)$, as required.

**Before Generation.** In one realization the two ordinary $i$-edges to copies of $S$ give $h\le_i u,v$ at the same parent $h=h^2$. For $i>1$ and $z\le_{i-1}h$, Lemma 2.3 at $h$ and product compatibility give $h\le_i hzh\le_i uzv$. Equal images alone cannot identify that parent. Over $\{a,b\}$ the trivial morphism identifies $a^\omega$ and $b^\omega$, distinguished by $A^*aA^*$. The [generation rule](baseline/paperman-xii.tex#L173) requires $h\le_i z$ at every level, giving $h=h^3\le_i uzv$ directly and implying $z\equiv_{i-1}h$ for $i>1$. In [recovery](../ordinary-direct/science.md#the-realization-for-one-branch-and-the-contextual-identity) the premise root $v'$ need not be idempotent. Lifting there uses $z\le_{j-1}v'$ for $j>1$ or agreement of the $(\omega+1)$-powers on $\mathcal V$ at level one.

**Opening of §5.** [Failure of attachment](baseline/paperman-xii.tex#L311) uses the corollary with $N=K_U$, $K=K_S^n$ and the closed generators of the graph, after excluding failure at a generator dividing $x$. For $2n\le C$ the alternatives are duplication of another shape or failure for $2n$ copies at a factor. [Strict enlargement of setwise factors](../levels-and-cuts/science.md#growth-and-failure-of-attachment) bounds successive doublings. These limits and factors are proof witnesses.

## First reading

The [patch](reading/changes.diff) at `529cc82d5a30` applied with zero fuzz reproduces the [source](reading/paperman-xii.tex) at `0af35fc99ed9` byte for byte. All 166 internal references resolve among 68 unique labels. I checked the affected numbering and formulas on pages 2–7 and 9 of the [PDF](reading/paperman-xii.pdf) at `b354737b7fd6`.

* [Lines 124–142](reading/paperman-xii.tex#L124) introduce the local generator hypothesis and reproduce the entire corollary and proof verbatim. Corollary 2.7 follows Lemma 2.6. Its final line on page 3 completes the inclusion before §3.
* [Lines 179–181](reading/paperman-xii.tex#L179) give the shared parent, the specialization of Lemma 2.3 and the stronger comparison of Definition 4.1 in that order. Lemma 4.2 still uses the direct product argument. Section 6.3 and Lemma 6.7 retain both cases of lifting, including the comparison at the second premise realization used again in §8.5.
* [Section 5](reading/paperman-xii.tex#L289) introduces setwise factors to bound the copies needed for attachment. Lemma 5.3 invokes Corollary 2.7 after treating generators and uses Lemma 5.1 for growth. Lemma 5.4 supplies Theorem 4.6. All four references to the generators of the graph now read Lemma 5.2, including those in §§6.3 and 6.5. The source from Growth under insertion onwards is unchanged.

## Delivered revision

Applying [the second patch](final/recheck.diff) at `92fdd872c166` to the first reading with zero fuzz reproduces [the delivered source](final/paperman-xii.tex) at `a0591b548b50`. All 168 references resolve among 68 unique labels. Pages 2, 3, 6 and 9 of the [wording revision](wording/paperman-xii.pdf) at `9387dba04c5d` and [delivered PDF](final/paperman-xii.pdf) at `fc23b545a2af` render identically. The only intervening edit removes a forced page break before §8.7.

* [Line 124](final/paperman-xii.tex#L124) points to §5. Inclusion at two arguments gives $R(vw)\subseteq R(v)R(w)\subseteq Q(v)Q(w)\subseteq Q(vw)$. The generator hypothesis of Corollary 2.7 still concerns only generators dividing $x$. The corollary and its proof now fit on page 2.
* [Lines 179–183](final/paperman-xii.tex#L179) first apply multiplication at the common idempotent parent. The weaker comparison suffices for the new edge by Lemma 2.3. The reference to §6.6 correctly leads to both cases of the general lemma at $v'$.
* [Line 336](final/paperman-xii.tex#L336) assigns the two exclusions to the correct steps. Joint attachment of the flanks would give $b\in Q(h,s)$ by transfer and merging. Since $b\in R(pzp,s)\setminus R(p,s)$, one entry witnesses $D_S(\uparrow_i(pzp))\nsubseteq D_S(\uparrow_i p)$, as needed for Lemma 5.1.

Both moves pass the focused expert-note scientific check. No mathematical obligation remains in this scope.

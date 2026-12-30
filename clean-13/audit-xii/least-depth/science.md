# Paperman XII · Least depth at each precision

[Brief](brief.md) · [Frozen source](baseline/paperman-xii.tex) · [Alternative I](../uniform-witness/transfer.md) · [Previous proof](../uniform-witness/science.md) · [Factorization](../minimal-partition/science.md)

## Before editing

The frozen source has SHA-256 `be00fa5db351cb0b19b72ce97548ed47779398ac52162a857f70ceadb72f19fb`. The factorization theorem at 173–192 works for every continuous finite morphism $\beta$. Its proof uses only pointwise transfer at 165. We can omit the refinement at 167–171 by finding one suitable idempotent in the proof of simultaneous generation.

Keep the hypotheses at 194–201 and descend on $n$. Fix $x$ satisfying the bound, so $2n\le C$. Take $\alpha=\lambda_m$ with $m$ large enough for transfer at $x$ for both $R$ and $Q_n$. A witness for a factor $v$ of $x$ is one $w\in H$ with $\alpha(w)=\alpha(v)$ and $R(v)^n\subseteq Q_n(w)$. At $v=x$ transfer gives (1).

Suppose the set of factors without a witness is nonempty. For each $j\ge m$ apply factorization with $\beta=\lambda_j$. Choose $v_j$ of least depth in this same set, using only the depth for that $j$. Generators witness themselves since the bound passes to factors. In a binary decomposition the two factors of smaller depth have witnesses whose product works by the [Cartesian power calculation](../uniform-witness/science.md#before-editing). Hence $v_j=a_jz_jb_j$ as in the theorem. Its distinguished end $d_j$ has smaller depth and a witness. The common idempotent image under $\lambda_j$ gives $\alpha(v_j)=\alpha(d_j)$. Thus $R(v_j)\nsubseteq R(d_j)$, since otherwise the witness for $d_j$ would work for $v_j$.

Extract $d_j\to h$ on a subsequence. For each fixed $i$, eventually $j\ge i$ and

$$
\lambda_i(z_j)=\lambda_i(d_j)=\lambda_i(h)=\lambda_i(h)^2.
$$

Thus $z_j\to h$ and $h^2=h$ by the [separating coordinates](../factorization/science.md#the-factorization-theorem). Choose one index on this subsequence late enough for agreement at $m$ and transfer at $h$ for $R,Q_{2n}$ together. Drop the index and put $F=R(d)$ and $B=R(h)$. Then $\alpha(v)=\alpha(h)$, $F,R(z)\subseteq B=BB$ and $Q_{2n}(d)\subseteq Q_{2n}(h)$. Agreement with $h$ under the varying $\lambda_j$ is unnecessary.

For this choice $R(v)\subseteq R(dzd)\subseteq FBF\subseteq B$ and $FBF\nsubseteq F$. In $x=\ell v r$ the substitution $\ell h r$ preserves $\alpha(x)$. Transfer at $x$ gives the exact factorization at 228. For every $F=XZY$ the enlarged middle $Z\cup ZYBXZ$ strictly contains $Z$, so $(2n)2^{|Z|}\le C$. Descent gives $F^{2n}=Q_{2n}(d)\subseteq Q_{2n}(h)$. Pair merges at $h$ as in 234 give $R(v)^n\subseteq Q_n(h)$. Thus $h$ witnesses this very $v$, a contradiction.

The [tree application and later uses](../uniform-witness/science.md#verification-of-the-written-revision) require only (1) at the original graph element. The cap $C=N2^N$ and both decisions are unchanged. Neither algorithm computes any of the depths or the subsequence. Alternative I is justified at the expert-note stage.

## Verification of the written revision

Applying the [diff](paperman-xii.diff) to the frozen source reproduces the [written revision](../../paperman-xii.tex) at SHA-256 `163b7901d42cc1471b88c348dc4c60e022e586a9e2b08cbb2d975db3af621171`. The refinement has been removed. The unchanged factorization proof at 176–186 uses pointwise transfer at 165 to compare the two limiting values.

Lines 204–208 fix $\alpha=\lambda_m$ and the witness condition before the choices for $j\ge m$. Minimality at 210–212 concerns the depth for that $j$ alone. It supplies witnesses for both factors in the binary case and for $d$ in the ternary case. Since $\lambda_j$ determines $\alpha$, the witness for $d$ forces $R(v)\nsubseteq R(d)$.

Line 214 compares $d,z$ at every fixed precision, giving the common idempotent limit by the coordinate calculation above. One late index suffices for agreement under $\alpha$ and the two transfer thresholds at $h$. Lines 216–224 use this same choice to enlarge every middle strictly and obtain the bound at $2n$ for $d$. At 226 all flank tuples transfer together to $h$, which therefore witnesses the chosen $v$.

At 229–237 equality still holds at the prescribed graph element, so an old merge can be repeated at the same word. The attachments at 285, 401 and 410 retain the earlier labels. The decisions at 343–345 and 416–418 use the same caps and tests. The written argument and its affected dependencies pass the scientific check at the expert-note stage. No repair is required.

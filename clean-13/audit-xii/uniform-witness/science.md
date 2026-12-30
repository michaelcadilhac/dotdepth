# Paperman XII · One witness per factor

[Brief](brief.md) · [Frozen source](baseline/paperman-xii.tex) · [Factorization](../minimal-partition/science.md) · [Transfer and tree application](../simultaneous-generation/science.md)

## Before editing

The source at SHA-256 `6015fcf4fe2e779fe4196f8c68e076ac3d12f367ba8a5f832b6d013775a3a32c` supplies the hypotheses at lines 164–201. Keep descending induction for (1) with the generator hypothesis for **all** $1\le n\le C$. Fix $n,x$ satisfying the bound. In $\{1\}R(x)\{1\}$ the middle is nonempty, so $2n\le C$. Fix $\alpha$ by transfer at $x$ for $R,Q_n$ and its refinement $\beta$ for $R,Q_{2n}$. Use decomposition depth for $\beta,R$.

For each factor $v$ of $x$ choose one $w\in H$ with

$$
\alpha(w)=\alpha(v),\qquad R(v)^n\subseteq Q_n(w).
$$

The choice may depend on $n,x,v$ and the fixed morphisms. At $v=x$ transfer gives $Q_n(w)\subseteq Q_n(x)$, proving equality at $x$ since $Q_n(x)\subseteq R(x)^n$.

Write $x=\ell v r$. Every factorization $R(v)=XZY$ yields $R(x)=(R(\ell)X)Z(YR(r))$, so a generator takes $w=v$. At $v=ab$ take the product of the witnesses for the two factors of smaller depth. Coordinatewise multiplication gives

$$
R(ab)^n=R(a)^nR(b)^n\subseteq Q_n(w_a)Q_n(w_b)\subseteq Q_n(w_a w_b).
$$

At $v=azb$ choose the end $d$ given by factorization and put $F=R(d)$. The common idempotent image under $\beta$ gives $\alpha(v)=\alpha(d)$. If $R(v)\subseteq F$, use the witness for $d$, a factor of $x$ of smaller depth.

Otherwise take the idempotent $h$ supplied by the refinement for that common image. For $B=R(h)$ we have $BB=B$, $F,R(z)\subseteq B$, $\alpha(h)=\alpha(v)$ and $Q_{2n}(d)\subseteq Q_{2n}(h)$. Thus

$$
R(v)\subseteq R(dzd)\subseteq FBF\subseteq B,\qquad FBF\nsubseteq F.
$$

The original split on $FBF\subseteq F$ also works. It implies $R(v)\subseteq F$ in the first case and gives the required strict growth directly in the second.

Transfer at $x$ for $R$ gives

$$
R(x)\subseteq R(\ell)(F\cup FBF)R(r)\subseteq R(\ell h r)\subseteq R(x).
$$

Every $F=XZY$ thus gives an exact factorization of $R(x)$ with middle $Z\cup ZYBXZ$, which strictly contains $Z$ since $X(Z\cup ZYBXZ)Y=F\cup FBF$. The bound gives $(2n)2^{|Z|}\le C$ for every such $Z$. Descent at $2n$ yields $F^{2n}=Q_{2n}(d)\subseteq Q_{2n}(h)$. For any tuple in $(FBF)^n$ take its flank pairs in order in one tuple of $F^{2n}$. Merge each pair around its own middle in $B$. All intermediate arities lie between $n$ and $2n$ and the other entries persist. This proves $R(v)^n\subseteq (FBF)^n\subseteq Q_n(h)$ with $w=h$ fixed before the tuple.

## Consequences

The conclusion at the original graph element $(v,s)$ in lines 233–241 still fixes the word and all old labels. The generator argument can repeat an old merge at that word. With $C=N2^N$ the bound holds for $1\le n\le N$, and zero copies are immediate. Applying the equality twice at 139–141 gives single attachment. It preserves the representative at 289 when adjoining fresh types and permits attachment at a deleted level at 405 and to a singleton at 414. The decisions at 347–349 and 420–422 require no computation of the auxiliary witnesses. The [later arguments](../science.md#direct-tests-and-the-shared-argument) retain the same multiplicities, dependencies and oracles.

Both splits are justified at the expert-note stage. The check below concerns the first split.

## Verification of the written revision

Applying the [diff](paperman-xii.diff) to the frozen source reproduces the [written revision](../../paperman-xii.tex) at SHA-256 `be00fa5db351cb0b19b72ce97548ed47779398ac52162a857f70ceadb72f19fb`. Only the proof of simultaneous generation changed.

Lines 216–218 fix one $w$ for the whole Cartesian power. Transfer at $x$ gives the required equality there. At a product, the two fixed witnesses multiply by the hypothesis at 195. At 220 the common idempotent image gives $\beta(v)=\beta(d)$ and hence $\alpha(v)=\alpha(d)$ before $h$ is chosen. This makes the witness for $d$ available whenever $R(v)\subseteq F$.

In the other case, lines 222–224 use the refinement at 214 for both $d$ and $z$. The inclusion $R(v)\subseteq FBF$ forces $FBF\nsubseteq F$. Thus 203–207 apply to every $F=XZY$, and transfer at 228 puts the enlarged middle between $R(\ell)X$ and $YR(r)$ in an exact factorization of $R(x)$. Line 232 permits descent at $2n$. Line 234 takes $w=h$ for all tuples and uses the whole transferred set of flank tuples there. The pair merges above need no further choice of witness.

At 237–245 this gives equality at the prescribed graph element for every admissible $n$, including all $1\le n\le N$. At 293, 409 and 418 the attachments still preserve the prescribed word and earlier labels. The ordinary and general decisions at 351–353 and 424–426 use the same reduction, multiplicity bounds and tests. The revised proof and affected dependencies pass the scientific check at the expert-note stage. No mathematical objection remains in this scope.

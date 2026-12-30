# Powers of the recovered product · proposal v19

**Decision before implementation.** The proposed direct proof establishes the power equality in Lemma 3.5. It can replace [v18, lines 830–859](../versions/v18/complete.tex#L830-L859) with one comparison for the full products and one rotated comparison at each merge occurrence. The previous [general identity in arbitrary contexts](powers-v17.md#appending-and-replacing-a-factor) remains valid but is unnecessary here. I found no open mathematical step in the proposal. This record concerns the argument in advance of an edited proof.

The [v18 verification](complete-v18.md) identifies the frozen source and PDF. Retain the finite alphabet, quotienting Boolean base of finite idempotent index, quotient $\pi:\widehat{A^*}\twoheadrightarrow P$ by agreement on the base, and finite morphism $\mu$ augmented with $\delta$. All word morphisms here extend continuously. By [Lemma 1.7 and its consequence](../versions/v18/complete.tex#L236-L281), for profinite words $s,t$ we have
$$
\mu(s)=\mu(t)\quad\Longrightarrow\quad \pi(s^\omega)=\pi(t^\omega).
$$
Indeed the idempotent powers have equal $\delta$-images. Write $F(s)=\pi(s)^{\omega+1}$.

## Data for each occurrence

Keep the [two recursive guarantees](../versions/v18/complete.tex#L562-L579) and [substitution through recovery of the factors](../versions/v18/complete.tex#L761-L828). For a fixed target tuple $t$, take any $w\in L$ (called $u$ in v18), with chosen factorization $w=w_1\cdots w_d$ and chosen contributions to $g_1,\ldots,g_d$ of ordered product $t$. For each occurrence we have
$$
g_j\in D_T(v_j),\qquad \mu(v_j)=\mu(w_j).
$$

- For a diagonal letter use $v_j=w_j$. Its finite image can be arbitrary.
- For a merge from $p^2=p$, the contribution is restricted to the root class $\mu^{-1}(\{p_0\})$. By [deletion](../versions/v18/complete.tex#L345-L350), restriction retains the whole premise fiber and hence equality of power images by inclusion. Choose $v'_j$ generating $p$ on $T^+$ with $F(v'_j)=F(w_j)$. [Lemma 3.7](../versions/v18/complete.tex#L656-L752) gives a rooted merge output $(h_j,g_j)$ from this same $p$, allowing a changed middle. By [Lemma 2.5](../versions/v18/complete.tex#L461-L478), $v_j=v'_jh_j$ generates $g_j$ and $\pi(v_j)=F(w_j)$. Deletion at $v_j$ gives $\mu(v_j)=(g_j)_0=p_0=\mu(w_j)$ because the merge leaves the root coordinate unchanged. This image is idempotent.

These conclusions hold for independent recursive answers satisfying coverage and equality of power images. The restriction supplies the required value of $\mu(w_j)$ even for extra points. The power equality alone makes no such assertion.

## Comparing the two products

Set $v=v_1\cdots v_d$. Ordered multiplication gives $t\in D_T(v)$ and $\mu(v)=\mu(w)$. Thus $\pi(v^\omega)=\pi(w^\omega)$, so
$$
F(v)=\pi(v^\omega v)=\pi(w^\omega v).
$$
Keep $w^\omega$ fixed. For $0\le j\le d$ put
$$
B_j=\pi(w^\omega w_1\cdots w_jv_{j+1}\cdots v_d).
$$
We show $B_{j-1}=B_j$ from left to right. Letters are immediate. At a merge occurrence put
$$
x=w_1\cdots w_{j-1},\qquad a=w_j,\qquad
y=w_{j+1}\cdots w_d,\qquad z=v_{j+1}\cdots v_d.
$$
Thus $w=xay$ is the original word, while $z$ is the suffix still present in $B_{j-1}$. The factor $a$ can be any word in the chosen contribution. For $f=a^\omega$ we have $\pi(v_j)=\pi(af)$ and $\mu(af)=\mu(a)$ since $\mu(a)$ is idempotent. The latter gives $\mu(yxaf)=\mu(yxa)$ and therefore
$$
E=\pi((yxa)^\omega)=\pi((yxaf)^\omega).
$$
Every positive power of $yxaf$ absorbs $f$ on the right because $f^2=f$. Passing to the factorial limit and applying $\pi$ gives $E\pi(f)=E$. The same limit in $(rs)^n r=r(sr)^n$ with $r=xa$, $s=y$ gives $w^\omega xa=xa(yxa)^\omega$. Consequently
$$
\pi(w^\omega xv_j)=\pi(w^\omega xaf)
=\pi(xa)E\pi(f)=\pi(xa)E=\pi(w^\omega xa).
$$
Multiplication on the right by $\pi(z)$ proves $B_{j-1}=B_j$. Hence
$$
F(v)=B_0=B_d=\pi(w^\omega w)=F(w).
$$
The calculation needs only the one fixed rotation of $w$ at each merge. It does not require equality of the profinite idempotents before projection, or any exchange of factors.

## Cases and dependencies

For $d=0$ both products are the unit, witnessing $t=1$. Empty prefixes and suffixes are units. If a merge contributes $a=\varepsilon$ then $f=\varepsilon$ and the projected equality still holds. Empty contributions supply no occurrences. The unit and the original multiplicity bound handle the empty alphabet. No assumption concerns the idempotence of $\mu(w)$ or of the diagonal letter images.

By [coverage](../versions/v18/complete.tex#L798-L808) and the [unchanged compactness argument](../versions/v18/complete.tex#L861-L866), the closed set $F(D_T^{-1}(t))$ contains $F(L)$ and hence $F(\overline L)$, with reverse inclusion by coverage. Empty fibers force empty answers. The proof changes no computation. Both comparisons, termination, attainment, the examples, transfer and the effective inputs of §5 retain the [recorded dependencies](complete-v17.md#examples-and-remaining-dependencies). The [matrix-unit example](powers-v17.md#omitting-the-intersection) still excludes simply dropping the restriction for arbitrary answers satisfying the two guarantees. It makes no minimality assertion about the restriction.

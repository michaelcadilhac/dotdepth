# The common-source reduction for missing Σ₃-pairs

Let $A$ be a finite alphabet and $\alpha:A^*\twoheadrightarrow M$ a morphism onto a finite monoid. We use $\alpha$ also for its continuous extension to the free profinite monoid $\widehat{A^*}$. For $u,v\in\widehat{A^*}$, write $u\leq_{\Sigma_3}v$ if every $\Sigma_3$ language whose profinite closure contains $u$ also has $v$ in its closure. A $\Sigma_3$-pair is a pair $(\alpha(u),\alpha(v))$ witnessed by such a comparison. Equivalently, there is no $\Sigma_3$ language containing the entire first fiber and disjoint from the second fiber.

**Theorem 1 (Common-source reduction).** Let $G\subseteq M^2$ contain the diagonal and be closed under componentwise multiplication. If $G$ misses a $\Sigma_3$-pair, there exist $u,L,Y,R\in\widehat{A^*}$ such that

$$
u^2=u,\qquad L^2=L,\qquad R^2=R,\qquad LY=Y=YR,
$$

$$
u\leq_{\Sigma_3}L,\qquad u\leq_{\Sigma_3}Y,\qquad u\leq_{\Sigma_3}R,
$$

and, writing $e=\alpha(u)$,

$$
(e,\alpha(L)),\ (e,\alpha(R))\in G,
  \qquad
  (e,\alpha(Y))\notin G.
$$

In particular, the three comparisons have the same profinite source, and the stabilizer equations hold in $\widehat{A^*}$. The missing pair $(e,\alpha(Y))$ may differ from the original missing pair.

## Factorizations in finite quotients

We use the factor-transfer property of $\Sigma_3$. If $u=u_1\cdots u_k\leq_{\Sigma_3}v$, then $v=v_1\cdots v_k$ for some $v_i$ with $u_i\leq_{\Sigma_3}v_i$ for every $i$. To see this, suppose every factorization of $v$ fails at some coordinate. The space of its $k$-factorizations is compact. It is covered by the open sets specifying a coordinate $i$ and a $\Sigma_3$ language whose closure contains $u_i$ but excludes that coordinate of the factorization. Take a finite subcover and intersect the selected languages at each coordinate, using $A^*$ if none was selected there. Write $K_i$ for the resulting languages. Each $\overline{K_i}$ contains $u_i$, while every factorization of $v$ has a factor outside its corresponding $\overline{K_i}$. The language $K_1\cdots K_k$ belongs to $\Sigma_3$, which is closed under finite intersections and concatenation. Its closure is $\overline{K_1}\cdots\overline{K_k}$, by compactness and continuity of multiplication. This contradicts $u\leq_{\Sigma_3}v$.

**Lemma 1 (Finite linked middle).** Under the hypotheses of Theorem 1, let $\beta:A^*\twoheadrightarrow N$ be any finite quotient through which $\alpha$ factors, with $\alpha=\pi\beta$. If $G$ misses a $\Sigma_3$-pair, there are three profinite comparisons

$$
u_L\leq_{\Sigma_3}L,\qquad u_Y\leq_{\Sigma_3}Y,\qquad u_R\leq_{\Sigma_3}R
$$

whose source images under $\beta$ agree at an idempotent $n$. Writing $f=\beta(L)$, $y=\beta(Y)$, and $g=\beta(R)$, we have

$$
f^2=f,\qquad g^2=g,\qquad fy=y=yg,
$$

$$
(\pi(n),\pi(f)),\ (\pi(n),\pi(g))\in G,
  \qquad
  (\pi(n),\pi(y))\notin G.
$$

*Proof.* For $u\in\widehat{A^*}$, let $h(u)$ be the least height bound for $\beta$-factorization forests of a sequence of finite words converging to $u$. Such a bound exists by Simon's factorization forest theorem. Choose a comparison $u\leq_{\Sigma_3}v$ witnessing a pair outside $G$ for which $h(u)$ is minimal. The height is positive because the singleton languages of the empty word and individual letters belong to $\Sigma_3$.

Choose approximants with forests of height at most $h(u)$. If a subsequence of their root arities is bounded, pass to a fixed arity and take limits of the children. The limiting child factors have height less than $h(u)$. Factor transfer gives a matching factorization of $v$, and minimality puts every resulting scalar pair in $G$. Multiplication would put $(\alpha(u),\alpha(v))$ in $G$. Therefore we can take a subsequence with root arities tending to infinity. After another subsequence, every child of every root has the same idempotent image $n$ under $\beta$.

Choose $k$ so large that any coloring of pairs among $k+1$ points with $|N|$ colors has four homogeneous points. Retain the first and last $k$ children of each sufficiently large root and group the intervening children into one factor. Take limits of this fixed-length factorization and transfer it to $v$. Every source factor has $\beta$-image $n$. Each retained outside child still has height less than $h(u)$, so its target image under $\alpha$ belongs to the row of $\pi(n)$ in $G$.

In the left window of target factors, color a pair of cuts by the $\beta$-product of the factors between them. Choose four homogeneous cuts $i_0<i_1<i_2<i_3$ of color $f$. In the right window choose four homogeneous cuts $j_0<j_1<j_2<j_3$ of color $g$ in the same way. Splitting an interval at an intermediate cut gives $f^2=f$ and $g^2=g$. Let $L,Y,R$ be the target intervals from $i_1$ to $i_2$, from $i_2$ to $j_1$, and from $j_1$ to $j_2$, respectively. The interval for $Y$ starts with one of image $f$, from $i_2$ to $i_3$, and ends with one of image $g$, from $j_0$ to $j_1$. For $y=\beta(Y)$ this gives $fy=y=yg$.

Each matching source interval has image $n$ because it is a nonempty product of factors of image $n$. Multiplying the comparisons on their constituent factors gives the three comparisons in the statement. The scalar images of $L$ and $R$ are in the row of $\pi(n)$ by the outside-child property and multiplicativity. If the scalar image of $Y$ were also in that row, we could multiply its pair with the pairs of all the outside children before and after $Y$. The product would be the original missing pair. Hence the pair for $Y$ is outside $G$. ◻

## Passage to a common profinite source

*Proof of Theorem 1.* In the compact space $(\widehat{A^*})^6$ with coordinates $(u_L,u_Y,u_R,L,Y,R)$, impose the three comparisons of Lemma 1 and the conditions

$$
(\alpha(u_L),\alpha(L)),\ (\alpha(u_R),\alpha(R))\in G,
   \qquad
   (\alpha(u_Y),\alpha(Y))\notin G.
$$

These conditions are closed. The inequalities are intersections of clopen implications, one for each regular language in $\Sigma_3$, and the graph conditions depend on finite images.

For each finite quotient $\beta$ through which $\alpha$ factors, further require the three source images to agree at an idempotent and require

$$
\beta(L^2)=\beta(L),\qquad \beta(R^2)=\beta(R),\qquad
  \beta(LY)=\beta(Y)=\beta(YR).
$$

These are again closed conditions. Every finite collection of them is satisfiable by Lemma 1 applied to the image of the product of the selected quotients together with $\alpha$. Compactness supplies a point satisfying all the conditions.

Finite quotients through which $\alpha$ factors separate points of $\widehat{A^*}$: any finite quotient $\gamma$ factors through the image of $(\alpha,\gamma)$. Thus the three sources are literally equal to one idempotent $u$, the two stabilizers are idempotent, and $LY=Y=YR$ in $\widehat{A^*}$. The comparisons and graph conditions give the conclusion. ◻

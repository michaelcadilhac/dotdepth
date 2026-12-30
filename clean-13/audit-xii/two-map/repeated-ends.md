# Repeated ends and failure of attachment

Research record for Paperman XII at source SHA-256 prefix d1065919. All numbering refers to that source. Theorem 3.1 and Equal ends (Lemma 3.2) are unchanged.

## Recommended comparison

Let $H$ be a closed submonoid of a countable product of finite monoids, $G$ a closed set containing the identity with $\overline{G^*}=H$, and $\lambda_j$ projection onto the first $j$ coordinates. A factor of $x$ is an element $v$ with $x=\ell vr$.

**Repeated ends.** Let $K$ be a finite semigroup and $R,Q:H\to\mathcal P(K)$ have closed graphs. Empty values are allowed. Assume
$$
 R(vw)\subseteq R(v)R(w),\qquad Q(v)Q(w)\subseteq Q(vw).
$$
If $R(x)\nsubseteq Q(x)$ but $R(g)\subseteq Q(g)$ for each generator $g$ dividing $x$, then $x$ has factors $p_jz_jp_j$ with
$$
 p_j,z_j\longrightarrow h=h^2,\qquad
 R(p_jz_jp_j)\nsubseteq R(p_j)\cup Q(h).
$$

*Proof.* To obtain a closed set of failures while retaining failure at $x$, put
$$
 Q_m(v)=\bigcup_{\lambda_m(w)=\lambda_m(v)}Q(w).
$$
Choose $m$ with $Q_m(x)=Q(x)$. Otherwise, along a subsequence, a fixed label outside $Q(x)$ occurs over elements agreeing with $x$ through ever more coordinates, contradicting closedness. Keep $m$ fixed. The set
$$
 F=\{v:R(v)\nsubseteq Q_m(v)\}
$$
contains $x$, misses its generator divisors and is closed by fixing an offending label on a subsequence. Multiplying witnesses gives $Q_m(v)Q_m(w)\subseteq Q_m(vw)$, so the complement of $F$ is closed under multiplication.

Fix $j\ge m$. Induct on the depth of a factor $y$ of $x$ in $F$ for the forest of $\lambda_j$. Find in $y$ a factor $pzp\in F$ with $p\notin F$ and $\lambda_j(p)=\lambda_j(z)=e=e^2$. A leaf is excluded. For a binary product apply induction to a child in $F$. In the ternary case the whole product lies in $\overline{X^+}$ for the lower-depth set $X$ of Theorem 3.1, since both ends belong to $X$. Every factorization of $y$ meets $F$. Equal ends gives a factor $p$ or $pzp$ in $F$, with $p\in X$, $z\in\overline{X^+}$. If $p\in F$, use induction on $p$. Otherwise $pzp$ works.

Apply this to $x$, let $j$ grow and extract simultaneous limits. In each fixed coordinate both limits agree and are idempotent. Eventually $Q_m(p_jz_jp_j)=Q_m(p_j)=Q_m(h)$ contains both $R(p_j)$ and $Q(h)$. Discard initial terms. $\square$

The conclusion can use one fixed label throughout after taking a further subsequence. The application only needs a single sufficiently late term.

## What becomes of the original unlabelled statement?

The second paragraph of the proof and extraction of the limits give a separate result.

**Unlabelled repeated ends.** Let $x\in F\subseteq H$, with $F$ closed and its complement closed under multiplication. If no generator dividing $x$ belongs to $F$, then $x$ has factors $p_jz_jp_j\in F$ with $p_j\notin F$ and $p_j,z_j\to h=h^2$.

This also follows directly from the recommended statement. Take $K=\{0,1\}$ under maximum, $Q(v)=\{0\}$ and $R(v)=\{0,1\}$ on $F$, $\{0\}$ elsewhere. Closure of the complement under multiplication gives $R(vw)\subseteq R(v)R(w)$. This specialization explains the benefit of requiring just that inclusion instead of multiplicative equality.

One can state the unlabelled result first and deduce the comparison by constructing $F$ as above. The two arguments are identical in mathematical content.

If one wants a single forest, assume the comparison conclusion fails. Some $j\ge m$ then forces $p\in F$ for every $pzp\in F$ dividing $x$ with $\lambda_j(p)=\lambda_j(z)=e=e^2$. Otherwise take simultaneous limits along increasing $j$ and use the same equality of the three $Q_m$ values. The induction at that $j$ now excludes every factor in $F$, contradicting $x\in F$. The forward argument avoids these reversals.

## Application in Lemma 3.6

Use the graph $H$ of Lemma 3.5 with $K=K_S^n$ and
$$
 R(s,v)=D_S(\uparrow_i v)^n,\qquad
 Q(s,v)=\{b:(s,b)\in D_{U+nS}(v)\}.
$$
Splitting gives the first inclusion with equality. Products give the second and both graphs are closed. Choose $x=(t,u)$ above which a list is missing. At a generator dividing $x$ the existing argument works. The unit supplies $2n$ unit flanks around the $n$ prescribed entries. A letter splits at $\varepsilon c\varepsilon$. For an old merge, attaching the list to its premise and repeating the merge would succeed, so attachment fails at that premise.

Otherwise apply the comparison. After stabilizing the old labels, $(s,p_j),(s,z_j)\to(s,h)=(s,h)^2$ and $u=\ell_jp_jz_jp_jr_j$. Hence $\ell_jp_jr_j\to u$, since in any fixed coordinate $p_j$ and $p_jz_jp_j$ eventually agree regardless of the contexts. Choose one late term for which
$$
 D_S(\uparrow_i(\ell pr))\subseteq D_S(\uparrow_i u),\quad
 D_S(\uparrow_i z)\subseteq D_S(\uparrow_i h),\quad
 D_{U+2nS}(p)\subseteq D_{U+2nS}(h).
$$
All three inclusions follow from finiteness and the closed graphs. Now choose
$$
 b\in R(s,pzp)\setminus\bigl(R(s,p)\cup Q(s,h)\bigr).
$$
Split its entries over $p,z,p$. If $2n$ copies attach at $p$, their flanks in consecutive pairs are generated jointly with $s$ at $p$, hence at $h$. The middles are permitted there. Merging each pair yields $b\in Q(s,h)$, a contradiction. Since $b\notin R(s,p)$, some entry lies outside $D_S(\uparrow_i p)$. Growth under insertion applies. The cap, simultaneous attachment, algorithms and effectiveness claims are unchanged.

## Why the plain set of failures is insufficient

Even when exact failures form a closed set, an arbitrary sequence given by unlabelled Repeated ends may lose the particular failure needed for the merge.

Take $D=\mathbb N_0\cup\{\infty\}$ under addition, using the finite coordinates $t\mapsto\min(t,k)$ with capped addition. Put $H=D^2$, generated in the limit by the origin and the unit vectors. Use $K=\{0,1,2\}$ under maximum. Start every $R(m,n)$ with $0$. Add $1$ when either coordinate is infinite and $2$ when the first is infinite. Put $Q(m,n)=\{0\}$ except $Q(\infty,\infty)=\{0,1\}$. Both graphs are closed. Addition takes the union of the sets of infinite coordinates, giving multiplicative equality for $R$ and the required inclusion for $Q$. The exact failures are the points with an infinite coordinate.

For $x=h=(\infty,\infty)$, take $p_j=(j,j)$ and $z_j=(j,\infty)$. Then $q_j=p_jz_jp_j=(3j,\infty)$ divides $x$, $p_j$ succeeds, $q_j$ fails and both sequences converge to $h$. Yet
$$
 R(q_j)=\{0,1\}=Q(h),\qquad R(h)=\{0,1,2\}.
$$
Thus even failure at $h$ may concern a different label. This example refutes the inference for an arbitrary sequence. The comparison proves existence of a suitable sequence. The example concerns the abstract hypotheses alone.

Exact failures need not even be closed. On $D^3$ use the same kind of generators and $K=\mathcal P(\{1,2\})$ under union. Let $R$ allow every subset of the first two indices whose coordinates are infinite. Let $Q$ always allow $\varnothing$ and additionally $\{1\}$ exactly when the first and at least one other coordinate are infinite. The two product inclusions and closedness again hold. At $(\infty,\infty,\infty)$ inclusion fails. Its failing factors $(\infty,0,j)$ tend to the successful factor $(\infty,0,\infty)$.

## Comparison

The table measures the corollary or corollaries including proofs and the proof of Failure of attachment. The unchanged material between them is excluded. Each passage was typeset separately at manuscript width, using the manuscript's typography. Heights are given in units of baseline spacing with page breaks removed. Counts are TeXcount prose words, which exclude formulas. All seven complete trials ran to nine pages. The proofs above expand some details for this record.

| Version | Toolbox | Failure proof | Total | Prose words |
|---|---:|---:|---:|---:|
| Current note | 17.59 | 14.14 | 31.73 | 401 |
| Current corollary, one late index | 17.59 | 14.70 | 32.29 | 378 |
| Current statement via a generated subsemigroup | 16.41 | 14.70 | 31.11 | 337 |
| Two maps, direct induction | 14.10 | 16.41 | 30.51 | 282 |
| Two maps, single forest by contradiction | 14.03 | 16.41 | 30.44 | 281 |
| Unlabelled corollary followed by comparison | 17.21 | 16.41 | 33.62 | 310 |
| Closed sets of simultaneous witnesses | 13.87 | 16.41 | 30.28 | 279 |

The new statement gives up the explicit positive description of every pair as a limit of products. That description can still be obtained for the original powerset morphism by taking $Q$ to consist of the labels over each element in the closed subsemigroup generated by the two kinds of pairs in the current note. A failure would give a fixed missing label along a subsequence of repeated factors. At the limiting idempotent that very label would be one of the allowed generating pairs. The application does not need this additional deduction.

Both auditors verified all seven arguments and the examples independently, first attempting the statements before receiving the derivations. The student preferred the two-map direct induction because a single list settles both obligations, and found the formulation through sets of simultaneous witnesses harder to unpack. The argument reviewer independently preferred the same version because the positive generation proof detours through a product of labels taken from independently selected factors. Both regarded separating the unlabelled result as a close alternative. The principal cost of the recommended version is the fixed finite approximation inside the toolbox and the explicit appearance of two maps.


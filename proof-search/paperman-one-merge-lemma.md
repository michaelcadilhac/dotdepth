# Paperman III · One lemma for the two uses of an idempotent

Proposal following [Paperman III](../clean-13/paperman-ideals.tex), source
`3ea468ad`. Keep the defining rule and the proof of splitting. Replace
the comparison paragraph in Section 2 and all of Section 4.1 by the
following passage, immediately after splitting. The independent audit
accepted this proof. The student preferred the two current arguments.
The combined lemma saves about thirty prose words but makes the reader
keep track of the factor $V$ at two roots before seeing why the second
case matters.

## Trial text

**When can we merge?** On a root edge of level $k$ to $S$ take
$p\in D_T(v)$ and $d\in D_S(z)$. Put
$h=v^\omega$ and $r=v^{\omega-1}=\lim_n v^{n!-1}$.
We can merge $p$ around $d$ at $h$ if
$$
    (p^2=p\text{ or }v^2=v)\qquad\text{and}\qquad
                   h\le_k rzh .
$$
At an idempotent root this allows any tuple and any middle in
$R_\rho(h)$, since $h\le_k z$ gives $h\le_k hzh$. For an idempotent
tuple we may start at any root satisfying the comparison.

Write $p=LiV$ with $L,i,V\in D_T(h)$, $i^2=i$ and $V\in D_T(r)$.
If $p^2=p$, take $L=i=V=p$ by products and limits. Otherwise $r=h=v$.
Splitting at $h=hh$ gives $B=D_T(h)=B^2$. Factor $p$ into enough
elements of $B$ to repeat a nonempty prefix product before the end,
giving $p=LyV=Ly^\omega V$ with $Ly=L$.

Take $V_j\in D_S(x)$ and $L_{j+1}\in D_S(y)$ with $r\le_k x$ and
$h\le_k y$. Since $h\le_k rzh\le_k xzy$, merge $i$ around
$V_j d L_{j+1}$ by the defining rule. Multiply on the left by $L$
deleting position $j+1$ and on the right by $V$ deleting $j$.
This restores every untouched entry and gives
$$
             L_j i_j (V_j d L_{j+1}) i_{j+1} V_{j+1}
             = p_j d p_{j+1}.
$$

**Weakening the comparison.** If $\mathcal W_k=\operatorname{Pol}(\mathcal V)$
for a quotienting lattice $\mathcal V$, it suffices that
$h\le_{\mathcal V}q$ for $q=rzh=hqh$. In particular
$v\le_{\mathcal V}z$ suffices since $rvh=h$. In any marked product
over $\mathcal V$ whose closure contains $h$, write $h$ as enough
copies of itself to leave an unmarked interior copy. Replace it by $q$.
The enclosing factor stays in the closure of its language by quotient
closure. Thus $h\le_k q$.

## Uses and limits

* Section 3 takes $p^2=p$ and $v\le_{\mathcal V} z$. The algorithm
  still tests idempotence of the premise tuple. The lemma gives no
  license to discard that test after forgetting the root.
* In Section 4, take $v=h$ idempotent and any $d\in R_\rho(h)$.
  A witness $z$ gives $h\le_k z$, hence $h\le_k hzh$.
  This is exactly the old Section 4.1, including preservation of the
  other positions. The same argument works after each of several
  successive merges.
* For the characterization of polynomial closure, the original
  $\mathcal W$-merge has both components idempotent. Apply the lemma
  with $\mathcal V=\mathcal W$ in the polynomially closed family.
* In Section 5 use the $p^2=p$ case with the actual comparison
  $h\le_{\mathcal V}rzh$. The two roots $r,h$ for $p$ are still
  available. No neutrality condition changes.

The new feature is the common factorization. The proof must still
produce it in two ways. There is no need for induction on the number
of positions to prove splitting. The application to $p^2=p$ is the
old identity $e(edf)f=edf$ inside the displayed calculation.

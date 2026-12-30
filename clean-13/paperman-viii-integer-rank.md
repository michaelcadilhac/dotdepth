# An integer rank for the deletion algorithm of Paperman VIII

This is a proof variant for [§§4–7](paperman-viii.pdf) of the [audited note](paperman-viii.tex), revision 32db5c15. The manuscript retains its sorted-list rank. This variant uses the same tests, oracle and deletion algorithm.

**Claim.** Each finite visit has a computable positive integer rank. For a spelling over expansions surviving that many rounds, there is a realization with the equality in contexts of §6. No bound common to all visits is asserted.

## How much can one comparison cost?

Fix the augmented monoid and number of levels. Number the possible costs \(c_i=(r,\rho)\) in lexicographic order, starting with zero for an absent edge. Write \(d_i\) for this integer. Bounded \(r\) leaves only finitely many forest shapes and edge sets, so we can enumerate every cost preceding a given one.

For a formal expansion at \(j\) with premise \(p\), take any comparison \(q\) of §4 before replacement. Let
\[
 f(n)=n+1+\max\bigl(\{0\}\cup
 \{d_i(q): i\le j,\ d_b(p)\le n\text{ for every }b\ge i\}\bigr).
\]
Maximize over all such expansions, comparisons and indices \(i,j\). The function is strictly increasing. The maximum is computable since only the projection of the premise onto levels at least \(i\) matters for the new edge at \(i\). At \(j\) we take a subtree. At \(j-1\) we use \(p_{\ge j}\) and one copy of the old forest per old labelling, if present. Below \(j-1\) the edge keeps its shape. There are finitely many projected premises and finitely many choices of middles and enlarged sets. No test need be evaluated.

## The rank

At each vertex use the same levels and paths as in §6, including the trivial path. Set \(\sigma_{k+1}=0\) and
\[
 H_i=\max_{P}\sum_{w\in P}3^{\sigma_{i+1}(w)},\qquad
 N_i=H_i+d_i,\qquad
 \sigma_i=f^{\circ H_i}(N_i).
\]
Here the superscript denotes iteration. The rank of a visit is \(\sigma_1\) at its root.

One fewer iteration suffices to absorb the possible cost increase in a comparison. Indeed the trivial path gives \(H_i\ge 3^{\sigma_{i+1}}\ge\sigma_{i+1}\) at the same vertex. Thus \(N_i\) bounds every cost index there at levels \(b\ge i\), including that of the premise because taking a factor cannot increase costs. In a comparison at \(j\ge i\), denote the new quantities by primes. If \(H'_i<H_i\), then
\[
 N'_i=H'_i+d_i(q)< f(N_i),\qquad
 \sigma'_i<f^{\circ(H'_i+1)}(N_i)\le \sigma_i .
\]
If \(H_i\) stays constant, a strict cost decrease suffices.

**Checking all calls.** Factoring a visit and transferring it along \(\preceq\) preserve its paths and cannot increase the costs at their vertices. Descending induction gives nonincrease of all ranks. Work with one expansion at \(j\).

- In the joined premise visit every path outside the shared root belongs to one copy. The maximum with higher ranks taken first cannot increase by duplication. At \(j\) the cost decreases strictly. In the middle visit each \(j\)-path loses the old starting vertex and its positive summand. Both calls therefore decrease \(\sigma_j\).
- At \(j-1\), if present, a comparison path replaces the old first term \(3^s\) by at most two terms with exponents strictly below \(s\), one for the middle and possibly one for the projected premise. Their sum is at most \(2\cdot 3^{s-1}<3^s\). No other term increases. Thus \(H_{j-1}\) decreases even before replacement. For the premise alone the initial term decreases and the other terms cannot increase.
- At every lower level only the first term needs to decrease. Applying the iteration inequality successively gives strict descent to \(\sigma_1\), preserved under subsequent replacement by §4.

## Soundness after finitely many rounds

Start with any finite set \(E^0\) of formal expansions. Write \(E^r\) for those still present after \(r\) simultaneous deletion rounds. If a visit of \(t\) has rank at most \(r\), every \(w\in\overline{L_t(E^r)}\) has a realization of that visit satisfying (2) of the note.

Induct on \(r\). At zero the assertion is vacuous. As in §6 split along a spelling, multiply realizations and pass to limits. For a single expansion still present at round \(r\), its tests passed on \(E^{r-1}\). Its premise spelling over \(E^r\) is also one over \(E^{r-1}\). Both the joined premise and the comparisons have rank at most \(r-1\), so induction supplies all the realizations used in §6, including those from inseparability at level one. The common root construction and the proof of (2) are unchanged.

## One search, with the same acceptance and rejection rules

The query itself costs one round. For a given visit \(V\) of \(a\) put
\[
 n(V)=1+\max\{\sigma_1(V'): V'\text{ transfers } V
                 \text{ to an extension of }a\text{ as in §7}\}.
\]
This is a finite maximum. The shape and visit tree are fixed. Extension can increase cost, unlike replacement in §4, so the rank of \(V\) alone would not justify this step.

In the finite search on \(B_{n(V)}\), if the query survives round \(n(V)\), some extension has a spelling using expansions surviving \(n(V)-1\) rounds. The preceding claim realizes its transferred visit and hence \(V\). Different visits may use different extensions.

- **Acceptance.** A query surviving to stabilization survives arbitrarily many further rounds on that finite set. Apply the same argument for each \(V\).
- **Early rejection.** Given a finite justification of an extension, include the query with it. After \(r\le n\) rounds on \(B_n\) all its members in \(B_{n-r}\) survive. Induct on \(r\), since dependencies lie at most one step farther and the tests are monotone. Early rejection therefore excludes every generated extension.
- **Termination.** In an infinite run the query survives round \(n\) on every \(B_n\). Each \(V\) is therefore realizable. The traversal in §7 gives one generated extension, and §5 gives a finite justification. Its reachable part lies in some \(B_n\) and survives to stabilization, a contradiction.

For the structural theorem, a generated extension has a finite justification by §5. The same stable-set argument realizes all visits. The other direction uses the existing traversal, independently of the algorithm. This order avoids circularity.

## Assessment

The rank and the finite-round implication were independently checked. This proof removes sorted lists, their well-ordering proof, unrestricted simultaneous deletion and the intersection of its survivors. It adds one computable function controlling the growth of a single comparison and iteration of that function. The bound may be large. It serves the proof only and the algorithm need never evaluate it. In particular the argument supplies no cutoff valid simultaneously for every visit of the query.

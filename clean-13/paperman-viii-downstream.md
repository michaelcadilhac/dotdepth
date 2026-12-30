# Paperman VIII — downstream uses of simultaneous attainment

The [indexed note](indexed/paperman-viii.pdf) combines the first two arguments in §6 and uses the last two in §7. The examples below explain the scope of the sufficient condition for repeated positions. See also the [continuation of the search](paperman-viii-visits-search.md).

## 1. Multiply realizations of the premise visit directly

For the duplicated visit of \(p\), take the realization \(U'\) supplied at the spelling and the realizations \(U_a\) supplied by the comparisons. Write \(v',v_a\) for their roots. As in §6, first move the lower branches to \(v_a\) when \(j>1\).

All these realizations have the same underlying visit and prescribed images. Their pointwise products and positive powers preserve the images by \(p^2=p\) and the comparisons by compatibility. The same holds for their \(\omega\)- and \((\omega-1)\)-powers by limits. On unchanged branches use \(U'\prod_a U_a^\omega\). For branch \(a\), use the two flanks from
\[
 U'\Big(\prod_{b<a}U_b^\omega\Big)U_a^{\omega-1},
 \qquad U_a^\omega\Big(\prod_{b>a}U_b^\omega\Big).
\]
Lifting at the indicated power puts the branch with middle \(z_a\) above the common root. This dispenses with \(H\) and its closure argument.

Check (2) once. For a nonempty list let \(h=\prod_a v_a^\omega\). All \(\pi(v_a^\omega)\) agree by augmentation, so \(\pi(h)\) is idempotent. For every left context \(u\), \(d=uv'\) satisfies \(\mu(dh)=\mu(d)\). Apply the two identities at the end of §6 in \(P\), where the idempotence is available. With no changed branch keep \(U'\).

All products use the same duplicated premise visit.

## 2. One visit of the joint comparison

At \(j>1\), follow one \((j-1)\)-path through \(q_1,\ldots,q_s,p_{\ge j}\), repeating requests as needed. Each request retains its higher subtree. Continue the old \((j-1)\)-branches and duplicated higher branches at the last vertex. Retain the lower branches at the source.

This gives \(r\le_{j-1}z_1\le_{j-1}\cdots\le_{j-1}z_s\le_{j-1}v\) with one premise root \(v\). The sorted list in §6 allows one term to give way to \(s+2\) smaller terms. One power of \(v\) suffices for all branches. The separate level-one tests may still give different premise roots. The product in §1 works in both cases.

## 3. Decide realizability of all visits for any input tuple

First suppose that every edge has multiplicity one, recursively. All finite visits being realizable implies generation. For each \(n\), start one branch for each forest root and traverse each node's list \(n+1\) times. Start a copy of the higher visit at every occurrence. Branch to the children after the last traversal. Retain a traversal constant on the first \(n\) languages of the node's level, keeping the higher visits at the selected occurrences. Each selected representative lies below every selected child representative by transitivity.

Take simultaneous limits of the fixed finite selection. The node lists now consist of equivalent representatives. Working from the innermost attachments outwards, apply attainment once per edge at the same source. This proves the implication required by §7. The other direction follows from §§5–6.

For arbitrary multiplicities, replace each edge's positions by one position with their disjoint union as its forest, recursively. This preserves exactly the visits with their images. Run §7 on this new tuple. This decides whether every visit of the original tuple is realizable. Generation of the original tuple is a separate issue.

## 4. Compute simultaneous permission sets and use the new bound

Fix a root image \(s\) and one type \(R_i\) on each of finitely many root levels. Suppose all attachments have multiplicity one recursively. Compute the componentwise maximal families
\[
                     (R_i(x))_i,\qquad \mu(x)=s.
\]
The common \(x\) matters.

For each family of nonempty \(U_i\subseteq K_{R_i}\), put on edge \(i\) a single position consisting of disjoint copies of the forest of \(R_i\), one labelled by each member of \(U_i\). By the preceding argument the search decides whether some common \(x\) with \(\mu(x)=s\) satisfies \(U_i\subseteq R_i(x)\) for all \(i\). Maximality forces equality throughout.

If a maximal family contains all the requested entries and \(n_i\le N(U_i)\) on every edge, apply §3 successively to generate all the lists at the same \(x\). If no maximal family contains the entries, deletion rules out generation. The remaining cases can go either way.

**The bound can be exact.** Take the trivial base, \(A=\{a\}\), \(M=\{1,0\}\), \(\mu(a)=0\), and root image \(1\), forcing \(x=\varepsilon\). A single level-one node with two edgeless attachments gives \(K=M^2\) and \(U=\{(1,1),(0,0)\}\). Equivalence preserves nonemptiness. If \(U=XBY\), all three factors contain the identity, whence \(B\subseteq U\) and \(N(U)=3\). Every list of length three is generated. At length four the edge is saturated and only diagonal tuples are generated, even though all lists from \(U\) have realizable visits.

**The bound can be conservative.** With the same base and alphabet take \(M=C_3=\langle g\rangle\), \(\mu(a)=g\), and one edgeless attachment. At the empty word the full set \(M\) is permitted, so \(N(M)=1\). Yet every pair is generated there. Merge the three unit entries around the desired first entry, then independently around the second at the other index and multiply the outputs. The pair \((g,1)\) also shows why combining positions cannot simply replace a tuple in §4. A single position receiving both images has at least two coordinates, increasing the edge order.

**Open direction.** At an idempotent source \(h\) with diagonal position value \(e\), the rectangle argument starting with \(\{e\}\) already gives every list from \(eR(h)e\) through length \(|K_R|-1\) with the diagonal old tuple. Can one use such local sets, along with the maximum factor bound, to handle repeated positions in auxiliary comparisons without reconstructing the entire generation relation? The separation queries themselves need only one position.

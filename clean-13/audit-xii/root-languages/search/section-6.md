# Paperman XII, §6. Which root words must we retain?

This proposal uses §§1–5 and the unchanged augmentation lemma. Fix \(k\), either separation procedure and the augmented morphism \(\mu\), so \(\mu(x)=\mu(y)\Rightarrow x^\omega\equiv_{\mathcal V}y^\omega\) by (*). Targets \(T\) are normalized, rooted at zero and within the bounds of §4. Input reduction and enumeration of lifts are unchanged. Intermediate \(t\in K_T\) need not be reduced.

## The result of the computation

For reduced \(t\) the possible roots of realizations with projection \(t\) are exactly the \(u\) with \(t\in D_T(u)\), by §4. We want to know whether even one such root exists. A level-one merge will require a separate question for each level-one vertex of the middle. We compare a regular language for the premise with one for a tree built from the middle at that vertex. By the pairs lemma the question is whether there are profinite words \(v,z\) in the respective closures with \(v\le_1 z\) for the \(\mathcal W_1\) oracle, or \(v\equiv_{\mathcal V} z\) for the base oracle. Both words may vary with the vertex. This is why we compute languages even though the final decision asks only for nonemptiness.

A tree map \(f:U\to T\) preserves vertex levels and sends each \(i\)-arrow to a possibly empty directed path of \(i\)-arrows. A bidirected edge supplies both arrows. A first step at a new level cannot collapse. Level-zero roots correspond. Between trees rooted at the same positive level, the root may map to any vertex at that level. In the following claim and its recursion \(U\) is normalized, ordinary and rooted at zero, with unrestricted multiplicities. Composing a realization with \(f\) gives one on \(U\).

**Claim.** We can compute decreasing regular languages \(L_n(t)\), for \(n\ge0\), with the following guarantees.

* If \(t\in D_T(u)\), then \(u\in\overline{L_n(t)}\) for every \(n\).
* Given \(f\), we can compute \(r(f)\) such that for every \(n\ge r(f)\) and every \(w\in\overline{L_n(t)}\), some realization of \(U\) has projection \(t\circ f\) and root \(x\) satisfying
\[
 (dxy)^{\omega+1}\equiv_{\mathcal V}(dwy)^{\omega+1}
 \qquad\text{for all profinite }d,y. \tag{1}
\]

For ordinary \(T\) and reduced \(t\) take \(f=\mathrm{id}_T\). Nonemptiness at \(r(f)\) decides the question. The closure of the computed language represents exactly the possible roots up to (1). For general \(T\), the calculation of \(L_n(t)\) is independent of \(f\), so §8 can use it for all ordinary trees mapped into \(T\).

An accepted word need not itself be a possible root, even if it belongs to every approximation. See the one-edge example below. The empty contexts in (1) give the equality used in level-one lifting. The other contexts allow us to multiply answers. We need (1) only in the proof. The algorithm never compares all possible contexts.

## What suffices for one merge

Use the multiplication of projections from §4. The output tree \(T\) contains a distinguished \(j\)-child \(S\). The premise tree \(P\) has two copies in its place. Fix
\[
 p=(s,e,e')=p^2\in K_P,\qquad m\in K_S,\qquad g=(s,eme')\in K_T .
\]
The merge rule in §4 requires a common \(h=h^2\) at which \(p\) is generated and above which \(m\) is generated. For a fixed \(f\) we seek a sufficient condition for a realization of \(U\) with projection \(g\circ f\) without finding this \(h\).

A child \(a\) of the root of \(U\) is affected if \(f(a)\) belongs to the distinguished copy of \(S\). Duplicate each affected subtree, sending its two copies to the respective flanks, and send every other subtree to its unchanged copy. This gives \(f^+:U^+\to P\). Let \(X\) be the set of profinite words that occur at the root of a realization of \(U^+\) with projection \(p\circ f^+\). Every \(v\in X\) is the root of at least one realization with this prescribed projection on the **whole** duplicated source. For a subtree \(U_a\) mapping into the distinguished copy we identify that copy with \(S\). The set is closed under products by \(p^2=p\), and under limits by simultaneous extraction at all the vertices.

**Combining branches.** Suppose that for each affected \(a\) there are \(v_a\in X\) and a realization of the subtree \(U_a\) with projection \(m\circ f|_{U_a}\), rooted at \(z_a\), such that
\[
 z_a\le_{j-1}v_a\quad(j>1),\qquad
 z_a^{\omega+1}\equiv_{\mathcal V}v_a^{\omega+1}\quad(j=1).
\]
For every \(v\in X\) there then exist \(x\in X\) satisfying (1) with \(w=v\) and a realization of \(U\) rooted at \(x\) with projection \(g\circ f\).

*Proof.* Start with a premise realization at \(v\), retaining the left flank for every affected child. Process the affected children once, in any order. At step \(a\) multiply pointwise on \(U\) by a realization rooted at \(v_a^\omega\). Take unchanged branches from the premise there. For children already processed use their right flanks, and for those still to come use their left flanks.

At \(a\) use the product of its left flank from a premise realization at \(v_a^{\omega-1}\), its middle at \(z_a\), and its right flank at \(v_a^\omega\). Both premise roots belong to \(X\). The edge at \(a\) holds by
\[
 v_a^\omega\le_j v_a^{\omega-1}z_av_a^\omega
 \le_j \text{the root of that product},
\]
using lifting and the two premise edges. Thus the projection switches at \(a\) from \(e\) to \(eme'\) along \(f\). All other affected projections stay put since
\(ee=e,\ e(eme')=eme',\ (eme')e'=eme'\).
The unchanged coordinates are idempotent. Children mapping to the same vertex are processed separately.

The final root \(x=v\prod_a v_a^\omega\) belongs to \(X\). For no affected children use \(v\) alone. To see why every insertion preserves (1), recall that roots in \(X\) share one idempotent image. For one appended \(h=v_a^\omega\), let \(d\) be the prefix before \(h\), including an arbitrary left context, and \(y\) any suffix. Then \(\mu(dh)=\mu(d)\). By (*) we have \((dhy)^\omega\equiv_{\mathcal V}(dy)^\omega\) and \((ydh)^\omega\equiv_{\mathcal V}(yd)^\omega\). Since \((ydh)^\omega h=(ydh)^\omega\), we obtain \((yd)^\omega h\equiv_{\mathcal V}(yd)^\omega\), whence
\[
 (dhy)^{\omega+1}\equiv_{\mathcal V}(dy)^\omega dhy
 =d(yd)^\omega hy\equiv_{\mathcal V}(dy)^{\omega+1}. \qquad\square
\]

## Which comparisons supply these witnesses?

Fix a level-\(j\) vertex \(b\) of \(S\). The root of an affected subtree can map to \(b\) even when \(b\) is far below the root of \(S\). We must now use that subtree on its own, resetting its root \(a\) to level zero. We need a target for the resulting map.

Write \(\tau_b\) for the restriction of \(m\) to \(b\) and the entire branches attached there at levels \(>j\), as also used in §8. Start with a copy of \(\tau_b\), resetting its root to zero. Also attach by one ordinary \(j\)-edge the entire subtree of \(m\) rooted at the vertex in the block of \(b\) nearest the root of \(S\), keeping all descendants. Denote the result by \(C_b\).

This construction has a precise property. Every map from an ordinary subtree rooted at level \(j\) to \(S\) sending its root to \(b\) lifts uniquely to \(C_b\) after the source root is reset to zero, when each copied vertex is identified with its original and the new root with \(b\). This last identification is a function on vertices. It changes the root level. Indeed a higher first step must use a direct copy. A first \(j\)-step must use the \(j\)-child, which contains every vertex reachable from \(b\) at level \(j\), including \(b\) itself. This also works for a step originally collapsed at \(b\), since the entry of its block can reach \(b\). Neither kind of branch can cross its ordinary attachment backwards. Within the selected copy every vertex has its prescribed image. In particular a higher branch at \(b\) may be needed both immediately and after a collapsed step.

At \(j=1\) take \(q_b=C_b\). At \(j>1\) the required comparison is \(z_a\le_{j-1}v_a\). Join the root of \(C_b\) to the root of \(p\) by that ordinary edge, resetting the latter root to \(j-1\). For normalization move its immediate branches attached at levels \(<j-1\), each in its entirety, to the root of \(C_b\). Among the moved branches retain one copy for each distinct labelled tree. The result is \(q_b\). Fix computable orders for all these choices.

At a prescribed root \(z\) this last tree has a realization with the indicated projection exactly when \(C_b\) has one there and \(p\) has one at some \(v\ge_{j-1}z\). Indeed \(z\equiv_\ell v\) for every moved level \(\ell<j-1\). We can move the branches back and restore repetitions by copying.

For each affected child \(a\) with \(f(a)=b\), let \(\psi_a\) be the resulting map into the tree of \(q_b\). Its source begins with the entire subtree \(U_a\), resetting \(a\) itself to zero, with the unique lift just described. At \(j>1\) join this source to \(U^+\) by the same operation, keeping **all** moved source branches. Extend the map by \(f^+\), redirecting each lost target copy to its identical survivor. Consequently a realization of \(q_b\circ \psi_a\) supplies both \(z_a\) and \(v_a\in X\) at \(j>1\). At \(j=1\) it supplies just the middle at \(z_a\).

**Every merge of §4 supplies all these comparisons.** Given its witness \(h\), detach down to the block of \(b\) and use the representative \(z\) at \(b\) in block assembly. For a singleton block take the word witnessing generation of the subtree at \(b\). Thus \(h\le_j z\), the higher branches with their parent are generated at \(z\), and the entire subtree at the block entry is generated above \(z\) by equivalence in the block. After detaching any same-level branches, change the root level of \(\tau_b\) to zero and attach that subtree at the fresh level \(j\). This generates \(C_b\) at \(z\).

At \(j>1\), detach the lower branches of \(p\). Attach its remaining part, with root reset to \(j-1\), at \(z\), since \(z\equiv_{j-1}h\). Reattach the retained lower branches at \(z\) using the equivalences at their levels. These levels were absent. For each tree \(J\) at most \(|K_J|\) distinct restrictions were kept, so §4 permits all these attachments. We have proved \(q_b\) generated at \(z\) without reducing any untouched branch.

## One update on regular languages

Set \(L_0(t)=\mu^{-1}(t(\mathrm{root}))\) on finite words. Given \(L_n\), to compute \(L_{n+1}(t)\) use the following generators in \(A^*\times K_T\).

* Use \((c,\mathrm{diag}_T(c))\) for each letter.
* For every choice \(P,p,m,g\) above within the bounds of §4, use **all** \((w,g)\) with \(w\in L_n(p)\) provided the following holds for every level-\(j\) vertex \(b\) of \(S\), including its root.
\[
\begin{array}{ll}
 j=1 & L_n(p)\text{ is inseparable from }L_n(q_b)\text{ by the supplied class},\\
 j>1 & L_n(q_b)\ne\varnothing .
\end{array}
\]

More precisely \(L_{n+1}(t)\) consists of the words \(w\) for which \((w,t)\) belongs to the submonoid generated by these pairs. Include every root order, choice of positions and matching allowed in §4. The pair construction is the finite-word counterpart of the generators lemma of §5. The whole premise language can be used because the combining argument works starting from **any** \(v\in X\).

A finite calculation suffices. Each choice contributes a regular language with a fixed multiplier in \(K_T\). Take states \(K_T\), initial state \(1\), final state \(t\), and for a language \(L\) with multiplier \(g\) allow a transition from \(s\) to \(sg\) reading any word of \(L\). The empty path supplies the unit. Every language read by the update, including that for the premise, has index \(n\). The first update preserves the prescribed root image. All conditions are monotone under language inclusion, so the sequence decreases.

**Generated roots persist.** Induct on \(n\). The initial inclusion follows from soundness of generation. For each §4 merge at \(h\), induction gives \(h\in\overline{L_n(p)}\) and for each \(b\) a \(z\ge_j h\) as above in \(\overline{L_n(q_b)}\). At level one the pair \(h,z\) witnesses inseparability for either oracle. Thus the new language for \(g\) contains \(L_n(p)\), and its closure contains \(h\). Diagonal letters, products and limits now give the assertion by §5.

## How much of the calculation is needed for a given map?

To compute a sufficient depth for \(f\), list the maps for which we will need the claim one step earlier. These subcalls are \(f^+\) for every possible choice above, whether or not any child is affected, and \(\psi_a\) for each affected child. Make all choices independently of the comparison outcomes.

Put \(r(f)=1+\max r(\text{subcall})\), with empty maximum zero. Termination is proved below.

**Recovering realizations.** Induct on the calls. Consider one generator \((w,g)\) used at depth \(n\ge r(f)\). For a letter use the diagonal. For a merge the premise call at depth \(n-1\) gives \(v\in X\) satisfying (1) with \(w\).

At \(j=1\), for each affected \(a\), inseparability gives two profinite words agreeing on the base, one in each of \(\overline{L_{n-1}(p)},\overline{L_{n-1}(q_b)}\). Apply the premise and middle calls to these words. Equation (1) in the empty contexts supplies exactly the required equality of \((\omega+1)\)-powers at \(v_a,z_a\). The first of these two words need not be \(w\).

At \(j>1\) apply the middle call to any word in the nonempty comparison language. Restoring the lower branches gives \(v_a\in X\) and the middle at \(z_a\le_{j-1}v_a\). In either case combining branches gives the desired realization at \(x\) satisfying (1) with \(w\).

Multiply these realizations pointwise along a finite product. Equation (1) holds for its root by changing one factor at a time. For a limit of finite words extract the realizing words at all source vertices simultaneously. This proves the claim.

## Termination of the subcalls

Use the cost \(c_i(T,b)\) from the manuscript. It is the lexicographic pair consisting of the largest size of an ordinary \(i\)-branch at \(b\) and minus the number of such branches, or \((0,0)\) if none. At fixed largest size there are finitely many types with bounded multiplicities, so the costs are well ordered.

A maximum over paths ignores the repetition of a path when a branch is duplicated. Sorting the terms on a path allows one term to be replaced by two smaller ones when a new edge is introduced a level lower.

At a source vertex \(a\) and \(i\) strictly above its level put \(R_{k+1}(a)=0\) and, downwards,
\[
 R_i(a)=\left(\max_\gamma\operatorname{sort}_{\downarrow}
 [R_{i+1}(b): b\text{ on }\gamma],\ c_i(T,f(a))\right).
\]
Take all paths of \(i\)-edges starting at \(a\), including the initial vertex and the trivial path. Compare lexicographically, proper prefixes smaller. Decreasingly sorted finite lists over a well-order are well ordered. Indeed in an infinite descent with least possible initial head, the head and then its multiplicity stabilize. Deleting this fixed block contradicts minimality. Replacing one term by any finite number of strictly smaller ones decreases a list.

For the premise call at level \(j\), duplicating affected branches preserves the maximum path list at \(j\) and lowers the root cost by one in its second component. In the middle call each \(j\)-path from \(a\) was preceded by the original root, so loses its term. All \(R_{j+1}\) on the retained path are unchanged since the higher branches at \(a\) map into identical copies. Thus the root \(R_j\) drops in the premise call and in each middle call.

For a middle at \(j>1\) the copied premise root has the \(R_j\) of the premise call. On each \((j-1)\)-path the old root term thus gives way to one or two smaller terms. On lower paths only the initial term decreases. Moving an entire branch or redirecting a copy to an identical one preserves its internal ranks. For the premise alone there is just one smaller term at every lower level. Hence every subcall strictly decreases \(R_1\) at the root.

## Consequences for §§7 and 8

For ordinary \(T\) compute \(L_{r(\mathrm{id}_T)}(t)\) once for each reduced lift, with no replacements. The claim gives both directions.

For arbitrary \(T\), §8 needs to certify success with finitely many trees. For \(j>1\) the new \((j-1)\)-child in \(q_b\) can contain the entire premise. To use the compression argument, at \(j>1\) allow \(L_n(s')\ne\varnothing\) for some replacement \(q_b\preceq s'\) as in §8. That is, \(q_b=s'\circ\varphi\) for a tree map \(\varphi\) which does not increase costs at any vertex at levels strictly above that vertex's level. The root costs and multiplicities bound the options. Include every composite \(\varphi\circ \psi_a\) in the subcalls. Ranks decrease weakly under postcomposition by induction since the source paths stay the same. The strict decrease from the parent therefore persists. The identity replacement preserves the generated-root inclusion. The realization obtained from a replacement still has projection \(s'\circ\varphi\circ \psi_a=q_b\circ \psi_a\) on the source. Thus both guarantees hold with this update. By §8's traversal lemma, nonemptiness at every depth suffices for a projected realization. For each fixed ordinary map take the depth required by that map.

Here is a finite stopping rule. At stage \(n=1,2,\ldots\) choose \(B\ge n\) large enough to include all trees called in evaluating the depth-\(n\) entry at \(t\), enumerating the arguments without consulting their answers. Include every bounded normalized zero-root tree with each immediate root subtree of size at most \(B\). This is a finite table for fixed \(k,\mu\). Assign the empty language permanently outside. Even if \(q_b\) lies outside, form it and try all its replacements inside the table.

1. Iterate the same update \(n\) times on this table. Reject if the entry for \(t\) is empty.
2. Continue the same table until two successive **whole tables** agree. Accept if the resulting entry for \(t\) is nonempty. Otherwise increase \(n\).

The first decision uses exactly the unrestricted depth-\(n\) entry, by the choice of \(B\). For each fixed tree the finitely many Boolean conditions in its update eventually stabilize by monotonicity. The only languages used as factors, apart from letters, belong to premises with one more root child among the same types. Induction on unused multiplicities therefore gives eventual constancy of each entry. This works even without the table bound. In a finite table equality of the whole table is decidable by regular language equality and ensures no later change.

The restricted languages are contained in the unrestricted ones at every depth. Thus stable acceptance or an infinite run implies unrestricted nonemptiness at every depth, giving realizability. Conversely for reduced realizable \(t\), §4 gives generation, excluding rejection. Take the existence bound \(b\) from §8's compression argument. Once \(B\ge b\) and includes the input, the induction proving persistence applies to every generated entry in the table. Premises preserve the root subtree size bound. At level one the root subtrees of \(q_b\) all come from the middle. At higher levels a generated comparison has a generated replacement within the bound. Thus the stable entry is nonempty. This excludes an infinite run without computing the compression bound.

## Checks on the meaning of the statement

**Two branches with the same image.** Let two ordinary source leaves map to the same merged leaf. Only the two leaf coordinates are shown. The three rows in the combining argument are multiplied from top to bottom.
\[
\begin{array}{c|cc}
\text{root of factor}&\text{leaf 1}&\text{leaf 2}\\\hline
v&e&e\\
v_1^\omega&eme'&e\\
v_2^\omega&e'&eme'\\\hline
v v_1^\omega v_2^\omega&eme'&eme'
\end{array}
\]
At the second row, the premise rooted at \(v_1^\omega\) provides the left flank for leaf 2 even though the middle being used is for leaf 1. This is why each \(v_a\) must support the entire duplicated source.

**The word need not be the root.** Take the trivial base over \(\{a\}\), length modulo two, and a single ordinary level-two edge with \(t=(0,1)\). Since \(a\le_1 a^2\), lifting gives \(h=(a^2)^\omega\le_2 (a^2)^{\omega-1}ah\), whose right side has odd length modulo two. The merge with premise \(p=(0,0,0)\) and middle \(1\) is therefore available at \(h\). All its comparisons persist, and \(\varepsilon\) belongs to the premise language at every depth by the unit. Hence \(\varepsilon\in L_n(t)\) for all \(n\). But \(\varepsilon\le_2 y\) implies \(\varepsilon\equiv_1 y\), which precludes even one occurrence of \(a\).

**The first unchanged entry can be misleading.** Take the same alphabet and trivial base with the base oracle, and \(\mu(a)=0\) in the multiplicative monoid \(\{0,1\}\). Give the root value \(0\) and its \(r\) level-one leaf children value \(1\), for \(1\le r\le8\), the cap of §4. The entry is \(a^+\) for \(0\le n\le8-r\), then empty. Indeed a product needs a factor of root value zero with every child value one. No letter supplies it. A merge supplying it forces both flanks and the middle to be one, with the same request on \(r+1\) children. Its comparison has both values one and contains the empty word at every depth. Thus a nonempty premise suffices with the trivial base oracle. At eight children no duplication is allowed. This proves the assertion by downward induction on \(r\). The input \(r=1\) is reduced.

## Two variants for comparison

**Recursion on the given map.** For a single \(f\) one can instead calculate a language \(B_f(t)\) by the same submonoid formula. Use \(B_{f^+}(p)\) as the premise language. Check only the affected source children \(a\), using \(B_{\psi_a}(q_{f(a)})\) at each, or at \(j>1\) allowing each child independently to use \(B_{\varphi\circ\psi_a}(s')\) for any permitted replacement, including the identity. The premise language is still needed when no child is affected. The same decrease proves termination. Apply the two inductions above directly on the calls to obtain both guarantees without depth indices. Also \(L_n(t)\subseteq B_f(t)\) for \(n\ge r(f)\), by induction and monotonicity. This gives a direct ordinary procedure. For general inputs a bound on target sizes alone does not bound the source maps. At stage \(n\) one can run the finite table above to equality for positive decisions and try the \(n\)-th ordinary traversal of §8 by direct recursion for negative decisions. If the latter language is empty the input cannot be generated. If the projection is impossible, some traversal suffices to detect it.

**An alternative termination proof.** Enlarge the allowed moves just for this proof. Allow every permissible ordering of the children and cost-nonincreasing postcomposition on the target before and after each subcall, counting only subcalls. Use tree maps satisfying the cost inequalities of §8, ignoring labels. The options are finite by the root costs. Induct on the number of levels. With no positive levels there are no moves.

For each source vertex \(a\) on a path of level-one edges from the root, restrict the map at \(a,f(a)\) to branches attached at levels \(>1\), reset these roots to zero and lower all positive levels by one. This is a map with fewer levels. Let \(d_a\) be its maximum call length with the enlarged choices, finite by induction and finite branching. It cannot increase by postcomposition, since we allowed an initial postcomposition. Such maps restrict to the higher branches since their first edge cannot collapse or be crossed backwards.

Take the maximum of \(\sum_{a\in\gamma}3^{d_a}\) on level-one paths from the root, including the root, breaking ties by \(c_1\) there. A level-one premise repeats paths and lowers the cost. A level-one middle deletes the old root from each retained path. For a higher call the new root restricts to the corresponding call with one fewer level. Thus its exponent drops. In a level-two middle the new level-one child restricts to the higher premise call, whose exponent also drops. Two such terms sum to less than the old root term. Every other surviving term is inherited, possibly redirected to an identical copy or postcomposed. For a middle above two the old level-one branches move whole to the new root. Thus the pair decreases in all cases.

Here projection at the new root of a level-two middle removes the attached level-one child, leaving precisely the new lowest-level middle. At levels above two, deleting level-one branches commutes with moving and reducing the other lower branches, since they retain their full shapes and labels. Allowing all orderings avoids dependence on a particular ordering convention. The initial postcomposition option matters. A saturated root with only copies of a two-vertex chain may map to a root with just one leaf, permitting a duplication that was previously unavailable.

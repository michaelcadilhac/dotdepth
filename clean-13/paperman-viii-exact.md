# Exact generation for arbitrary tuples in Paperman VIII

This extends [the indexed version of Paperman VIII](indexed/paperman-viii.tex), with its section numbers and notation. It uses the same assumptions on the base and the same separation procedure. It changes the auxiliary shapes, the visits and the induction in §6.

**Claim.** Given an original shape \(B\), an arbitrary tuple \(b\in K_B\) and a finite morphism \(\alpha\), we can compute
\[
        \{\alpha(x)\mid b\in D_B(x)\}.
\]
In particular we can decide generation at some source. All multiplicities and their bounds in \(B\) are the original ones. We can also test whether a given formal merge has an actual witness, including its specified middle.

The reason to change the visits is that an edge at its multiplicity bound can only carry diagonal entries when it is the sole edge. Every visit may still be realizable. We keep this edge inside a requirement at the vertex. When testing a merge on it, we visit the whole middle forest and require the complete increased premise at a single vertex.

## 1. Two kinds of edges

Call the original shapes **black**. Fix the finite family consisting of \(B\), the edgeless shape and their closure under legal root increases, deletion of individual root positions (dropping an empty edge) and passage to an attachment. Finiteness follows by taking the finitely many underlying subshapes and the finitely many choices of root multiplicities. We may start with any finite list of shapes.

A mixed shape has a black shape \(B\) from this family at the root and, in addition, at most one **white** edge per level. White edges have the forests and multiplicities of §2. Their attachments are mixed shapes whose white edges use only strictly higher levels. The black shape of an attachment is unrestricted within the fixed family. In particular, the same level may occur on a black and a white root edge. These are distinct edges.

First assume that \(\mu\) already has the idempotent coordinate of §1 and that we seek only the image. The monoid of a mixed shape is
\[
             K_B\times\prod_{\text{white edges}} K_R^n .
\]
The root coordinate occurs just once. Use the generation rule of §2 on all the root edges together. A black edge has its original permission relation, using the original generation relations on its attachments. A white edge uses mixed generation on its attachments. The definition recurses on attachment height, then on the sum of the remaining root increases. With no white edges this is exactly \(D_B\).

The following facts from §§2–3 apply to the mixed relation.

* Products, limits, deletion and splitting at a cut hold on all edges. In particular, deleting all white edges sends a generated tuple at \(x\) to a member of \(D_B(x)\).
* A fresh white edge of multiplicity one can be appended at \(x\) with any permitted value while keeping the entire old tuple, even when the black shape has an edge at the same level.

Indeed the splitting argument for a forest only uses its own level to lift a cut and the induction hypothesis at its attachments. The splitting argument for a merge uses deletion on that particular edge. In the proof of attainment, an old merge is performed on an edge distinct from the added one. It therefore leaves the added list unchanged. The induction on old increases, the rectangle argument, the power monoid bound and the argument for limits of products use precisely these properties. Inducting on attachment height in place of available levels gives the same proof. No assertion of independence for two edges of arbitrary multiplicity is needed.

A **visit** reads only white edges as in §4. At each vertex it reads the whole black shape and value \((B,b)\). Realization at that vertex means \(b\in D_B(x)\). The comparisons along the steps are unchanged. For a shape with no white edges the sole visit asks for exactly the original generation assertion. For a fixed visit the conditions are preserved by simultaneous limits. Realizations of the same choices with different values multiply pointwise to a realization with the product values, by the relational morphism property of each \(D_B\).

## 2. Tests

Keep the spelling languages of §4 using both kinds of formal merges. On white edges keep the order \(c_i=(r(R),-n)\), or \((0,0)\) when absent. Count all coordinates of a white position, including those of its black attachments. The black shape at the current root contributes nothing to \(c_i\). In \(C\preceq t\) require equality of the black shape and its entire value at corresponding vertices. Compare the white edges and map their forests as in §4. This gives finitely many computable replacements and transfers visits with their black requirements intact.

Fix a formal merge of level \(j\) with idempotent premise \(p\). Write \(p_0\) for its root image.

* For a white merge form the tuples \(q\) of §4. Retain the complete black part of the selected attachment when appending the white \(j\)-subtree.
* For a black merge with middle \(m\in K_R\), form **one** tuple \(q\). Give it edgeless black shape with image \(p_0\) and a single white \(j\)-position consisting of the entire forest \(R\) labelled by \(m\). Each attachment \(S\) of \(R\) is now a vertex with black shape \(S\), its given tuple and no white edges. At an actual merge at \(h\), this position is permitted at \(h\) by the definition of \(m\in R(h)\). Hence \(q\) is generated there by attainment.

At \(j=1\) test inseparability of \(L_p\) from each \(L_q\) by the supplied procedure. At \(j>1\) use a single comparison \(C\) as follows.

1. Give the source edgeless black shape with image \(p_0\). Retain the white edges of \(p\) strictly below \(j-1\).
2. Put a single white position at \(j-1\). Its new root node carries all the \(q\)'s and the tuple \(p_{\ge j}\) consisting of the **whole black part of \(p\)** and the white edges of \(p\) at levels at least \(j\).
3. Hang the disjoint union of the former white \((j-1)\)-forests of \(p\) below the new node.

Test \(L_t\ne\varnothing\) for some \(t\) with \(C\preceq t\). In particular the black edges of the premise, whatever their level, are all kept together at the premise vertex.

## 3. Finite justifications

The finite basis of §5 applies to mixed tuples. The induction on \(i\) concerns only white levels. At its start the possible black shapes and values form a finite set, and each individual generation requirement is preserved by limits. At the induction step delete only large white edges. There remain finitely many projections because the black family is fixed. At the limiting source append the receiving white positions by attainment, retaining the black tuple. The proof constructing one receiving position near a class is unchanged. The higher list placed at the new node now contains mixed tuples, each with its own representative. The cut at the first class violating the finite agreement condition uses only the white forest order.

Take the shapes of the global list and the query. Close under root increases and the constructions of \(q\) at level one. Besides the original level-one white forests, the black rule supplies just the finitely many white copies of level-one black forests in the family. White promotion takes a subtree of one of these forests or of an original one. Its higher white edges come from an existing attachment. Root increases change no position type. These choices and the black family are finite.

Use the actual formal merges on this finite collection. As in §5, each generated value on it has every generating root in the closure of its spelling language. At a white merge each \(q\) is generated at the selected attachment representative by attainment. At a black merge \(q\) is generated at \(h\) itself. Thus the level-one tests hold. For \(j>1\), the new node can use the \(\equiv_{j-1}\)-class of \(h\). The premise vertex uses \(h\) by deletion, and the \(q\)'s use the representatives just described. Retain the old white \((j-1)\)-witnesses below this node. Delete the black edges and the white edges at levels at least \(j-1\) from the premise at the source and append the new white position by attainment. This generates \(C\). A tuple of the global list receives it and has a nonempty spelling language.

Thus every generated query has a finite justification.

## 4. The induction on visits

Take any set of formal merges passing its own tests. We prove the claim of §6 for the new visits. For every \(w\in\overline{L_t}\) there is a realization of the chosen visit whose root \(x\) satisfies
\[
          \pi((uxy)^{\omega+1})=\pi((uwy)^{\omega+1})
                 \quad\text{for every }u,y.                       \tag{2}
\]

Give a black shape the lexicographic rank
\[
       d(B)=\left(\operatorname{height}(B),
                  \sum_{\text{root edges}}(|K_R|-n)\right),
\]
where the edgeless height is zero and a nonempty shape has height one plus the maximum attachment height. The rank decreases under a legal increase and under passage to any attachment.

At a visit vertex with black shape \(B\) put \(R_{k+1}=d(B)\). For levels \(i\) strictly above its incoming level use exactly the recursion of §6,
\[
 R_i=\left(
 \max_{\text{paths of white }i\text{-steps starting here}}
     \operatorname{sort}_{\downarrow}
       (R_{i+1}\text{ at the vertices of the path}),\ c_i
       \right).
\]
Include the starting vertex, allow the trivial path and take incoming level zero at the root. Use lexicographic order with proper prefixes smaller. Decreasingly sorted finite lists over a well-order are well-ordered in this order, and replacing one term by finitely many smaller terms decreases the list. Replacement along \(\preceq\) cannot increase the rank.

Induct on \(R_1\). As in §6, prove the assertion for a spelling by treating its factors with the same visit choices and their respective values. This uses the generator cases at the current rank. Multiply pointwise, using (2) one factor at a time. Then take simultaneous limits of all the vertices. The unit and letters give diagonal realizations.

For a merge reading \(w\in L_p\), make the premise visit by duplicating the branches using the merged position for a white merge. For a black merge keep all white choices unchanged. Let \(H\) be the roots of realizations of this premise visit. Since \(p^2=p\), these realizations multiply and are preserved by limits. Their positive powers, \(\omega\)-powers and \((\omega-1)\)-powers therefore still realize the premise visit.

### Rank checks

For a white merge the duplicated visit lowers \(c_j\) with the same maximal list at \(j\). A branch read with its middle values in \(q\) loses its initial \(R_{j+1}\) term, just as in §6. The whole black value at each selected attachment is carried along. The argument uses only equality of its shape when computing the rank.

For a black merge the premise changes the black shape at the root from \(B\) to \(B^+\). The last rank \(d(B)\) strictly decreases. At each preceding level the initial term decreases on every path, with the remaining terms unchanged. In particular \(R_j\) strictly decreases, also when we retain only the white levels at least \(j\) on this vertex.

Consider now **any finite visit** of the black merge's \(q\). At the root and at every vertex of each white \(j\)-path, the black rank is strictly smaller than \(d(B)\). These shapes are edgeless or attachments of \(B\). There are no higher white edges there. Their \(R_{j+1}\)'s are therefore strictly smaller than the original root's \(R_{j+1}\), by the recursion on trivial paths. The whole sorted list at \(j\) is smaller than the old one, whatever the length of the traversal or the size of the new position.

For \(j>1\) visit the comparison by taking two \((j-1)\)-steps, from its source to \(q\), then to \(p_{\ge j}\). Keep the chosen visit of \(q\) there, the premise branches of levels at least \(j-1\) at the last vertex and the lower branches at the source. The old \((j-1)\)-branches are available at the last vertex by continuation in the new forest. The source has edgeless black shape and no white edges from \(j\) up. Its \(R_j\) strictly decreases, by the drop in black rank for a black merge and at latest by the absence of the white \(j\)-edge for a white merge. Each \((j-1)\)-path thus replaces the old initial term by at most three strictly smaller terms. Below \(j-1\) just the initial term decreases. All the visits needed for induction are strictly smaller, including after transfer to the replacement supplied by the test.

### What the comparisons give

Induction at \(w\) gives a premise realization with root \(v'\in H\) satisfying (2). For any of the indicated middle visits obtain \(v\in H\) and its middle root \(z\) with
\[
          z\le_{j-1}v\quad (j>1),\qquad
          \pi(z^{\omega+1})=\pi(v^{\omega+1})\quad (j=1).
\]
Indeed, at \(j>1\) apply induction to the transferred comparison visit on a spelling of the replacement. It gives \(r\le_{j-1}z\le_{j-1}v\). Move the lower white branches from \(r\) to \(v\), since \(r\equiv_i v\) for \(i<j-1\). The black requirement was already at \(v\). At \(j=1\) use inseparability, induction on the premise and middle visits, and (2) with empty contexts, as in §6.

For a white merge finish exactly as in §6. For each branch \(a\) using the merge take its own \(v_a,z_a\). Use \(x=v'\prod_a v_a^\omega\) with the premise realizations multiplied pointwise. Lift at the indicated power to place the middle subtree between its two flanks. At each vertex, multiplying the flank and middle values realizes the required black tuple by the product property of its \(D_B\). The root black value is unchanged and idempotent.

### Recovering an actual black merge

For each \(n\) use one branch of \(q\) per root of the middle forest. At every node traverse its attachment list \(n+1\) times, branching to the children after the last traversal. In the realization keep a traversal at each node constant on the first \(n\) languages of \(\mathcal W_j\). Each membership bit changes at most once on this path. Every selected parent representative is below every selected child representative by transitivity.

Take simultaneous limits of \(z,v\), the fixed premise visit and the selected representatives. The black attachment tuples are generated at the limits by preservation under limits. The representatives of each node are now \(\equiv_j\)-equivalent, and all the required inequalities hold. We have obtained **one** \(v\in H\) and **one** \(z\) with \(m\in R(z)\) and the comparison just displayed.

Write \(p_B\) for the black part of the premise on \(B^+\) and \(e,f\) for the flanks. Put \(h=v^\omega\) and \(a=v^{\omega-1}\). Then \(p_B\in D_{B^+}(h)\cap D_{B^+}(a)\) and \(p_B^2=p_B\). Deletion gives \(e\in R(a)\), \(f\in R(h)\). By lifting in §1,
\[
          h\le_j azh,\qquad
          emf\in R(a)R(z)R(h)\subseteq R(azh)\subseteq R(h).
\]
Hence the original black relation admits an actual merge at \(h\) from \(p_B\) with middle \(emf\). Its output \(g_B\) is the requested one since \(e(emf)f=emf\).

Take \(x=v'h\). At \(v'\) delete the right flank of \(p_B\), obtaining \(L\in D_B(v')\). Since \(Lg_B=g_B\), we have \(g_B\in D_B(x)\). Use the pointwise product of the premise realizations at \(v'\) and \(h\) for the white branches. Their values are unchanged since the corresponding entries of \(p\) are idempotent. This proves the black requirement and all white comparisons at the same root.

In either merge case each appended idempotent power preserves (2). To recall the calculation, for the prefix \(d\) before an inserted power \(h\), including any left context, \(\mu(dh)=\mu(d)\) by the common idempotent root image. In \(P\), omitting \(\pi\), the extra coordinate gives \((dhy)^\omega=(dy)^\omega\) and \((ydh)^\omega=(yd)^\omega\). The latter implies \((yd)^\omega h=(yd)^\omega\). Thus
\[
       (dhy)^{\omega+1}=d(yd)^\omega hy=(dy)^{\omega+1}.
\]
This finishes the induction.

## 5. Decision and finite projections

For a pure black query the single visit is the desired generation requirement. Generation implies finite justification by §3 above, and any justification implies realization by §4 above. The finite search of §7 of the visit proof therefore terminates and decides this query. This extends the search itself. It does not identify ordinary unmodified visits with exact generation.

The search also decides mixed queries in which all **white** multiplicities are one recursively. Indeed all visits being realizable gives actual representatives for all white positions by the same repeated traversal, now starting a copy of the higher visit at each attachment occurrence. Retain the copies at the selected representatives and extract simultaneous limits for the fixed finite selection. At each vertex we have its black requirement at that very word. Working from the inner attachments outwards, apply attainment once per white edge at that same word. The reverse implication follows by deletion and the definition of permission.

To compute a graph projection or handle an original \(\mu\) lacking the extra coordinate, use the finite root morphism
\[
                    \nu=(\mu,\delta,\alpha)
\]
onto its image, where \(\delta\) distinguishes the base idempotents as in §1 of the visit proof. For a varying base supply this extra coordinate, or the exact number of base idempotents if base separation is available. At each mixed vertex replace only the root coordinate by \(\nu\). The black part reads this root through its projection to \(\mu\) and keeps its original position monoids, permissions and bounds. An edgeless black vertex now specifies its \(\nu\)-image. White position monoids use the refined mixed coordinates and their own corresponding bounds. For enumeration count one coordinate for each root, whether original or refined. The size of each position monoid is bounded by \(|\operatorname{im}\nu|^{r(R)}\).

With no white edges the resulting relation at \(x\) is precisely the lift of \(D_B(x)\) with root \(\nu(x)\). Projection follows on generators, products and limits. Conversely, at a black generator at \(h\), lift the premise by induction on remaining increases. Its refined root \(\nu(h)\) is idempotent, so the same actual merge applies. Diagonal letters, products and limits lift directly. Thus no original multiplicity bound changes.

In the black rule for \(q\) give its root the refined premise image and disjoin over all choices of refined root images for the copied attachments lifting their original images. Use one choice for the whole comparison. Actual representatives supply these choices for completeness. In the repeated traversal project them back to obtain \(m\in R(z)\). In (2) and its verification use equality of \(\nu\)-images for the extra coordinate. All tests remain monotone with finite dependencies. Enumerating the possible refined root values and projecting gives the asserted set of \(\alpha\)-images.

## 6. Testing a specified actual merge

Fix \(p^2=p\) on \(B^+\) and a proposed middle \(m\in K_R\). Then
\[
\begin{aligned}
 &\exists h\quad h^2=h,\quad p\in D_{B^+}(h),\quad m\in R(h)\\
 &\qquad\Longleftrightarrow
 \exists v,\ V\subseteq K_R\quad
 p\in D_{B^+}(v),\quad m\in V,\quad V^2=V,\quad V\subseteq R(v).
\end{aligned}
\]
In the forward direction take \(V=R(h)\) by splitting. Conversely \(V=V^n\subseteq R(v^n)\) for every positive \(n\), and \(p=p^n\in D_{B^+}(v^n)\). Pass to \(h=v^\omega\).

Enumerate the finitely many \(V\). Ask for \(p\) at the black root and put one white position at the merge level with a disjoint copy of the forest \(R\) for each member of \(V\), labelled by that member, using pure black attachments. Take the finite disjunction over refined images when necessary. The mixed query has white multiplicity one. By attainment and deletion it tests exactly the simultaneous condition on the right. One may also fix any idempotent \(\alpha(h)\) by requiring that same image at \(v\).

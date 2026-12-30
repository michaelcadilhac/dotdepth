# Paperman XII · Writing one case for a whole family

[Expert note](paperman-xii.pdf) · [Source](paperman-xii.tex)

In a full paper, state what is obtained **simultaneously**. In the calculation, write only the coordinates that interact. When returning to the full statement, say why the calculation works for every index and what stays fixed.

## The main opportunity · [§3, attainment](paperman-xii.tex#L136-L198)

Keep the equality for $U+rS$ in view. Write the joint conclusion once. In the intervening calculations, one index for the equation suffices. There is no need to carry a second index for its group.

**One request.** Start with $1p=m$, where $m$ is one labelling of the entire branch. When $y=xa\delta e$ and $y\notin xF$, show why the split of $xp=y$ suffices.

$$
xp=xa,\qquad (xa\delta)q=y
\quad\Longrightarrow\quad x(p\delta q)=y.
$$

**Two equations.** This is the smallest useful case for the bound. If two intermediate targets at a cut agree, exchanging the suffixes lets each context reach the other's target. When proving preservation, follow one direction of the exchange.

* At a cut $vcw$, write $z_j=x_ja_j$ and $y_j=z_j\operatorname{diag}_S(c)b_j$ for the chosen factors. If $z_{j'}=x_ja$ with $a\in R_\alpha(v)$, append the suffix chosen for $j'$ to get $y_{j'}=x_ja\operatorname{diag}_S(c)b_{j'}$. A comparison on the right similarly takes the prefix chosen for $j$. In either case the inclusion for $R_\alpha$ gives $y_{j'}\in x_jR_\alpha(vcw)$. Interchange $j,j'$ for the reverse direction.
* At a split, take the case where both a prefix and a suffix have to be restored. For distinct parents $j,j'$ write $y_j=x_ja_j\delta_j e_j$ and likewise for $j'$. If the right child of $j$ can reach the left child's target for $j'$ using $f\in F$, then

  $$
  x_ja_j\delta_j f=x_{j'}a_{j'}
  \quad\Longrightarrow\quad
  x_j(a_j\delta_j f\delta_{j'}e_{j'})=y_{j'}.
  $$

  The multiplier in parentheses belongs to $B$. Omit the prefix or suffix when the corresponding child already has the original context or target. This includes unsplit equations. Reverse the indices for the other direction. Siblings still need their own reason, $y\notin xF$.

**All groups.** Return to the full list as soon as the pair condition is clear.

> Initially every context is $1$, so each request can reach every other request’s target. We impose the condition only among descendants of the same request. Individual solvability then makes the targets within each group distinct. This gives at most $N$ equations per group and $rN$ in all. We solve them all at once, keeping the prescribed labelling of $U$.

State the induction for arbitrary groupings. Keep the single $w$ in the definition of goodness. Applying goodness separately could give different words in the same $\alpha$-class. At $dhd$, if any equation needs splitting, split all that do. Apply the outer induction to the enlarged list at $d$ and transfer the whole solution to $h$.

The $r=1$ case of the opening equality cannot simply be iterated, since $S$ would already be present on the second application.

**Merging back · [§3](paperman-xii.tex#L161-L162).** Factor the entire premise $p=LfV$ once at $h$. The new middle $V_a m L_b$ is permitted since $h^3=h$. Display the calculation for the merged branch with flanks $a,b$.

$$
L_a f_a(V_a m L_b) f_b V_b=p_a m p_b.
$$

> Every untouched entry $c$ is restored as $L_c f_c V_c=p_c$. Repeat for the other split pairs at the same $h$. The next premise need not be idempotent.

**Using the theorem · [§§2, 4](paperman-xii.tex#L286-L290).** Here literal iteration is available. Show one application to an extra branch at $z$. Each application preserves $z$ and all earlier labels. In $q$, the branches of $\tau_v$ lie above level $j$, and $m[v]$ enters at $j$. For $j>1$ the remaining premise enters at $j-1$ and the moved branches at lower levels. After removal of identical repetitions, at most $|K_S|$ labels of each fresh type have to be appended.

## One occurrence, one common root · [§4](paperman-xii.tex#L324-L339)

Duplicate every affected branch of the source in $f^+$, and take $H$ to be the roots realizing the entire premise $p\circ f^+$. Give the middle argument for **one occurrence** $a$ with $f(a)=b$. Explain once how the comparison at $b$ supplies $z_a$ and a premise root $v_a\in H$. Keep both cases $j=1$ and $j>1$. The merge must pass the test at every $b$ on the same set of merges. In the modified tests each comparison may use its own replacement.

> Repeat for every occurrence, including occurrences with the same image $b$. The words $v_a$ may differ, but they all belong to $H$. Take the occurrences in a fixed order and put $x=v'\prod_a v_a^\omega$.

Fix one occurrence again. Write $x=x_1v_a^\omega x_2$ and give the lifting calculation and the multiplication of its two flanks around $z_a$ once. Each occurrence uses this very $x$. The remaining branches come from a premise realization at $x$. The common product is what makes the separate calculations compatible.

For the [context equality](paperman-xii.tex#L299-L303), check one appended power with arbitrary left and right contexts. The prefix still ends in a root in $H$, so $\mu(dh)=\mu(d)$ at every step. The reason for **both** contexts is clearest with two factors. Inside the equality, replace $x$ by $w$ in $uxx'v$, then $x'$ by $w'$ in $uwx'v$. This handles products of any length on the same map $f$. At a limit extract all vertices together.

## One block or one level · §6

**[Traversals](paperman-xii.tex#L357-L362).** For a fixed $n$ expand every nonroot block, including singletons, into an ordinary path with $n+1$ traversals. Attach higher branches at every occurrence and outgoing branches of the same level after the last traversal. Take one realization of the resulting tree. Focus on one block path. Each of the first $n$ languages changes membership at most once, leaving an intact traversal among $n+1$.

> Keep this traversal and make the same choice recursively in the higher branches at its retained occurrences. The ordinary $i$-branches at the end remain accessible by transitivity. Take simultaneous limits at the original vertices.

This lets the writer omit all indices for nested copies. Separate realizations of different paths could disagree at their attachments.

**[Higher trees](paperman-xii.tex#L403-L404).** Describe the decision for one level $j>i$. Eventually $x_n\in\overline{H_j}$. If any root $j$-branch exceeds $|U_j|$, delete **all** of them. This leaves the level vacant and replacing the whole family by $U_j$ strictly lowers the maximum size.

> There are finitely many levels. Pass to one subsequence fixing the deleted levels and the bounded remainder. At the limit $x$, append one $U_j$ for each deleted level.

**[Combining maps](paperman-xii.tex#L409-L413).** Show how one top vertex $v$ uses a matching joined root $b$. Each joined root reaches every other joined root and every possible image of an outgoing ordinary $i$-branch. Only higher costs are checked at $v$.

> Thus each vertex may use its own matching root. If the maps cannot be combined, some vertex fails at every joined root.

Keep the final quantifiers in that order. They give the one sequence of representatives needed for the limiting argument.

## Shorter opportunities, in reading order

* **[§1, base idempotents](paperman-xii.tex#L52-L53).** Show how to distinguish one pair. “Take the product of these morphisms over the finitely many pairs, restricting the codomain to the image.” Retain the separate explanation of what data suffice for varying bases.
* **[§2, normalization and multiplicity](paperman-xii.tex#L86-L94).** Move one endpoint of a least-level edge inside its component. Every word there is equivalent at that level, so the same argument applies at either end of every removed edge. For duplicates, restore one identically labelled sibling by copying its realization at the same parent. Restore the others in reverse order of deletion.
* **[§§2–3, equivalent representatives](paperman-xii.tex#L99-L102).** Fix the common class $[v]_i$ before showing how one vertex chooses its representative. In [splitting](paperman-xii.tex#L157-L159), for each $n$ maximize the total memberships on both sides among the first $n$ languages of $W_i$ over the eligible cuts at all representatives. Lift that cut to one other representative. No loss and maximality force agreement on both sides. “Lift from the same maximizing cut to every representative, then take simultaneous limits.”
* **[§3, splitting a merge](paperman-xii.tex#L153-L155).** Give the argument for a cut in the first copy of $h=hh$. For the second it suffices to say “Drop the other flank and prepend $g$, using $g(s,e')=g$.” This specifies both changes of side.
* **[§3, finite tests](paperman-xii.tex#L184-L190).** For (1) fix a single excluded labelling of $U+aS$. If it occurred at words agreeing with $z$ under arbitrarily many initial morphisms, it would occur at $z$ by passage to the limit. Take the largest index required by the finitely many labels and arities and by the permissions. Later, the [comparison with $h$](paperman-xii.tex#L227-L240) must include every labelling at each larger arity, so the enlarged solution transfers as a whole.
* **[§3, factorization](paperman-xii.tex#L219-L225).** Show one cut after the last qualifying child. “Repeat on the suffix” needs its next sentence. The first limit of a later piece cannot be equivalent to any earlier first limit. This gives a uniform bound on the number of pieces.
* **[§4, ranks](paperman-xii.tex#L312-L330) and [§6, replacement](paperman-xii.tex#L392-L395).** Trace one arbitrary new path back to an old path, including the trivial case. At $j$, duplication preserves the maximum list and lowers $c_j$. In the middle map the path loses the old root term. For $j>1$, at level $j-1$ the initial $R_j$ gives way to one or two smaller terms. Explain why the resulting decrease holds after taking maxima. Under replacement the source paths stay fixed and none of the costs increases. The threshold must include every candidate map before we know which test will pass.
* **[§§5–6, decision](paperman-xii.tex#L345-L351).** Run the argument for a single labelling by the augmented monoid. Enumerate all such labellings and project each accepted labelling as a whole. Individual images at different vertices cannot be combined freely.
* **[§6, covering](paperman-xii.tex#L429-L430).** Assuming no cover exists, choose for each $n$ a single word of $X_0$ for which the intersection of those among the first $n$ tests that contain it meets every $X_a$. Otherwise the finitely many such intersections give a cover. Show the choice of a witness in one $X_a$, then repeat for each target with that same word of $X_0$ and take simultaneous limits. Pairwise inseparability alone allows a different source for each target. For example, take $X_0=\{a,b\}$, $X_1=\{a\}$ and $X_2=\{b\}$ over the trivial base. Each pair with $X_0$ intersects, yet $A^*aA^*$ and $A^*bA^*$ form a level-one cover.

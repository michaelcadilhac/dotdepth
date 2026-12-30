# Paperman XII · When does one case suffice?

[Manuscript](paperman-xii.tex) · [PDF](paperman-xii.pdf)

The most useful examples are adding one request in §3, treating one branch at a common root in §4 and traversing one block in §6. Of these, the first requires a change to the induction hypothesis.

A useful check is to start with witnesses for the first $m-1$ requirements. Can the next step retain them, or transform them in a way that preserves all earlier conclusions? If each application chooses a new word, the proof owes an argument that the choices agree.

## One request in the proof of attainment

**Using attainment** · [§2](paperman-xii.tex#L129-L134) and [§4](paperman-xii.tex#L286). Append a permitted label at the same $u$, retaining the entire old labelling. Repeat while the multiplicity **before** each addition is below $N=|K_S|$ for its type $S$. This is exactly what builds the comparison at $z$ after removing repeated identical moved branches. It also explains why bottom-up construction on a reduced tree works.

**Proving attainment** · [§3](paperman-xii.tex#L136-L141). The case $r=1$ of the equality opening §3 assumes that $S$ is absent from the root of $U$. After the first addition this fails. XII obtains the one-branch theorem of §2 by comparing $r$ and $r+1$.

The [pair condition](paperman-xii.tex#L162-L196) can be explained for the descendants of a single request. At a cut, a forbidden exchange of targets on either side would give one in the original problem by restoring the chosen suffixes or prefixes. At a split, a violation between children of different equations lifts to their parents by restoring the omitted prefix and suffix. For siblings, the split itself required $y\notin xF$. Both checks apply separately to each group. Hence at most $N$ targets per group and $rN$ in total. The joint conclusion matters. Separate uses of goodness might choose different words in the same $\alpha$-class.

### An alternative that genuinely adds one request at a time

Keep XII's trees, generation and bound $N^2$. Set aside $N$ root copies of $S$ whose labels may be discarded. If $T$ already has at most $N^2-N$ copies there, the proposed step is

$$
(t,*)\in D_{T+NS}(u),\quad m\in D_S(\uparrow_i u)
\quad\Longrightarrow\quad (t,m)\in D_{T+S}(u).
$$

Here $*$ stands for any jointly generated list of $N$ labels. Fix $1\le r\le N$. Start with $U$ having no root copy of $S$. Adjoin $rN$ diagonal copies to its generated labelling. This follows by leastness. Duplicating a root branch of a tree without $S$ at the root preserves that absence. Thus all those merges can be repeated with the extra diagonal entries, which are idempotent at each merge source. Products and limits preserve those entries. For each request, use $N$ of the remaining copies, keeping the earlier answers and the unused copies in $T$. After $j$ steps there are $j+(r-j)N\le N^2$ copies. At $j=r$ these are precisely the prescribed labels at the same $u$.

To prove the step, follow one group of $n\le N$ equations satisfying the same hypotheses as in XII. Given a full label $s$ on $T+NS$ generated at $u$, seek a joint solution on $T+nS$ retaining $s|_T$. Induct on $N-n$ plus the unused multiplicities of the types present at the root of $T+NS$. Choose $\alpha$ at $u$ as in §3 for the permissions $D_S(\uparrow_i u)$ and all labels on $T+nS$. In the [factorization argument](paperman-xii.tex#L225-L238) use the graph for $T+NS$, keeping $s$ in the finite coordinate. In the preorder keep the permission tests and test $a\in D_{T+\ell S}(v)$ for **every** labelling $a$ and $n<\ell\le N$. Goodness returns only the restriction to $T$ along with the solutions. Restriction respects products, so the cut and the argument at $dhd$ are unchanged.

The unit and letters work as in XII. For a merge producing a retained entry, apply induction to its premise and repeat the merge using the arbitrary-premise lemma. If the output is one of the $N$ entries to be discarded, count just one flank among those $N$. Keep the other as an extra old branch. The premise is on $(T+S)+NS$ and fits the bound since the merge was legal. Its extra root copy lowers the induction parameter. Apply induction and delete the extra flank from the answer. This recovers all required entries. The price for removing the groups is distinguishing the input tree from the output tree throughout this proof.

Even a single request can split into several equations. Once their **joint** solution has been transferred to $h$, [merging back](paperman-xii.tex#L159-L160) is literal iteration. Merge one disjoint pair around its middle. Every other coordinate and the source $h$ survive. The resulting tuple may fail to be idempotent, which is precisely why the arbitrary-premise lemma matters.

## Other places where one step suffices

### One more branch at a common root · [§4](paperman-xii.tex#L323-L337)

Make the premise map $f^+$ for **all** branches using the merge. Keep the same set $H$ of premise roots throughout. Start at $x=v'$. Suppose $x\in H$ satisfies the context equality and the branches treated so far are realized there.

For the next branch $a$, the middle argument supplies $v_a\in H$ and $z_a$. Append $h=v_a^\omega$ to $x$. The context calculation applies at every step since every root in $H$ has the same idempotent image. Lifting gives

$$
xh\le_j (xv_a^{\omega-1})z_a h.
$$

Both outside factors belong to $H$. This realizes the new branch at $xh$. Multiply each earlier branch realization on the right by its right flank from a premise realization at $h$. Its parent becomes $xh$ and its label stays fixed since $(eme')e'=eme'$ pointwise. Take the unaffected branches from a premise realization at the final root.

The product $v'\prod_a v_a^\omega$ in XII already does this more briefly. Appending another power only extends the right factor of every earlier decomposition. Rebuilding $H$ for each branch would lose that property.

### One bidirected block · [§6](paperman-xii.tex#L355-L360)

Suppose $t\circ f$ is realizable for every map from an ordinary tree. Induct on the number of nonsingleton blocks in a normalized tree, allowing arbitrary multiplicities. For an ordinary target take the identity.

Choose a nonsingleton $i$-block with no nonsingleton block strictly below it. Replace just this block by an ordinary path traversing its vertices $n+1$ times. Copy the higher branches at every occurrence and put the outgoing ordinary $i$-branches at the end. The projection $g_n$ back to the original tree is a map because all vertices in the block reach one another. All copied subtrees are ordinary, so the number of nonsingleton blocks drops.

Every ordinary map into this new tree composes with $g_n$. Induction therefore realizes $t\circ g_n$ on the **whole** new tree. Each of the first $n$ languages of $W_i$ can change membership at most once. Keep a traversal with no change, its higher branches and the rest of the tree. Transitivity preserves the comparisons at both ends. Taking simultaneous limits gives the required realization. This isolates the one-block argument at the cost of an induction that XII's simultaneous proof avoids.

### One level in compression · [§6](paperman-xii.tex#L401-L402)

Fix $j>i$. By regularity, eventually $x_n\in\overline{H_j}$. Pass to a subsequence on which either all root $j$-branches have size at most $|U_j|$ or each term has a larger one. In the latter case delete **all** root $j$-branches. Repeat for the finitely many levels. Fix the bounded remainder on a final subsequence, pass to the limit at $x$ by deletion and closure, then append one $U_j$ for each deleted level by attainment. Every deleted branch there maps to $U_j$ and the maximum size strictly drops. Replacing just one large branch could leave the remainder unbounded and would not ensure a vacant level for attainment.

## Shorter observations and limits of the method

* **One pair of idempotents · [§1](paperman-xii.tex#L52-L53).** Separate one pair by a syntactic morphism. Taking a product onto its image preserves each previous distinction. This proves existence. For varying bases the qualification about supplying the coordinate or computing it still matters.
* **One duplicate · [§2](paperman-xii.tex#L93-L94).** Drop one identically labelled sibling branch. Copy the surviving realization to restore it with the same parent. Reduce bottom-up and restore in reverse order.
* **One cut in a block · [§3](paperman-xii.tex#L155-L157).** For each $n$, maximize the total number of memberships on the two sides once over the possible cuts at all representatives. Lift this same cut to an arbitrary other representative. Maximality prevents any gain. Repeat from that cut and take simultaneous limits. Independently chosen cuts need not give equivalent left and right factors.
* **One arity for transfer · [§3](paperman-xii.tex#L183-L188).** At fixed $n$ it suffices to choose $\alpha$ at $u$ for $D_S(\uparrow_i u)$ and $D_{U+nS}(u)$. These are the only two inclusions used to return from goodness to the prescribed source. Keep the tests of [larger arities](paperman-xii.tex#L225-L238) for the separate transfer from $d$ to $h$.
* **One piece of a Simon factorization · [§3](paperman-xii.tex#L217-L223).** The last qualifying child gives one piece with comparable limiting ends. Repeating on the suffix needs the extra observation that no later first limit can be equivalent to an earlier one. This bounds the number of pieces independently of the approximating product.
* **One target in covering · [§6](paperman-xii.tex#L427-L428).** For a fixed common source the branches can be attached separately. Pairwise inseparability alone does not supply that source. Over the trivial base take $X_0=\{a,b\}$, $X_1=\{a\}$ and $X_2=\{b\}$. Each pair with $X_0$ intersects, yet $A^*aA^*$ and $A^*bA^*$ give a level-one cover, each avoiding the other singleton.

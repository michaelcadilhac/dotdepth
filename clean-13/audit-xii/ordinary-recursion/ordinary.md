# Direct recursion on ordinary trees

The common mathematical source is [Paperman XII](../premise-middle/final/paperman-xii.tex) (337d3082), §§1–8, with its [PDF](../premise-middle/final/paperman-xii.pdf). Keep the two oracles, augmentation, uniformity qualifications, normalization, reduction and bounds of §§1–5 and Lemma 6.2.

## The ordinary result

Let $T$ be an ordinary normalized tree rooted at zero, with each subtree multiplicity within its generation bound $|K_S|2^{|K_S|}$. For the augmented morphism we can compute a regular language $L(t)$ for every $t\in K_T$ satisfying

1. If $t\in D_T(u)$ then $u\in\overline{L(t)}$.
2. For every $w\in\overline{L(t)}$ there is a realization with projection $t$ whose root $x$ satisfies (1) with $w$, that is, $(dxy)^{\omega+1}\equiv_{\mathcal V}(dwy)^{\omega+1}$ for every $d,y$.

For reduced $t$, Corollary 4.7 makes nonemptiness an exact test. Recursive premises need not be reduced.

## What to compute

For each subtree $S$ attached at the root of $T$ at level $j$ that admits one more copy within bounds, duplicate it to obtain $P$. Enumerate all orders, positions and matchings of Definition 4.1 and all $p=(s,e,e')=p^2\in K_P$, $m\in K_S$. Put $g=(s,eme')$. No generation test is involved.

For lifting (Lemma 2.3) we need a realization of the middle at $z$ and a premise realization at $v'$ with $z\le_{j-1}v'$ if $j>1$, or with $(v')^{\omega+1}\equiv_{\mathcal V}z^{\omega+1}$ if $j=1$. The premise realization used for lifting may differ from the one obtained from a given word of the premise language.

Reset just the root of the entire middle $m$ to level zero, keeping even its level-$j$ children. At $j=1$ this gives the comparison $q$, which we will compare to the premise by separation. At $j>1$ an ordinary $(j-1)$-edge expresses the required comparison. Join the premise as follows.

In a copy of $p$, detach all root subtrees of levels $\ell<j-1$. Raise the remaining root to level $j-1$ and attach it to the reset middle by a $(j-1)$-edge. Attach the detached subtrees directly to the root of the reset middle, retaining one copy of each ordered tree $J$ per distinct restriction of $p$. Fix orders and survivors effectively. The result is $q$. The existing branches have levels at least $j$, the copied root is alone at $j-1$ and each moved tree contributes at most $|K_J|$ copies at a vacant level. All bounds hold. Leave $P$ itself unchanged.

As in Lemma 5.3 use products of diagonal letters and merge outputs. A merge contributes every $(w,g)$ with $w\in L(p)$ if

- $j=1$ and $L(p)$ is inseparable from $L(q)$ by the supplied class, or
- $j>1$ and $L(q)$ is nonempty.

The words with product value $t$ form $L(t)$. Compute them together on the finite state set $K_T$ with initial state $1$ and final state $t$. A generator language of value $g$ labels transitions $s\to sg$ for every state $s$. The empty path supplies the unit. Only $L(p)$ and $L(q)$ require recursive calls.

## Why both calls terminate

Use the rank in [§6.6](../premise-middle/final/paperman-xii.tex#L493) on the tree itself. For $i$ strictly above the level of $a$, the cost $c_i(T,a)$ is the largest size of an ordinary $i$-subtree attached there and, second, minus their total number, with $(0,0)$ for none. For the finitely many trees of at most a fixed size each multiplicity is bounded. Thus these pairs are well-ordered. Starting with $R_{k+1}=0$, take

$$
R_i(a)=\left(\max_\gamma\operatorname{sort}_{\downarrow}
 [R_{i+1}(b):b\text{ on }\gamma],\,c_i(T,a)\right)
$$

over paths of $i$-edges starting at $a$, including the initial vertex and the trivial path. Compare lexicographically with proper prefixes smaller. In an infinite descent of sorted lists with least possible initial head, the heads and then their multiplicities eventually stabilize. Removing this common block contradicts minimality. Replacing one entry by finitely many smaller ones decreases the sorted list.

For $P$ the maximum list at $j$ is unchanged. Duplication lowers the root cost there. In the tree of $q$ prefix the original root and its edge to $S$ to any $j$-path from the reset root. The retained terms are unchanged because their higher branches are unchanged. Thus the maximum list drops. Both new root ranks at $j$ are strictly smaller.

For $j>1$ the joined premise root retains the rank of $P$ at $j$. Every $(j-1)$-path starting at the new root therefore replaces the old root term by two smaller terms, or by one on the trivial path. Below $j-1$ each surviving path has only its root term decreased. Removing repetitions may increase the cost but the list takes precedence. For $P$ this last comparison applies at every level below $j$. Both calls decrease the root rank at level one, so finite branching gives termination.

## Why generated roots survive

Induct on this rank. For a merge of Definition 4.1 let $h^2=h$, $p\in D_P(h)$ and $m\in D_S(z)$ for some $h\le_j z$. The reset middle is generated at $z$ by the singleton-root invariance in the proof of Lemma 4.2 (line 205). This changes no multiplicities.

For $j>1$ detach the lower branches of $p$ at $h$ and reset the retained root to $j-1$. Since $z\equiv_{j-1}h$, the retained premise and all the moved branches are generated above $z$ at their respective levels. The attachment theorem applies by the vacant levels and counts established above. Thus $q$ is generated at $z$. This joining argument applies to any generated tree at $z$ with root level zero and all its root branches at levels at least $j$.

Induction puts $h,z$ in the respective closures. At level one $h\le_1 z$ and hence $h\equiv_{\mathcal V}z$, so either oracle test succeeds. Otherwise $L(q)$ is nonempty. Thus $L(p)\subseteq L(g)$, giving $h\in\overline{L(g)}$. The unit, letters, products and limits now give the first assertion by Lemma 5.3. In a convergent sequence of generating products the finite component is eventually $t$.

## The single-branch calculation

This calculation concerns realizations on ordinary trees, without multiplicity restrictions. Suppose $p=(s,e,e')=p^2$ is the projection of a realization $\beta$ at $v'$ and $m$ that of $\gamma$ at $z$. Assume $z\le_{j-1}v'$ if $j>1$, or $(v')^{\omega+1}\equiv_{\mathcal V}z^{\omega+1}$ if $j=1$. Then $g$ is the projection of a realization at the idempotent $(v')^\omega$.

Indeed, use $\beta^\omega$ at the root and unchanged subtrees. On the merged branch use $\beta_L^{\omega-1}\gamma\beta_R^\omega$ with $L,R$ denoting the two copies. If $y_L,y_R$ are the two flank roots in $\beta$, then Lemma 2.3 and the two premise edges give $(v')^\omega\le_j(v')^{\omega-1}z(v')^\omega\le_j y_L^{\omega-1} z y_R^\omega$. The projection follows from $p^2=p$.

For any idempotent $h$ with $\mu(xh)=\mu(x)$, the root $xh$ satisfies (1) with $x$. Indeed, writing $D=dx$, augmentation gives
$(Dhy)^\omega\equiv_{\mathcal V}(Dy)^\omega$ and $(yDh)^\omega\equiv_{\mathcal V}(yD)^\omega$. Thus $(yD)^\omega h\equiv_{\mathcal V}(yD)^\omega$ by $h^2=h$. Consequently
$$
(Dhy)^{\omega+1}\equiv_{\mathcal V}D(yD)^\omega hy
\equiv_{\mathcal V}D(yD)^\omega y=(Dy)^{\omega+1}.
$$

## Recovery

For a merge generator $w\in L(p)$ obtain by induction a realization of $p$ at $v$ satisfying (1) with $w$. We also need a premise realization at $v'$ and a middle at $z$ as above.

For $j=1$ take a pair in $\overline{L(p)},\overline{L(q)}$ witnessing inseparability by Lemma 2.2. The words agree on the base for either oracle. Apply induction to both and use (1) with empty contexts to get the required agreement of powers. The premise word of this pair need not be $w$. For $j>1$ apply induction to any word in $L(q)$. The joining edge gives $z\le_{j-1}v'$. Move the lower branches back since $z\equiv_\ell v'$ at every moved level and restore deleted repetitions by copying. This realizes the whole premise at $v'$.

Keep the left flank in the realization at $v$ and multiply by the single-branch realization at $(v')^\omega$. The projection is $g$ by $p^2=p$. Both premise roots have the same idempotent image, so the new root satisfies (1) with $v$, hence with $w$. Use diagonals for letters and the unit. Multiply realizations pointwise, changing one factor at a time in (1). Take simultaneous limits at all vertices for the closure. This proves the second assertion.

Normalization, reduction, testing all lifts and restriction to the original vertices now give the ordinary decision of §7.

## Arbitrary targets in §8

An ordinary path can follow a bidirected edge back and forth, carrying the endpoint labels alternately. For a whole block we repeat a list of its vertices. Introduce tree maps to record where the labels come from, then give their pullback property and the traversal argument of Lemma 8.1.

At stage $n\ge1$, form the ordinary tree and projection obtained by the specific $(n+1)$-fold traversals in that proof. Reduce this projection under the already augmented morphism even if the original projection was reduced. Apply the ordinary nonemptiness test. Reject the lift on failure. Otherwise test the next finite set $E$ exactly as in §8. The traversals use only the repetition count. If they all succeed, the proof of Lemma 8.1 takes limits and gives a realization. Thus rejection is exact for negative instances. Acceptance still needs its own proof.

**Comparisons for acceptance.** Keep the constructions in [§6.3](../premise-middle/final/paperman-xii.tex#L433) and §8 for all level-$j$ vertices $b$ of the middle. Use the same join of the premise as above, now starting from $C_b$ rather than the reset middle. Here $C_b$ has the higher part at $b$ reset to zero and $m[b]$ attached by a $j$-edge. A branch at a source child $a$ landing at $b$ can use higher edges directly or after a collapsed $j$-step, hence the two copies.

For a genuine merge, $C_b$ is generated at some $z\ge_j h$ as in [the first half of the current persistence proof](../premise-middle/final/paperman-xii.tex#L482). Detach down to the block of $b$, take its representative there, remove the ordinary $j$-branches of its component and reset its root to get the higher part. The whole $m[b]$ is generated above that representative by equivalence within the block. Attach it at the vacant level. The joining argument now gives $q_b$ at $z$. This proves the fact needed in Lemma 8.7, without using the ordinary language for any nonordinary tree.

**Descent for acceptance.** In [Lemma 8.3](../premise-middle/final/paperman-xii.tex#L602) keep the stronger assertion for every tree map $f:U\to T$ from an ordinary normalized source rooted at zero, without any source multiplicity bound. Use the paths of $U$ with costs $c_i(T,f(a))$. For a merge, duplicate all children sent into the merged branch, giving $f^+$ into the premise. Use the branch map $\psi_a$ of [the printed construction](../premise-middle/final/paperman-xii.tex#L449), retaining all moved source branches. At $j>1$ postcompose it with the checked replacement map.

The same path argument works. Duplicating any selection of source branches preserves the maximum list at $j$, since each copy inherits its internal costs and higher costs at the root stay fixed. The target premise root cost at $j$ drops even when no source child is duplicated. The higher part in $C_b$ preserves all costs above $j$ at the reset root. Both copies preserve the required higher costs at the descendants. The joined premise retains its root costs from $j$ upwards. Redirecting an image to an identical survivor preserves internal costs. These are precisely the path and cost comparisons used above. Postcomposition can only decrease ranks by downward induction on levels.

**Recovery for acceptance.** For $w\in P_E(p)$, induction for $f^+$ gives a realization of the whole duplicated source at $v$ with (1) for $w$. For each affected $a$ the checks and induction give a realization of the whole duplicated source with the same projection $p\circ f^+$ at $v_a$ and a realization of the middle on that branch at $z_a$ satisfying the lifting hypothesis. Only the initial $v$ must satisfy (1) with $w$. At level one use the two words witnessing inseparability as before. At higher levels induction uses the replacement language and the composite map. Its projection is still $q_b\circ\psi_a$, so move the lower source branches back as above.

Keep all left copies at $v$. In order, for each affected $a$, retain both its copies in the premise realization at $v_a$, the right copies for earlier children and left copies for later ones. Apply the single-branch calculation to this restriction and multiply by the resulting realization at $v_a^\omega$. On each affected branch the projected product is $e^r(eme')(e')^s=eme'$ with $r\ge1$ and $s\ge0$, read along that branch. Every insertion preserves (1) since the initial premise root and the inserted powers share the same idempotent image. With no affected child use $v$ alone. Products and limits conclude as before.

The remaining argument with $P_E$, replacements and compression is unchanged. For reduced lifts, persistence for $P_E$ on bounded targets and existence of a sufficient $E$ give eventual acceptance. The auxiliary size bound still belongs only to the proof. Use the original output convention and base qualifications.


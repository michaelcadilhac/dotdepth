# Bounded duplication at a root

This is a separate result from the preceding proof search. The [exponential-bound proof](../../paperman-xii.tex) does not use it. Keep the permissions of every detached branch and the bounds on all other root types fixed.

Fix a root branch type $S$ and let $N=|K_S|$. Let $U$ have no root copies of $S$. If $(s,p_1,\ldots,p_r)$ is generated at $u$ on $U+rS$ with any finite bound on the number of root copies of $S$, then the same tuple is generated there with any bound $C'\ge rN$. We may first select and repeat entries of a generated tuple. Then $r$ counts all entries in the desired list, including repetitions.

## Finite derivations

Write $D'$ for generation with the desired bound. Use finite derivations with diagonals, binary products and the arbitrary-premise merges of §3. Also allow a change of source from $w$ to $v$ at a tree with old part $T$ whenever

$$D'_{T+aS}(w)\subseteq D'_{T+aS}(v)\qquad(0\le a\le C').$$

All these inclusions hold throughout a sufficiently fine finite-morphism class of $v$, by preservation under limits and finiteness. Allow any number of $S$-entries in a derivation for now. If every node has at most $C'$ such entries, its conclusion is generated under $D'$.

Every tuple generated with the original bound has such a finite derivation. By §3 take a finite product of generators with the same labels and a source close enough for the change to $v$. Recurse on merge premises by induction on unused original root multiplicities. The permitted middles are fixed.

At any node we may select or repeat its $S$-entries throughout the subderivation. Propagate the selection to both factors of a product. Omit both flanks of a discarded merge and repeat a retained merge once per requested copy, each time using fresh copies of its flanks at the same idempotent. Merges of other types preserve all these entries. Changes of source are independent of the selection.

## Shortening the derivation

Minimize the sum of the numbers of $S$-entries at all nodes among such derivations of the requested tuple. Fix a node $P$. On its path to the conclusion each of its entries is used exactly once. Products multiply by constants supplied by the other factor, and a merge of type $S$ joins two entries around a constant middle. All other steps leave these entries unchanged.

Consequently each final entry is a product of constants and distinct entries $z_1,\ldots,z_m$ of $P$, in their order in that product. If $m>N$, two prefix products immediately after $z_i,z_j$ with $i<j$ coincide. Removing the segment strictly after $z_i$ through $z_j$ preserves the final value.

At $P$ retain $z_i$ and discard $z_{i+1},\ldots,z_j$. Along the path to the conclusion fuse the consecutive entries containing this interval into one entry, retaining the prefix through $z_i$ and the suffix strictly after $z_j$.

* At multiplication on the left, select the leftmost of the corresponding entries of the other factor. At multiplication on the right, select the rightmost. Keep all entries outside the interval.
* Omit a merge internal to the interval, including its middle. At a merge crossing a boundary, join the outside entry to the fused one with the original middle. This also works after both endpoints occur in a single entry.
* Keep all other merges and changes of source. No source or old label changes, and arbitrary-premise merging applies.

No count increased, and the count at $P$ decreased. This contradicts minimality. Each of the $r$ final entries therefore uses at most $N$ entries of $P$, giving the bound $rN$ at every node.

## Consequence

To recover the square bound, increase only the root allowance for the chosen $S$ in the attachment proof, keeping all lower permissions and other allowances unchanged. The old part $U$ has no such root branch, so its generation is unchanged. For $r\le N$ the result above then returns the joint attachment to the original bound $N^2$.

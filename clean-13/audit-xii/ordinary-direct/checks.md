# Two checks on the changed computation

These checks by the coordinator supplement the [mathematical argument](science.md). They concern small inputs and do not prove the general claims.

## Why the ordinary theorem tests reduced projections

Take the trivial base and a unary alphabet. Let the morphism record occurrence of the letter, with values 0 and 1 under Boolean OR. At level one a star with $n$ leaves has multiplicity bound $2\cdot 2^2=8$. A comparison of a leaf uses just the singleton tree. Its language is nonempty for either middle value. With the trivial base the oracle test succeeds whenever the premise language is nonempty.

I computed the possible pairs of projection and word image for these stars. Start with the all-zero unit and all-one letter at each arity. For every pair at arity $n+1$, allow each choice of two distinct leaves and either middle bit, replace the two leaves by their OR with that bit and retain the word image. Close under coordinatewise OR. In this example the sets are invariant under permuting the leaves, so choosing each insertion position suffices. The computation gave these counts.

| Leaves | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Pairs | 2 | 129 | 65 | 33 | 17 | 9 | 5 | 3 |

For one leaf the projections are precisely $(0,0),(0,1),(1,1)$. The word image always equals the root value. With eight leaves only the diagonals occur. The projection with root 0 and eight entries 1 still comes from the empty word at the root and the letter at every leaf. It is unreduced. Reduction gives the one-leaf input with answer yes.

## Why traversals require another reduction

Take a one-element image monoid and trivial base. Below a level-zero root put a block of three level-one vertices. Attach one ordinary level-one leaf to each vertex of the block. The sole projection is reduced. In an ordinary traversal the three outgoing branches now share the terminal vertex as parent. They are identical, including after traversing any singleton blocks with the same repetition count. For their common tree $S$, $|K_S|=1$, so three copies exceed even the generation bound of two. Reduce the projected traversal before invoking the ordinary algorithm. This uses the already augmented morphism.

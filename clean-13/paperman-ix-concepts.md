# Paperman IX · Concepts used in the proof

[Seven-page note](paperman-ix.pdf) · [LaTeX](paperman-ix.tex)

This inventory includes the constructions, local terminology and proof devices specific to the note. It assumes the usual background in algebraic language theory, including polynomial closure, language preorders, profinite words, finite morphisms and factorization forests. Inclusion here makes no claim of priority.

## What changed

- In §3 each desired branch starts its own list of equations. The proof solves the lists jointly and keeps the quadratic cap. The [linear bound](paperman-ix-linear-bound.md) has a separate proof.
- Sections 2 and 4 use blocks and vertex levels throughout. The comparison attaches the whole premise and applies the reattachment of §2. Regular substitution defines the languages of the tests.
- Section 5 states the assertion for a class directly in terms of the first $n$ languages. Section 6 checks the context identity after each idempotent insertion.
- The sorted path rank, dependency search and Boolean corollary are unchanged.

## §1 · Half-level pairs

| Construction | Role |
|---|---|
| Extra finite coordinate of the recognizer | Equal images under $\mu$ ensure equal images of the idempotent powers under the base quotient $\pi$. This protects the comparison in §6. |
| Lifting | A reverse comparison one level down, or agreement of the $(\omega+1)$-powers on the base at level one, permits an insertion at the next level. |
| Common source | Several comparisons can require the same profinite word on the left. Equality of its monoid images alone is insufficient. |

## §2 · Trees and generation

| Construction | Role |
|---|---|
| Levelled tree, ordinary edge and block | The root has level zero. Every other vertex has the level of its incoming tree edge. Each ordinary edge requires a comparison. Its endpoint and any bidirected neighbours form a block of equivalent representatives. |
| Reattaching a lower edge | If a level-$i$ edge follows a level-$j$ edge with $i<j$, move its origin to the parent. The two possible origins agree at level $i$. This gives nondecreasing levels along branches. |
| Realization and labelling | A realization assigns profinite words satisfying the arrows. A labelling assigns monoid elements. It is realizable when it is the image of a realization. |
| Branch, type and multiplicity | A branch starts at an ordinary edge and contains everything below it. Its type retains levels, directions and child order but forgets labels. Multiplicity counts copies of one type at a vertex. |
| Labelling monoids and diagonals | $K_T=M^{V(T)}$ and $K_S=M^{V(S)}$ use pointwise multiplication. A branch excludes the parent. A diagonal has the same image at every vertex. |
| Input reduction and multiplicity bound | Remove identically labelled repetitions from the leaves upwards. At most $\lvert K_S\rvert$ copies remain per type. Generation allows $\lvert K_S\rvert^2$ for temporary copies. |
| Permission $R_S(x)$ | A branch may use a centre above $x$ and equivalent neighbours. At each chosen representative the remaining tree must be generated. |
| Generation $D_T(x)$ | The least family starting with diagonal letters and the unit and closed under products, limits and actual merges. The root image is $\mu(x)$. |
| Actual merge, duplicated tree $T^+$, flanks and middle | At an idempotent source, two copies in an idempotent premise become one. The flank labellings $e,e'$ and permitted middle $m$ give $eme'$. Root children can be reordered together with their labels. |
| Attainment and $D_n$ | For a type absent at the root, $D_n$ denotes generation with $n$ new copies. Attainment appends up to $\lvert K_S\rvert$ permitted labellings together, preserving the original generated labelling at its given source. On reduced inputs generation and realizability coincide. |

## §3 · Devices local to attainment

| Construction | Role |
|---|---|
| Generators, deletion and splitting | The generators are the unit, diagonal letters and actual merge outputs with their sources. Generation survives deletion of root branches. Generation and permission split at a prescribed cut. |
| Merge with an arbitrary premise | Splitting permits the use of a generated premise that need not itself be idempotent, while its source remains idempotent. |
| Lists of equations and forward shortcuts | The equations $x_ip_i=y_i$ are individually solvable. Exclude $y_j\in x_iR(u)$ for $i<j$ in the same list. This gives distinct targets within each list. Solve all lists together with the old labelling. |
| Remaining multiplicities | The induction parameter counts unused places on the new and old root types. Splitting one equation into two or duplicating an old branch lowers it. |
| Transfer at a fixed source | Choose a finite morphism $\alpha$ so that permissions and generated labellings for every allowed multiplicity at any source in the same class are also available at the prescribed source. |
| Good and bad pairs | Goodness asks for a joint solution somewhere in a fixed finite-morphism class, retaining the old labelling. Solvability is required at the given source and shortcuts are excluded throughout its class. |
| Splitting an equation for a merge | Replace an equation within its list by two consecutive equations for the flanks. Merging their solutions around the chosen middle restores the original equation. |
| Identical ends and a common idempotent | At fixed precision extract a product with identical end factors. Increasing the precision yields an idempotent at which to merge. |

## §4 · Finite tests

| Construction | Role |
|---|---|
| Formal merge | Retains the trees, flank positions, idempotent premise and middle of an actual merge, dropping the source and membership conditions. |
| Regular substitution defining $L_t(E)$ | Evaluate letters by their diagonals and each merge symbol by its output. In the preimage of $t$, substitute the language of its premise for each merge symbol. |
| Higher part $a_v$ and branch $L[v]$ | At a level-$i$ vertex of an $i$-branch, $a_v$ keeps only the higher outgoing branches, while $L[v]$ keeps the entire block of $v$ and everything below it. |
| Comparison $q$ | For each level-$j$ vertex $v$ of the middle $m$, attach $m[v]$ at $a_v$ by a $j$-edge. If $j>1$, attach the premise by a $(j-1)$-edge and reattach lower branches as in §2. Remove identical labelled repetitions only among moved branches. |
| Tree map $f$ and induced labelling $t\circ f$ | Preserve vertex levels and send each arrow to a possibly empty directed path of that level. Pulling back labels along a map commutes with pointwise products. |
| Cost $c_i(T,v)$ | Compare the largest size of an outgoing $i$-branch, then the negative number of such branches, counting repetitions. Use $(0,0)$ for no branches. Duplication lowers the cost. |
| Replacement $q\preceq t$ | A map from the tree of $q$ to that of $t$ pulls $t$ back to $q$ and does not increase costs at levels strictly above each vertex's level. Only replacement requires these inequalities. |
| Merge tests and query | At level one ask whether $L_p(E)$ is inseparable from $L_q(E)$ for the supplied class. At higher levels ask whether $L_t(E)$ is nonempty for some replacement of $q$. The input query is nonemptiness of its own language. |
| Dependencies | One step includes every formal merge into the trees of the relevant languages and their bounded root duplications, for all candidate replacements. |

## §5 · Compression

| Construction | Role |
|---|---|
| Finite basis | A finite list of generated labellings such that every generated labelling admits a replacement on the list. |
| Upper bound for branches under $\preceq$ | For each $\equiv_i$-class $D$ there are an $i$-branch $U$ permitted at $D$ and an integer $n$ such that $L\preceq U$ for every $i$-branch $L$ permitted at a source agreeing with $D$ on the first $n$ languages of $W_i$. |
| Branch size bound $b$ and finite set $F$ | Take the formal merges with actual witnesses whose output trees have root branches of size at most $b$. For sufficiently large $b$, the language of the generated input is nonempty and every member of $F$ passes on $F$. |

## §§6–7 · Soundness and decision

| Construction | Role |
|---|---|
| Survivors $E_r$ | Starting from finite $E_0$, simultaneously retain the merges of $E_r$ passing on $E_r$ to obtain $E_{r+1}$. |
| Maps from ordinary trees and repeated traversals | A labelling is realizable exactly when every induced labelling on a tree with only ordinary edges is realizable. Repeated traversals recover equivalence inside blocks by limits. The ordinary source has no multiplicity restriction. |
| Context identity | The realizing root and $w\in\overline{L_t(E_r)}$ agree under $\pi$ after taking the $(\omega+1)$-power in every two-sided context. Each appended idempotent preserves this identity. |
| Sorted path rank $r_i$ | Take paths in the ordinary source, counting the starting vertex. Sort the higher ranks on each path, take the largest list and pair it with the cost at the image vertex. |
| Premise map $f^+$ and maps for the middle | Duplicate affected source branches over the two flanks. For each affected occurrence remove its incoming edge and use the comparison at its image, composing with a replacement when needed. |
| Premise roots $H$ and their common root | The roots realizing the duplicated premise are closed under products and limits. Multiply the root obtained at $w$ by the idempotent powers of the roots obtained for the different middles. |
| Uniformity for a fixed map | Only finitely many smaller maps arise from a fixed $f$. One sufficiently late round works for all those calls, independently of the initial set and labelling. No common cutoff for all maps is asserted. |
| Search by dependency distance and stabilization | At radius $n$ start with merges reachable in at most $n$ steps. Accept survival to stabilization, reject failure within $n$ rounds and otherwise increase the radius. |
| Half-level, Boolean and covering queries | One ordinary edge encodes a comparable pair. A bidirected pair at the end of an extra edge encodes an equivalent pair after discarding the source image. Covering uses several ordinary branches or one larger block. |

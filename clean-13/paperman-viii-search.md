# Paperman VIII — shorter proofs under consideration

These alternatives are separate from the [seven-page note](paperman-viii.pdf). Section numbers refer to that version. The student and the proof audit favor using forests directly. The first three arguments below were audited together. The forest formulation was checked separately as a preorder on occurrences. A revised manuscript combining them would still need review.

## §4. Eliminate the current dependencies of the goal

Write \(F_x(S)\) for the test of a formal merge \(x\), and \(F_a\) for the query test. Each test is monotone with known finite dependencies. A set \(S\) justifies the query if \(F_a(S)\) and all \(F_x(S)\), \(x\in S\), hold. By §§5–6 a justification implies truth, and truth implies a finite justification.

Return the value of \(F_a\) if constant (evaluate on no dependencies and on all). Otherwise fix the entire current dependency list of the goal. Eliminate those symbols one at a time before recomputing the list. To eliminate \(x\), replace each remaining test \(F\), including the query, by
\[
 S\longmapsto F(S\cup\{x\mid F_x(S\cup\{x\})\}).
\]
Use the tests just before elimination. Store the substitutions and replay on demand. When replacing an occurrence of \(x\) in a dependency list include the dependencies of \(F_x\) other than \(x\).

Deleting \(x\) from a justification preserves it by monotonicity. Conversely the substitution restores a justification, including \(x\) precisely when its own test passes with \(x\) present. Thus either constant answer is correct. Every batch meets a finite justification while the goal is nonconstant, so a true query terminates.

On an infinite run, just before each batch assign true exactly to its members. The goal passes. Undo the preceding substitutions. The original goal and every included previously eliminated merge pass. Take a diagonal subsequence stabilizing membership of each merge. A merge never eliminated is absent throughout. Every other merge is eventually eliminated, so if present in the limit its test passes by finite dependence. The same holds for the goal. This gives a justification and hence a true query, contradicting the preceding paragraph.

The student suggested an even shorter last step. Take \(S\) to consist of merges present infinitely often in the restored assignments. Every member of \(S\) has been eliminated at some finite time since the batches are disjoint. For each fixed test, all its dependencies outside \(S\) are eventually absent. Thus monotonicity gives \(F_a(S)\) and, using arbitrarily late assignments containing \(x\), also \(F_x(S)\) for each \(x\in S\).

This argument needs neither enumeration of reachable symbols nor breadth-first scheduling. It trades the explicit rules and refutations for substitution in monotone tests and one diagonal extraction.

## §5. Multiply the individual powers directly

Keep (1) and the individual comparison \(v_a^\omega\le_j v_a^{\omega-1}z_av_a^\omega\). Instead of finding a common idempotent in \(H\), take
\[
                         x=v'\prod_a v_a^\omega\in H.
\]
For branch \(a\) replace its indicated power using the comparison. Both surrounding products, including \(v_a^{\omega-1}\) on the left and \(v_a^\omega\) on the right, belong to \(H\). Multiply the two flank realizations around the middle at \(z_a\). Unchanged branches use \(x\in H\).

Each inserted power is idempotent and preserves the prefix image, since every root in \(H\) has the same idempotent image \(p_0\). Apply the last identity of §5 successively in context. With no changed branches take \(x=v'\). This avoids the outer power, retaining the algebraic calculation with both rotations.

## §6. A subsequence suffices

For tuples using levels \(\ge i\), prove by descending induction that if \(x_n\to x\) and \(t_n\) is generated at \(x_n\), some tuple generated at \(x\) covers infinitely many \(t_n\), comparing counts from \(i\) up. This implies a finite global list and, near each \(\equiv_i\)-class \(D\), a finite list generated in \(D\). Otherwise escape the first \(n\) candidates, locally requiring agreement with \(D\) on the first \(n\) languages of \(\mathcal W_i\), and extract convergent sources.

Apply the escape argument directly to higher tuples at sources approaching the given **level-\(i\)** class. The induction hypothesis for \(i+1\) at the limit source supplies a tuple generated there. This gives the local higher list in the original class. The induction starts with \(M\) by finiteness and limits. By downwardness a position is permitted at \(x\) precisely when its nodes admit \(i\)-classes above \(x\), weakly increasing down branches, with attachments generated in the assigned classes.

One position permitted at \(D\) receives every position permitted near \(D\). Otherwise ascend among failures, satisfying each successive language whenever possible. The limit \(D\) still fails since its receiver would work for late classes below it. Every strict successor succeeds by construction.

Put the higher list at one \(D\)-node with the first \(n\) positions permitted at \(D\) as children. Some position permitted at a source agreeing through \(n\) escapes. Hence at some first node violating the higher list’s fixed agreement condition, the subtree escapes all children. Otherwise collapse uncut nodes to the root. The cut representatives converge subsequentially to a class strictly above \(D\) by monotonicity and finite disagreement. Its receiver is permitted at \(D\), hence belongs to the late child lists and receives the late cuts, a contradiction.

For bounded \(c_i\) fix a tuple subsequentially and pass to limits. Otherwise take \(c_i\to\infty\) along a subsequence. Append the receiver at \([x]_i\) by attainment to the higher tuple supplied by induction at \(x\) after deleting the \(i\)-edge. All late positions along the retained subsequence map independently to it. Higher counts are unchanged.

## §3. Two local cuts

Omit the nonemptiness test for \(L_p(E)\). A merge reading the empty language contributes no spelling. In fact remove all merges with empty premise language at once. Every \(L_t\) stays unchanged by induction on remaining increases. Thus a justification in the relaxed system prunes to one in the old system. Individual merge tests may change.

For \(j>1\), form \(C\) from \(q\). At each \(i<j\) put all former \(i\)-positions of \(p\) under one \(Q_i\), adding \(p_{\ge j}\) as a direct attachment when \(i=j-1\). Omit empty lists. Require \(L_t(E)\ne\varnothing\) for some \(t\) covering \(C\).

## The largest structural change — take forests as positions

Use a nonempty finite forest at level \(i\) for the type of a position. Each node has a **nonempty** list of higher tuple occurrences. At source \(x\), assign each node an \(i\)-class above \(x\), weakly increasing down branches. Generate each attached tuple at its own representative of the assigned class. Use separate coordinates, their product monoid and the same multiplicity bound.

This is the finite preorder formulation checked in the audit. Tie the occurrences at each node and order them by ancestry. Conversely a finite preorder with every principal downset totally preordered gives just such a forest on equivalence classes. The student preferred using forests directly.

* **Queries.** Keep \(r+1\) images and discard the extra source. Use a star with \(X_0\) at its center and \(X_1,\ldots,X_r\) at its children for a half-level. Use one node with the entire list for a full level. For the former visit the center once and branch there.
* **Coverage.** Use the disjoint union of the forests on each edge. Map nodes preserving weak ancestry and direct attachments as in VIII. Count shape roots recursively, counting a position type once per edge and retaining distinct occurrences. The count bounds syntax up to reindexing since every node has an attachment. Retain the unused multiplicity term.
* **Tests.** Promotion at an attachment takes the whole subtree rooted at its node. For \(C\) at each \(i<j\) take the disjoint union of the former \(i\)-positions of \(p\) as one position. At \(i=j-1\) add a new root with the sole attachment \(p_{\ge j}\), placing the union below it. Omit empty forests.
* **Soundness.** Visits continue at the node or below. The promoted subtree retains exactly those choices. The new root at \(j-1\) allows the step to the premise and then any of the old continuations. The same two smaller terms replace the original term in the rank.
* **Finite coverage.** At the maximal bad class place the higher list at one root above the receiving forests in the drawing. Its class is below theirs in the order. The list is nonempty by the edgeless shape. Cut subtrees at first failures are disjoint. Iterated promotions at level one give only subtrees of the original forests. For \(C\), use the actual root \(h\) at the new node and keep the former positions' witnesses above \(h\).
* **Splitting.** For each root lift the cut around the list of equivalent representatives, then use the cut at the last representative for each child. A child has only one parent, so these prescriptions agree.

This changes the intermediate shapes. The argument establishes the properties needed for the two queries. It needs no equivalence theorem for the auxiliary coverage tests.

## What remains

* Branching matters. Over the trivial base take the product of the syntactic morphisms of \((c+az+bz)^*, (cza)^*, (czb)^*\). The three profinite words \(c^\omega,(az)^\omega,(bz)^\omega\) have one image \(e\). Each preserves just the initial live state in the first partial automaton and acts as zero in the other two. Put \(u=(cza)^\omega,v=(czb)^\omega\). A node labelled \(e\) below children labelled \(\mu(u),\mu(v)\) in the order works at \(c^\omega\). The child images force incomparable alphabets, excluding a chain. At \(z^\omega\) each path works separately via \((az)^\omega\) or \((bz)^\omega\). A common parent would have to contain \(z\), use only \(c,z\), and belong to the closure of the first language. This is impossible.
* Keep the simultaneous equations. Over the trivial base with \(M=C_2=\{1,g\},\mu(a)=g\), a unary level-one position permits either value at \(\varepsilon\). At any multiplicity cap \(N\), an otherwise edgeless root with \(N\) positions generates only the unit tuple at \(\varepsilon\). No increase is possible and nonempty words cannot tend to the empty word. Raising the cap alone cannot give unrestricted simultaneous attainment.


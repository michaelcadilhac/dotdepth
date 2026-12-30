# Paperman VIII — proof search after the forest revision

Reference [seven-page separation note](paperman-viii.pdf), source 1db1052f. The following are candidates for a later revision. The PDF retains the proof accepted by the student.

The student prefers the single comparison in §3 and the alternative finite search in §4. The former uses one larger tuple, and the latter changes the elimination algorithm. The student favors retaining the current §5 and §6. Independent checks supported the single comparison, the one-sided identity, the diagonal argument and the counterexample. For §4 the independent check used all dependencies, while the version below uses minimal sets to limit the expansion. The proof of this refinement is included.


## §3. One comparison for the entire middle at \(j>1\)

Keep the separate tests at \(j=1\). For \(j>1\), build a single \(C\) from \(p\). Retain the root and all root edges strictly below \(j-1\). Replace the remaining edges by one position at \(j-1\). Its root bears \(p_{\ge j}\) and **all** the tuples \(q\) from the middle. Hang the former \((j-1)\)-forest of \(p\) below it. Require \(C\preceq t\) and \(L_t(E)\ne\varnothing\) for some \(t\).

At an actual merge use \(h\) at the source and for \(p_{\ge j}\). Each \(q\) is generated at its own \(z\) with \(h\le_j z\), so \(z\equiv_{j-1}h\). This is exactly what allows one node. Keep the witnesses of the old \((j-1)\)-forest above \(h\). Delete the higher edges down through \(j-1\) from the premise and apply attainment once to append this position.

Conversely, for each branch using the merge take the visit with two successive \((j-1)\)-steps from the new source to the corresponding \(q\), then to \(p_{\ge j}\). Keep the selected middle subtree at \(q\), and the duplicated higher branches and old \((j-1)\)-branches at the premise. Leave lower branches at the source. The first term of a \((j-1)\)-path becomes at most three smaller terms. Indeed the source now has no edges from \(j\) up, so its list at \(j\) is trivial and \(c_j=1\), strictly below the old count. The two other decreases are unchanged.

The realization gives \(r\le_{j-1}z\le_{j-1}v\). Since \(r\equiv_i v\) below \(j-1\), the lower branches transfer to \(v\), yielding \(v\in H\). Each use of this argument may choose a different realization. A single comparison can have a larger tuple monoid.

## §4. An alternative to storing substitutions

Start with \(B=\varnothing\). Take the finite union of \(B\) and the dependencies of the tests for \(a\) and the members of \(B\). Within it list the inclusion-minimal sets \(E\) on which the query and every merge in \(E\cap B\) pass. Reject if none exists. Accept if some listed set lies in \(B\). Otherwise add the union of the listed sets to \(B\) and repeat.

Every justification contains a listed set, by restriction to the finite union followed by minimization. A listed set within \(B\) is a justification. Hence each continuing round adds a new member of every finite justification. On an infinite run choose one listed set per round. Every chosen merge enters \(B\), so all subsequent choices containing it satisfy its test. The merges chosen infinitely often justify the query by monotonicity and finite dependence, just as in §4. A finite justification would follow, a contradiction.

This saves the substitution argument at the cost of potentially enumerating exponentially many alternatives. It changes the algorithm, so it is a separate option.

## §5. A one-sided identity

The claim for a spelling \(w\) with realizing root \(x\) can instead require \(\mu(w)=\mu(x)\) and
\[
 \pi((wu)^\omega x)=\pi((wu)^\omega w)\qquad\text{for all }u.
\]
The first equality follows from spelling. Taking \(u=\varepsilon\) in the second and using the idempotent coordinate gives agreement on \((\omega+1)\)-powers. This is enough for the level-one test.

For two factors with roots \(x,x'\), calculate in \(P\) and omit \(\pi\).
\[
 (ww'u)^\omega xx'=(ww'u)^\omega wx'
 =w(w'uw)^\omega x'=w(w'uw)^\omega w'=(ww'u)^\omega ww'.
\]
At the common root \(x=v'\prod_a h_a\), \(h_a=v_a^\omega\), each \(\mu(wh_a)=\mu(w)\). Hence \((uw)^\omega=(uwh_a)^\omega\) absorbs \(h_a\) on the right. Apply the claim at \(v'\) to get
\[
 (wu)^\omega x=w(uw)^\omega\prod_a h_a=(wu)^\omega w.
\]
Limits are unchanged. The two identities for arbitrary surrounding contexts at the end of §5 disappear, at the price of a calculation for products.

## §6. One diagonal argument

Suppose the assertion about one position fails at \(D_0\). At step \(n\), move to a failing \(D_n\ge D_{n-1}\) satisfying the \(n\)th language if possible, and otherwise stay put. Each membership bit stabilizes. A subsequential limit of representatives therefore gives a class \(D\) above every \(D_n\).

Put the higher list for \(D\) at a root of class \(D\) and hang the first \(n\) positions permitted at \(D\) beneath it. This position is permitted at \(D_n\). Hence some position permitted at a source agreeing through \(n\) with \(D_n\) admits no map into it.

Cut each branch at the first node violating the higher list’s agreement condition. Some cut subtree maps into none of the \(n\) positions, since all uncut nodes map to the root. Take simultaneous subsequential limits of the sources and cut representatives. Their classes are \(D\) and some \(E>D\). Every position permitted at \(E\) eventually appears among the \(n\), so the cut subtrees witness failure at \(E\). But any language distinguishing \(E\) from \(D\) would have been satisfied at its turn.

This saves the separate proof that the class \(D\) itself is a maximal failure. It still uses the greedy ascent.

## Why keep the attachment when passing to its subtree?

At a node with two attachments one might try to force descent by deleting the selected attachment from the copy of the node in \(q\), retaining the other. This gives false positives at the first full level, even testing both choices.

Use \(A=\{a,b,c\}\) and the trivial base. Keep the contiguous factors of \(ab,ba,acb,bca\), including \(\varepsilon\). Collapse the rest to zero and identify \(ab=bca\), \(ba=acb\). This is a congruence since every nonempty extension on either side of any of the four displayed words goes to zero. The monoid has 11 elements, including zero, and is aperiodic. With quotient map \(\mu\) and \(u=\mu(ab), v=\mu(ba)\), the preimages are exactly
\[
 \mu^{-1}(u)=\{ab,bca\},\qquad \mu^{-1}(v)=\{ba,acb\}.
\]
They are disjoint and finite, hence separable by a Boolean combination of scattered subword languages. Indeed one can require a given word as a scattered subword and forbid all words one letter longer.

Use the one-node query \((1,u,v)\). Merge the unit premise around \((u,v)\), reading \(\varepsilon\). With the weakened test, the two resulting queries ask for a source of image \(u\) with an attachment \(v\), and conversely. Read \(ab\) and insert \(c\) between its letters in the attachment, obtaining \(acb\). Read \(ba\) and insert \(c\) to obtain \(bca\). Both insertions use the same singleton merge from the unit, whose test reads \(\varepsilon\) against \(c\) by the diagonal. All the required nonempty languages are inseparable over the trivial base. Thus the weakened rule accepts the false query. This example concerns only that deletion shortcut.


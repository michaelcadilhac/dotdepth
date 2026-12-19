# Paperman III · Using the longer list as the induction hypothesis

This argument replaces §§4.2–4.3 of [Paperman III](../clean-13/paperman-ideals.tex)
(previous source `c2716b1a`). Section 4.1 stays.
The implemented version (source `4fe9d710`, PDF `7024fd95`) has 467 prose
words in the main argument and 562 including the corollary, compared
with 517 and 591 previously. A fresh student read all six pages and
checked the subsequent clarifications in context. The student preferred
the new proof for attainment, while observing that the previous argument
integrated the finite corollary more directly.
The [previous argument](paperman-mixed-flanks.md) established the stronger
statement as a consequence of finite recovery. Here it is proved directly.

## What changes

Fix the old tuple at its actual root. A list requests the effect of each
new reading on a given prefix product. At a repeated factor in Simon's
theorem, each request either uses a single reading of that factor or
needs two of its readings around a middle. Splitting even one request
strictly decreases the unused multiplicity. The stronger induction
hypothesis therefore supplies **all** the flanks jointly at one exact
root, including readings for the requests that did not split.

This eliminates finite derivations from the main proof, recovery by
induction on trees, shortest alternating paths, and the propagation of
working sets of readings through the factorization forest. It retains a
local finite cover, the shortening at a high-arity node, and one compactness
argument for disjoint merges. It does not establish the former separate
recovery characterization for arbitrary bounded finite derivations.
The corollary about imposing the bound at a fixed quotient still follows.
Neither the algorithm nor the group extension invokes recovery.

## Two points to check

1. **Two different sets of readings.** Ask for transitions actually
   available at the current root, but exclude shortcuts in the whole
   class of the finer quotient. When moving from the endpoints of a
   block to the center of a neighborhood, the center may have extra
   readings. A request with no shortcut just at the endpoints might
   acquire one. The class condition rules this out. For the final
   prescribed root the finer class can be chosen to have exactly its
   readings. There is no claim that one quotient does this at every root.
2. **Two inductions.** In the case of no split, the list retains the
   class condition, so the lower height suffices. If there is a split,
   the longer list need only exclude shortcuts in the center's exact
   reading set. The outer induction gives this statement for all roots
   and lists at the larger multiplicity. Only then are the split pairs
   merged modulo the target quotient. There is no iteration of a merge
   on an approximate premise. The quotient used for the forest may
   depend on the target quotient and the prescribed root.

A failure of the uniform merge assertion records the root of the exact
tuple and a separate root witnessing each middle in the same idempotent
class. The output's absence from the image modulo the fixed target
quotient is a finite condition. All choices of positions and readings
are finite, and the graphs of the exact tuples and readings are compact.
The failure sets thus have the finite intersection property if no
refinement works. At a common failure the roots are one idempotent.
Section 4.1 merges the disjoint pairs there successively. This argument
uses neither the induction hypothesis nor a procedure for finding the
refinement.

## Trial passage

TeXcount on the passage below versus the former §§4.2–4.3, excluding
headings and mathematics. The main argument uses 454 versus 517 prose
words. Including the corollary gives 553 versus 591. These are source
counts, with no inference about page count. The independent audit
accepted the argument. The student preferred it with the shared two-step
argument and the local neighborhoods centered on actual lower-height
limits.

```tex
\subsection{Attaining several readings at once}
Write \(K=K_S\) and \(D_n\) for the family after adding the edge with
\(n\) positions. Given \(t\in D_T(u)\) and a nonempty list
\[
 y_i\in x_iR(u),\qquad y_j\notin x_iR(u)\quad(i<j),
\]
we claim that \((t,p_1,\ldots,p_n)\in D_n(u)\) for some \(p_i\)
with \(x_ip_i=y_i\). Each reading need only act as prescribed on its prefix product.
Distinct targets force \(n\le |K|\). Take \(1\to m\) for attainment.

\head{One or two steps.}
For \(F\subseteq B\subseteq K\) with \(B^2\subseteq B\),
consider such a list for \(H=F\cup FBF\).
Keep transitions already in \(F\), splitting the others into two
\(F\)-steps around a \(B\)-step. The \(F\)-steps admit no forward \(F\)-shortcut.
Within a pair this follows by choice. Between requests a shortcut would
give an \(H\)-shortcut since \((\{1\}\cup FB)F(\{1\}\cup BF)\subseteq H\).

\head{Merging the split pairs.}
Induct on remaining root increases, including \(|K|-n\) on the new edge.
Fix a finite quotient \(\alpha\). Modulo \(\alpha\) we allow replacing any
root \(v\) by any \(w\) with \(\alpha(w)=\alpha(v)\).

For sufficiently fine refinements \(\gamma\), put \(J_c=\bigcup_{\gamma(v)=c}R(v)\).
At \(\gamma(v)=c=c^2\), merging disjoint adjacent pairs on the new edge
of any tuple in \(D_r(v)\), \(n<r\le |K|\), around elements of \(J_c\)
down to \(n\) positions gives a tuple in \(D_n(v)\) modulo \(\alpha\).
Otherwise the failures, recording \(v\), tuple, pairs, middles and their roots,
form nonempty compact sets decreasing under refinement.
At a common failure all roots coincide and are idempotent, contradicting
Section~\ref{sec:split}.

\head{Passing to limits.}
For every \((v,t)\) in the graph of \(D_T\) prove the claim modulo \(\alpha\)
for length-\(n\) lists in \(R(v)\) without forward shortcuts in \(J_{\gamma(v)}\).
Testing shortcuts throughout the class lets us move requests to a root with
more readings. At the prescribed \(u\) take \(\gamma\) fine enough that
\(J_{\gamma(u)}=R(u)\), since each excluded reading occurs on a closed set
missing \(u\). Compactness over \(\alpha\) then gives the exact claim.

For \(b\in A\cup\{\eps\}\) we have
\(R(xby)=R(x)\operatorname{diag}_S(b)R(y)\).
For \(xby\le_k w\), compactness applied to \(XbY\) for finite intersections
of languages in \(\W_k\) containing the respective flanks in their closures
gives \(w=x'by'\) with \(x\le_k x',y\le_k y'\). Now split at \(b\).
The converse follows by products.

Products preserve the claim. Split each transition at \(vw\) through
\(z_i\in x_iR(v)\) with \(y_i\in z_iR(w)\).
A shortcut on either side gives one in the product by \(J_cJ_d\subseteq J_{cd}\).
Multiply the realizations. At old merges use exact induction on the premise
then Section~\ref{sec:split}, preserving the new positions.
At \(\eps\) use \(F=\{1\}, B=R(\eps)\), repeating the unit and merging
the split pairs. Letters follow by marked splitting.

Apply Simon to products of these generators at images \((\gamma(v),t)\).
Induct on height, including limits. The generators are compact by the
closed merge conditions. Binary nodes follow by compactness.
At higher arity the children share an idempotent image \((c,t)\).
Let \(C\) be its full preimage in the graph.
Cover the compact set of lower-height limits there by finitely many
relative clopen \(U\subseteq C\), each about such a limit \((v,t)\)
with all readings on \(U\) in \(F=R(v)\), by closedness as above.

On \(U\cup UCU\) all readings lie in \(H=F\cup FJ_cF\subseteq J_c\),
so no \(H\)-shortcut is possible. Apply the two-step argument with \(B=J_c\).
If nothing splits, use the height induction at \((v,t)\).
Otherwise the list of \(F\)-steps is longer. Use exact induction at \(v\),
then merge modulo \(\alpha\).

In a shortest product of enlarged sets containing the node,
two nonadjacent occurrences of the same set would collapse to one.
Thus twice the cover size suffices and compactness handles limits.

\head{Finite corollary.}
At a fixed quotient \(\gamma\), generate pairs \((c,t)\) by diagonal letters,
unit, products and merges at \(c^2=c\) with middles in \(J_{\rho,c}\)
defined as above for each edge.
Imposing \((*)\) preserves derivability with one position per root edge.
Restore one bound at a time keeping \(D,R\) and all other bounds fixed.
In an unrestricted derivation the chosen entries lie in some
\(F\subseteq J_c\) whose lists without \(F\)-shortcuts admit bounded derivations
with the remaining tuple. Take diagonal singletons at leaves.
At products use \(FG\), since a shortcut in either split list gives one
in \(FG\). Keep \(F\) at other merges.
At a chosen merge take \(F\cup FJ_c F\) by the two-step argument.
Apply \(1\to m\).
```

## Why a limit step remains

Take the syntactic morphism of the language over $a,b,X$ avoiding every
factor $X(ab)^*X$. Its zero is the class of words already containing
a forbidden factor. Use a leaf with a new level-two edge to a leaf.
The finite roots $x_n=X(ab)^{n!}Xb$ and all their nonempty products
have only the zero reading, since every finite singleton is in
$\mathcal W_2$. Put $h=(ab)^\omega$, $u=XhXb$, $e=u^\omega$.
Then $x_n^{n!}\to e$. Since $a\le_1 h$, unmarked insertion gives
$h\le_2 hah$. Thus $v=XhahXb$ satisfies $e\le_2 v^\omega$.
Its image at the idempotent power is nonzero. In finite approximations,
successive $X$'s enclose either $(ab)^N a(ab)^N$ or $b$, both outside
$(ab)^*$. So the old list of possible readings ceases to exhaust the
limit, even after enlarging $F=\{0\}$ to $F\cup FBF$ for arbitrary $B$.
The center in the proof must be allowed to be a lower-height limit.

## Other routes checked

* One refinement for each extra root position also works. Each merge
  spends a refinement and products spend none. This keeps a quotient
  index tied to the current width. The simultaneous transfer above
  avoids that index.
* Choosing a longest failing list and extracting a limiting idempotent
  across finer forests gives another proof. It retains the forest
  covers and requires passing between two extremal choices. The trial
  was longer than the original.
* If the independent finite recovery theorem is a desired result in
  its own right, the [present proof](paperman-forward-shortcuts.md)
  can use the same one-or-two-step argument throughout. Keep the invariant
  $F\subseteq J_c$ at finite derivation nodes and use $F\cup FJ_cF$
  on the selected edge. The stronger exact conclusion then follows
  by the refinement in [the earlier note](paperman-mixed-flanks.md).

## Further search on the implemented version

Two [examples with 10 and 19 elements](paperman-quotient-merge.md)
explain why the proof uses a refinement. In the second example a
solution of the split list fails to merge even though the original
requests occur in the actual product and the middle shares the old
tuple. Reselecting the readings remains an open route.

Revision `b5e04c36` (PDF `97b138a0`) proves preservation under
**marked products** directly. The change is confined to “Products and
generators” on page 5. From the claim at $(v,t)$ and $(w,s)$ deduce it at
$(vbw,t\operatorname{diag}_T(b)s)$ for $b\in A\cup\{\varepsilon\}$.
Put $d=\operatorname{diag}_S(b)$. As in the manuscript, marked products
and compactness give $R(vbw)\subseteq R(v)dR(w)$.
Split each request through $z_i\in x_iR(v)$ with $y_i\in z_idR(w)$.
Either flank shortcut gives a shortcut in the original list since
$$
 J_{\gamma(v)}\,d\,J_{\gamma(w)}\subseteq J_{\gamma(vbw)}.
$$
Multiply the two tuples around the diagonal tuple for $b$.
This treats products by taking $b=\varepsilon$ and letters by
taking $v=w=\varepsilon$. It saves the separate converse for the
marked identity. Retain the unmarked product inclusion needed at $UCU$.
This is a local improvement with little prospective saving in length.

Other routes did not shorten the argument. In §4.1 the admissible
premises form a two-sided ideal containing the idempotents, but that
proof still needs the repeated-prefix argument. For Simon nodes,
minimizing a compact child set in place of the finite cover costs a
new compactness argument. Testing shortcuts only at individual roots
fails to transfer lists to a center with more readings. Already with
unary parity at level two the two steps $0\to0,1\to1$ have no crosses
at $a^{N!}$ for $N\ge2$, but both crosses occur at $a^\omega$.

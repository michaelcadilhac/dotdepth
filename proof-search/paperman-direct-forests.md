# Direct factorization forests for simultaneous transitions

Trial replacement for “Composing paths” through the end of §4 in
[the transition manuscript](../clean-13/paperman-transitions.tex).
Keep the requirement modulo \(\alpha\) from the preceding paragraph.
Call a rooted arrow good when it satisfies this requirement.

## Trial passage

```tex
Call \((v,p)\) good if it satisfies this requirement.
Along paths multiply roots and compose arrows. Products of compact
sets are compact since matching endpoints is a closed condition.

\head{Products.}
Join two good pairs with roots \(v,w\) by an \(A_T(b)\)-arrow,
\(b\in A\cup\{\eps\}\). Then
\[
                       R(vbw)=R(v)A_S(b)R(w).
\]
Indeed for \(vbw\le_k q\), compactness applied to \(LbL'\) for finite
intersections of languages in \(\W_k\) containing the respective flanks
in their closures gives \(q=v'bw'\) with \(v\le_k v',w\le_k w'\).
Here \(\W_k\) is closed under marked and unmarked products.
Split at \(b\). The converse uses compatibility and products.

Split each arrow along \(x_i\arr{R(v)}z_i\arr{A_S(b)}z'_i\arr{R(w)}y_i\).
Apply the requirement to the two lists on the flanks.
A shortcut \(x_i\to z_j\) extends by the original suffix of step \(j\),
and \(z'_i\to y_j\) by the original prefix of step \(i\).
Otherwise compose the joint arrows around the chosen letter transitions.
Thus the result is good, in particular for ordinary products (\(b=\eps\)).

\head{Generators.}
Take any shortcut at the given root if available.
At \(\eps\) expand with \(F=I_S\), the identity relation on \(X_S\),
and \(B=R(\eps)\). For each old identity arrow start with the identity
on the expanded states and merge the split pairs. This also gives the
letters by the marked product argument. At an old merge use exact
induction on its premise, spending one old increase, then merge paths
as above, preserving the new arrows. Thus the generators of
Section~\ref{sec:algo} are good. They form a compact set by the closed
merge conditions.

\subsection{Limits of paths}
\noindent
Cover the idempotent roots by finitely many clopen neighborhoods as
above, each inside its idempotent center's \(\alpha\)-class.
Choose a finite quotient \(\beta\) recognizing them. Every class of
idempotent image lies in one such neighborhood since it contains
the idempotent power of any representative.

Apply Simon's theorem to paths of generators, using just the
\(\beta\)-images of their roots as letters. Induct on the height
bound to show that path products and their limits are good.
Leaves and binary products follow by compactness.

\head{Higher arity.}
Restrict the graph of \(P_T\) to the children's common idempotent
\(\beta\)-image, obtaining a compact set \(C\) closed under path products.
Let \(h\) be the chosen center for this class.
The lower-height products and their limits in \(C\) form a compact
set of good pairs. Cover it by finitely many relatively clopen pieces
\(U\), each about some \((t,p)\) in this set, keeping \(p\) fixed
and \(R(v)\subseteq R(t)\) for roots \(v\) in \(U\).

Every pair in \(UCU\) has arrow \(p\), since its first and last arrows
are both \(p\). At its root \(vzw\) we have
\[
 R(vzw)\subseteq FBF,\qquad F=R(t)\subseteq B=R(h),\qquad B^2\subseteq B.
\]
A \(B\)-shortcut suffices since \(\alpha(vzw)=\alpha(h)=\alpha(t)\).
Otherwise expand the list. Without a split use goodness at \((t,p)\).
With a split the longer list has no \(F\)-shortcut and fits within \(N\).
Exact induction at \(t\) gives the combined arrow, hence also at \(h\)
by the neighborhood choice. Merge the split pairs there.
Thus all pairs in \(UCU\) are good.

Assign each child one piece. Cut after the last occurrence of the
first piece \(U\) and repeat on the suffix. Each block exhausts a
piece and lies in \(U\), \(UU\) or \(UCU\) according to its length.
Thus bounded products of the compact set of good pairs
\(\bigcup_U(U\cup UU\cup UCU)\) contain the node products and
their limits. There are only finitely many classes.
Simon's height bound and Section~\ref{sec:algo} now give goodness
throughout the graph of \(P_T\), proving attainment.
```

## What needs checking

* **Quantifiers.** The outer induction has the exact claim at every root
  with fewer remaining increases. Fix the target \(u\), then \(\alpha\)
  and \(\beta\). Goodness at one pair gives a possibly different root
  for each list, subject to the common \(\alpha\)-image. A shortcut on
  one flank can be extended along the original opposite flank. Using a
  replacement flank whose only guarantee is another shortcut could lose
  the extension. At \(u\) the chosen neighborhood transfers each outcome
  back to \(u\), so a list without a shortcut there gets the joint arrow.
* **Generation.** Section 3 describes the graph as the closure of products
  of rooted letter, identity and merge arrows. Repeated equal roots in a
  word of generator images cause no issue. The forest specifies cuts
  between positions, and each interval of the original path is composable.
  The set of all generators is compact by the finite state spaces and
  the closed conditions on idempotent roots. At an old merge the old
  expansion costs one increase. The new list may destroy the loop, which
  is exactly why the lemma on merging arbitrary paths is still used.
* **Two centers.** The finite quotient \(\beta\) recognizes the chosen
  neighborhoods. For an idempotent image, a representative and its
  idempotent power share that image. Some chosen neighborhood contains
  the power, so it contains the whole class. Its idempotent center \(h\)
  need only share the class's \(\alpha\)-image. Every root in the class
  transfers its \(R\)-arrows and \(P_r\)-arrows to \(h\). By contrast
  \((t,p)\) is a lower-height limit in the class. It supplies both the
  old arrow and a relation \(F\) containing the readings of both ends.
  It need not be idempotent. The unsplit list uses goodness at \((t,p)\)
  directly. Only the longer list gives an exact arrow at \(t\) to
  transfer to \(h\). Even if the new and old arrows do not form a loop
  there, the merging-path lemma applies to each split pair.
* **Compact blocks.** Write \(K\) for the closure of lower-height path
  products intersected with \(C\). It is compact, all its pairs are
  good by induction, and the pieces \(U\) are clopen relative to \(K\).
  At each center they exist by the closed graph of \(R\) and discreteness
  of endpoints. Each \(UCU\) allows the entire compact middle set \(C\),
  including arbitrary limits. If \(p\) goes from \(a\) to \(b\), the
  middle arrow must go from \(b\) to \(a\). The result therefore goes
  from \(a\) to \(b\), just as required for the unsplit and split cases.
  For a two-child block, \(UU\) is handled by the product rule. An empty
  middle need not have the children's idempotent quotient image. With
  \(d\) covering sets there are at most \(d\) blocks, so the union of
  powers from 1 through \(d\) of the displayed compact set is compact.
  This contains every node limit for the class. There are finitely many
  classes and the binary case uses a compact product as well. Goodness
  itself never has to be closed.

## Comparison

One can label each generator additionally by its endpoints in a finite
semigroup of matrix units, sending incompatible products to zero. At a
node of higher arity the common idempotent image would then force all
children to be loops at one vertex. The proof would still need the
cover by lower-height centers to compare their \(R\)-relations. Including
the common endpoint pair in the cover already gives the needed arrow
on a block, so I prefer using only the finite root images in Simon's
theorem.

The trial removes the profinite monoid of arrows, its extra zero and
unit, the general open-submonoid criterion, and the argument by openness
for varying both ends. It retains Simon's theorem, both finite quotients,
the two compact covers and the bounded number of blocks. It makes no
change to the hypotheses, multiplicity bounds, effectivity or algorithm.
The tradeoff is that the compactness argument now depends on the
specific relation \(R\) and does not provide the separate abstract lemma.

For the replaced passage TeXcount reports **490 prose words** against
**576** in the version with the isolated zero and identity explicitly
included among the generators, excluding headings and formulas. Inline
formulas drop from 69 to 53, displays from 3 to 2. The substituted
manuscript compiled in a temporary directory in five pages, with no
warnings or bad boxes on the second pdfLaTeX pass.

## Independent checks and the variant for III

An independent auditor derived the argument and accepted both applications.
The student preferred the current §4 of IV on a first reading. The trial
eliminates the path monoid, but the reader has to keep track of two
centers while proving the higher-arity case. The pair $(t,p)$ supplies
the assertion at lower height. The idempotent $h$ permits merging. The
standalone criterion in the [current draft](../clean-13/paperman-transitions.pdf)
separates these two uses from the proof about limits.

For [III](../clean-13/paperman-ideals.tex) apply Simon to generator labels
$(\beta(v),\tau)$ in the product of the finite root image and $K_T$.
In a common idempotent class $C$ the fixed old tuple satisfies
$\tau^2=\tau$, so every nonempty block has tuple $\tau$. Use the same
pieces $U$ centered at $(t,\tau)$. At a product in $UCU$ the possible
readings lie in $FBF$ for $F=R(t)$ and $B=R(h)$. A shortening in $B$
works at $h$. Otherwise the prescribed sequence is minimal in
$F\cup FBF$ and we expand as in III §4.2. Zero insertions use the
lower-height assertion at $(t,\tau)$. With insertions, apply exact
induction at $t$, transfer the longer tuple to $h$ and merge there.
The same bounded block argument finishes the proof.

The tuple in this label has a real purpose. Let $\mu(a)=1$ in the
additive group of order two and use an old level-one edge to a leaf.
At the empty root a merge can give $(0,1)$. Four copies all have the
same root image under every quotient and the two ends agree. The
product tuple is $(0,0)$. Thus equality of the end tuples alone does
not determine the tuple as it determines the composite arrow in IV.

## Products near an idempotent

This second trial separates the lists, the compactness argument and
Simon's theorem. The independent auditor accepted the proof. The student
preferred this variant to both the first trial and the current IV §4.3.
The temporary PDF retained five pages. Before the final reminder that
the witness may depend on the list, the replacement passage used 479
prose words against 576.

Replace the trial subsection “Limits of paths” by the following.

~~~tex
\subsection{Limits of paths}
\noindent
At \(h^2=h\) choose a clopen neighborhood \(V\) as above within its
\(\alpha\)-class. Let \(K\) be a compact set of good pairs.
If every nonempty path over \(K\) has product rooted in \(V\),
then all these products and their limits are good.

\head{The lists.}
Fix \((t,p)\in K\). For each list of \(n\) arrows in the following relation, the requirement
for \(p\) holds at some \(w\) with \(\alpha(w)=\alpha(h)\).
\[
             F\cup FBF,\qquad F=R(t)\subseteq B=R(h).
\]
Take a shortcut at \(h\) if available. Otherwise expand, since
\(B^2\subseteq B\). Without splits use goodness at \(t\).
With splits the longer list has no \(F\)-shortcut and fits within \(N\).
Exact induction at \(t\) gives the joint arrow. It persists at \(h\)
by choice of \(V\). Merge the split pairs there.

\head{The paths.}
Cover \(K\) by finitely many relatively clopen pieces \(U\) about
such pairs, fixing \(p\) and keeping \(R(v)\subseteq F\).
Let \(C\) consist of all rooted arrows over \(V\).
Every product in \(UCU\) has arrow \(p\) by its endpoints, root image
\(\alpha(h)\) and new arrows in \(FBF\). Thus \(U\cup UU\cup UCU\)
is compact and good.

Assign each factor a piece. Cut after the last occurrence of the first
piece \(U\) and repeat on the suffix. Each block exhausts a piece
and lies in \(U\cup UU\cup UCU\). Hence bounded products of these
compact sets contain all path products and their limits.

\head{Simon's theorem.}
Choose a finite quotient \(\beta\) recognizing finitely many such
\(V\) covering the idempotents. Apply Simon's theorem to paths of
generators labeled by their roots' \(\beta\)-images. Induct on height
to show products and limits good. Leaves and binary products follow
by compactness.

At higher arity take \(K\) to be the lower-height products and their
limits in the children's common idempotent class. This class lies in
one \(V\) since it contains its members' idempotent powers. It is
closed under products, so the result above applies. There are finitely
many classes. Simon's height bound and Section~\ref{sec:algo} now give
attainment.
~~~

# Paperman VIII — Further simplifications with sets on edges

The [seven-page note](paperman-viii.pdf) ([source](paperman-viii.tex)) incorporates the arguments below for §§3 and 5. The integer rank remains a separate alternative for §§6–7. The proposals were evaluated against the source with SHA-256 prefix 57e7350e.

## §3. Keep the context of a factor

Retain splitting, (1) and induction on \(b=\lambda(t)+\rho(R(u))\).

Call \((x,s)\) good if for some \(v\) agreeing with \(x\) under \(\alpha\) we have \((s,U)\in D_{T'}(v)\) with \(R(x)\subseteq U\). At \((u,t)\) this suffices by (1). Good pairs multiply by splitting. Bad pairs have bad limits, since by (1) a witness at the limit works for all late terms.

Consider factors \((u,t)=(l,a)(x,s)(r,z)\) in the graph of \(D_T\). Whenever \(\alpha(v)=\alpha(x)\) and \(R(x)\subseteq U\subseteq R(v)\), splitting and (1) give
\[
R(u)\subseteq R(l)UR(r)\subseteq R(lvr)\subseteq R(u).
\]
Thus \(\lambda(s)+\rho(U)\le b\).

Each such factor which is a generator is good. The unit attains \(R(\varepsilon)\) by enlarging \(\{1\}\). Letters follow by splitting. For an old expansion take \(v=x,\ U=R(x)\) in the bound. Its premise has strictly smaller weight, so append \(R(x)\) by induction, then repeat the expansion since \(R(x)^2=R(x)\).

Suppose \((u,t)\) bad. For fixed \(m\) with \(\eta_m\) refining \(\alpha\), use Simon with labels \((\eta_m(x),s)\). Choose the least height admitting a bad limit which factors \((u,t)\). Every limit of a consecutive piece still factors \((u,t)\), by extracting both contexts.

Keep the block argument of §3. Only the limits have to divide the target. For the second extraction at fixed \(m\), choose lower-height approximants matching \(\eta_\ell\) and the tuple as \(\ell\) increases. The two occurrences of \(v\) carry the same idempotent tuple \(s\), so the same factorization can be used twice.

At the end if \(C=F\), the witness for \(d\) works for \(dyd\). Otherwise apply the factor bound at \(x=dyd,\ v=h,\ U=C\). Indeed \(R(dyd)\subseteq C\subseteq R(h)\). Hence
\[
\lambda(s)+\rho(F)<\lambda(s)+\rho(C)\le b
\]
since \(F\subsetneq C=FCF\). By induction generate \((s,F)\) at \(d\), transfer to \(h\) by (1), and enlarge to \(C\) there, a contradiction.

The factor equality is essential to this estimate. Inclusion in \(R(h)\) alone gives no such argument. Weight induction remains global, since the premise of an old expansion need not itself divide the target.

## §5. One sequence argument for both uses of finiteness

To receive a tuple or a labelled forest means to admit a map from it in the sense of §4.

Downwards from \(i=k\) to \(1\), we show that each \(\equiv_i\)-class \(D\) permits one labelled forest receiving every labelled forest permitted at sources agreeing with \(D\) on sufficiently many initial languages of \(\mathcal W_i\).

Assume this for higher levels. If \(x_n\to x\), any sequence of higher tuples generated at \(x_n\) has a subsequence received by one tuple generated at \(x\). Indeed for each \(j>i\) take the forest \(U_j\) just described at \([x]_j\). Delete root edges with \(r>r(U_j)\). Fix the deleted levels and the remaining tuple on a subsequence by finiteness. The latter is generated at \(x\) by limits. At the deleted levels append by attainment the full sets for the shapes of \(U_j\). Each contains \(U_j\), which receives all late deleted labellings, and the first cost coordinate decreases.

If the claim fails, take a maximal failing class \(D\). Starting at a failure, move up among failures to satisfy each successive language whenever possible. A subsequential limit is an upper bound, still failing since a forest working there works at late classes below it. Any strictly higher failure would have supplied a missed language at its turn.

At one node of class \(D\) put the first \(n\) higher tuples generated in \(D\), each with its own representative. Hang below it the first \(n\) labelled forests permitted at \(D\), taking all entries of either list if shorter. Some forest permitted at a source agreeing through \(n\) admits no map into this one. Cut each branch at the first node with an attachment received by none of the listed tuples. Some cut subtree maps into none of the listed forests, since all nodes outside the cut subtrees can map to the new root.

Take limits of the sources and of representatives generating one unmatched attachment at each selected cut root. The latter limit \(x\) lies above \(D\). If \(x\in D\), the sequence argument gives a tuple in \(D\) receiving infinitely many selected attachments. Otherwise maximality gives a forest at \([x]_i\) receiving the late selected subtrees, permitted at their selected representatives. This forest is permitted at \(D\). In either case the required entry is eventually listed, a contradiction.

The sequence argument now applies to tuples using all levels. If no finite list sufficed, escape the first \(n\) generated tuples and extract convergent sources. One generated tuple receives a subsequence, a contradiction.

## §§6–7. An integer rank if we change the search

For soundness with a finite justification \(E\), choose a passing comparison for each attachment required by each test. Take the shapes of the query, its chosen extension, \(E\), the intermediate \(q\)'s and their replacements, including attachments and root projections. Factoring a spelling keeps its shape. Number the costs of **all** tuples on these finitely many shapes in increasing order by digits \(d_i<B\). With the paths of §6 put
\[
 \sigma_{k+1}=0,\qquad
 \sigma_i=B\max_P\sum_{v\in P}3^{\sigma_{i+1}(v)}+d_i.
\]
At \(j\) the joined premise loses cost if the maximum sum ties. The middle loses a positive summand. At \(j-1\) each path replaces one term by at most two strictly smaller powers of three, whose sum is strictly smaller. This propagates downwards. Transfer and factorization cannot increase the rank.

Search for a finite justification of an extension. In parallel, for each \(n\), use the visit in §7 with \(n+1\) traversals, requiring only the first \(n\) language implications at each level. Check feasibility by assigning reachable elements of the product of \(\mu\) and the finite recognizers to its vertices. Failure implies a nonrealizable visit. If all tests pass, take word representatives in each finite test. The same constant traversals and simultaneous limits as in §7 give a generated extension, which has a finite justification by §5. Each fixed language implication holds eventually on the retained steps. Transitivity for the first \(n\) implications suffices when intermediate vertices are skipped.

To enumerate the languages of the supplied class test each regular language for separation from its complement. Enumerate the remaining half-levels by the defining operations. Repeat known entries while enumerating in case a class is finite.

## Recommendation

The independent checks support all three arguments. The student preferred both local revisions, especially §5. It dispenses with an intermediate finite list near each class. In §3 the gain is conceptual and smaller. One must keep the contexts through the extractions. Neither change affects the algorithm.

Keep the integer rank separate. It removes the argument for unrestricted justifications at the price of returning to two parallel searches. The finite range of costs used here is justified only after a finite certificate has been fixed. This argument gives no such range for the unrestricted deletion proof in the manuscript.

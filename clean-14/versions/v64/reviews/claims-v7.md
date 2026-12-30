# Direct construction · statement packet

## Separation and tuples

Let \(A\) be finite, \(H=\widehat{A^*}\), \(\mathcal V\) a quotienting Boolean algebra of regular languages, \(\pi:H\to P\) the quotient by agreement on it, with finitely many idempotents. Write \(\mathcal W_1=\operatorname{Pol}(\mathcal V)\), \(\mathcal W_{k+1}=\operatorname{Pol}(\operatorname{co}\mathcal W_k)\). For a quotienting lattice the closed compatible preorder means preservation of membership in closures of its languages from left to right. Write \(\le_k\) for that of \(\mathcal W_k\). Nonseparation of regular X from Y is equivalent to an ordered pair with roots in their respective closures. Use usual algebraic language theory including profinite monoids, polynomial closure and factorization forests.

Transfer for fixed \(A,\mathcal V\): given a procedure for base separation or alternatively \(\mathcal W_1\)-separation, decide \(\mathcal W_j\)-separation of two regular languages uniformly in \(j\ge1\). Common witnesses: given a surjective finite recognizer and an input tree, compute all realization images over all profinite roots. A fixed finite morphism \(\delta\) distinguishes distinct base images of idempotents. Throughout augment the recognizing morphism by \(\delta\) onto its image, writing \(\mu:H\to M\) for the extension.

A finite rooted tree has edges to children labelled by positive level and multiplicity \((k,n)\); input multiplicities are one. Each position on a root edge to S holds an entire tuple of its child monoid. Unfold into n copies of S sharing one parent. A realization assigns a profinite word to each unfolded vertex with \(u\le_k v\) from parent to child. Apply \(\mu\) coordinatewise. Use \(K_T=M\times\prod_i K_{S_i}^{n_i}\) with componentwise product, and \(\operatorname{diag}_T(u)\) repeating \(\mu(u)\). Impose \(n\le |K_S|\) on every edge to S.

## Relational morphisms at prescribed roots

\(D_T:H\relto K_T\) is the simultaneous least family of total relations with closed submonoid graphs containing the diagonals and satisfying the merge rule. For a root edge \(\rho:(k,n)\) to S with \(n<|K_S|\), let \(T^+\) increase n by one. For \(1\le i\le n\), \(p\in K_{T^+}\) with entries e,f at i,i+1, and \(m\in K_S\), the tuple \(g=\operatorname{merge}_{\rho,i}(p,m)\) replaces e,f by emf. An actual rooted output \((h,g)\) into T has \(h^2=h,\ p^2=p\in D_{T^+}(h),\ h\le_k z,\ m\in D_S(z)\); the rule requires \(g\in D_T(h)\). Write \(\operatorname{Im}D_T=\bigcup_u D_T(u)\).

Available structural facts: deletion of arbitrary subsequences of root positions preserves membership at u, erasing empty edges. Root entry is \(\mu(u)\); each entry on \(\rho\) belongs to \(R_\rho(u)=\bigcup_{u\le_k v}D_S(v)\). For each actual merge, L and R delete the right and left flank respectively and \(Lg=g=gR\). For any total C on the same tree with closed submonoid graph containing the diagonal, if \(L,R\in C(h)\Rightarrow g\in C(h)\) for every actual merge into T, then \(D_T\subseteq C\). Splitting gives \(D_T(xby)\subseteq D_T(x)\operatorname{diag}_T(b)D_T(y)\) for a letter b or the empty word, and \(D_T(xy)=D_T(x)D_T(y)\).

## Algorithm

Attainment, stated here and proved independently later: adjoining a new level-k edge of multiplicity one from the root of T to S gives \(D_{T'}(u)=D_T(u)\times R_\rho(u)\) for all bounded T,S. Consequently input trees give exactly all realizations at u.

Objective: compute \(\operatorname{Im}D_T\) via a finite description of \(B_T\). For each eligible root edge and i as above, take any idempotent \(p\in K_{T^+}\) and any \(m\in K_S\). Compare as follows.

* At k=1 recursively obtain \(B_{T^+}, B_S\). Test inseparability of \(\{x\in A^*:p\in B_{T^+}(x)\}\) from \(\{y\in A^*:m\in B_S(y)\}\) using the chosen separation procedure.
* At k>1 form \(S'\) by attaching \(T^+\) to the root of S by a new edge of level k−1 and multiplicity one, keeping inherited labels. Recursively obtain \(B_{S'}\) and test \((m,p)\in\operatorname{Im}B_{S'}\).

For every success allow the multiplication \(s\mapsto sg\) on \(K_T\) whenever s,sg have equal root entries, for \(g=\operatorname{merge}_{\rho,i}(p,m)\). \(B_T(\varepsilon)\) is the least subset containing 1 closed under all these multiplications. \(B_T(wa)\) closes \(B_T(w)\operatorname{diag}_T(a)\) in the same way. Extend by regular membership to H.

Claims to examine independently:
1. Recursion terminates; finite data determine the map on words, all regular languages required by the calls, the continuous extension and the computable image. The calculation uses finite monoids and subsets.
2. For either separation procedure, the tuples yielded by successful comparisons are exactly the outputs of actual merges into T with the root forgotten. No prescribed middle is guaranteed to witness a particular output.
3. At every word, the resulting \(B_T\) equals the relation obtained by allowing insertion of arbitrary actual output tuples between or around the diagonal letter factors, starting at 1 and requiring each insertion to preserve the current root entry.
4. \(B_T:H\relto K_T\) is a relational morphism with closed graph, \(D_T\subseteq B_T\), and for every \(t\in K_T\)
\[
 \{\pi(u)^{\omega+1}:t\in D_T(u)\}
 =\{\pi(u)^{\omega+1}:t\in B_T(u)\}.
\]
In particular \(\operatorname{Im}D_T=\operatorname{Im}B_T\).
Boundary examples: a doubled edge can fail realization completeness for the trivial base with nonemptiness morphism, unlike two separate edges. At a prescribed word the inclusion in claim 4 can be strict for the finite/cofinite base over a,b and set-of-letters morphism.

## Proof of attainment and uniformity

For fixed k,S, append one edge of multiplicity n. Write \(D_n\) for that tree and \(R=R_\rho\). If \(t\in D_T(u)\), \(y_i\in x_iR(u)\) and \(y_j\notin x_iR(u)\) for \(i<j\), one tuple in \(D_n(u)\) with first component t solves all \(x_ip_i=y_i\). Dependencies: merging at idempotent roots with nonidempotent tuples, shortcut-free expansion, induction on total remaining root multiplicity, simultaneous solutions in a finite quotient class with class-wide exclusions, products, compact generators, bounded-height forests and a local result for limits near idempotents. Assume the forest argument gives goodness for all limits of products of diagonal letter pairs, unit and actual rooted outputs. Final claim: this covers all of the graph of \(D_T\) by fixed-tree induction applied locally to the closed generated submonoid. Goodness is not assumed closed.

For varying bases and alphabets require effective \(\delta\) and one separation procedure. Exact idempotent count plus base separation suffices to find \(\delta\). Applications to the four group bases ST, MOD, AMT, GR, their well-suited extensions, finite Boolean bases and joins with group bases, piecewise testable and commutative regular languages.

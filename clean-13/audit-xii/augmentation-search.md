# Paperman XII · Can augmentation be removed?

Search report for [Paperman XII](../paperman-xii.tex) at `a30402b4`, taking [V1](V1.md), [V2](V2.md) and [V3](V3.md) into account. The manuscript and the three proposals are unchanged. See also the [terminology review](terminology-review.md).

## Decision

Keep the finite refinement as an input reduction. The current tests give a false positive if one simply deletes it, even on a two-leaf ordinary tree at level one. The comparison is between the following ways of providing the information used when the roots are combined.

| Version | What the user of the algorithm supplies | Where the proof pays for it |
|---|---|---|
| A. Refinement before the tests | As in V2 | One reduction. The tests and both termination arguments stay unchanged. |
| B. Universal refinement | For a varying base, even an upper bound on the idempotent count works with either oracle | Two finite partial actions. A potentially very large product replaces the particular syntactic morphisms. |
| C. Keep the original input morphism | As in V2 | Marked merges, regular intersections, additional higher-level inseparability tests, and a stronger requirement on replacements. |

Each procedure is uniform in the level for a fixed base. B gives a stronger varying-base theorem. C retains the original multiplicity bounds. Neither improvement is needed for the stated theorem.

## A. Suggested passage for the start of §6

**Both algorithms.** For each \(t\in K_T\), normalize by copying its values to the new parents and reduce. To combine the roots supplied by separate comparisons, we shall append idempotents while preserving the level-one lifting condition in every context. We may assume that
\[
 \mu(u)=\mu(v)\quad\Longrightarrow\quad
 \pi_{\mathcal V}(u^\omega)=\pi_{\mathcal V}(v^\omega).
 \tag{*}
\]

Indeed, take the product of the input morphism with the syntactic morphisms of finitely many base languages distinguishing the idempotents of the base quotient. These morphisms factor through it by quotient closure. Try every assignment in the product image projecting to the reduced restriction. Each remains reduced, since distinct restrictions stay distinct. Output the original \(t\) if one succeeds. Every realization gives such an assignment and conversely we can forget the extra coordinate. Henceforth \(\mu,M\) denote the product and its image, also in the bounds \(N,C\).

For varying bases supply a finite coordinate satisfying \((*)\). Given \(\mathcal V\)-separation and the exact idempotent count, enumerate morphisms onto finite monoids with that many idempotents until all preimages of elements belong to \(\mathcal V\), testing by separation from the complement. The syntactic product above, taken onto its image, qualifies by Boolean and quotient closure. Each qualifying morphism factors through the base quotient and separates its idempotents, since every target idempotent lifts by powering.

### Why this order works

For each original \(t\), apply Normalization and Reduction with the original morphism. A lift assigns a value in the product image to each remaining vertex, with prescribed first coordinate. If any value is outside the original image there are no lifts. The realization witnessing a successful lift gives one on the reduced tree for the original morphism. Restore the deleted copies and restrict to the original vertices using the two reductions. There is no need to repeat this argument in §§7 and 8. Use the augmented bounds throughout the tests, including for every auxiliary tree.

When the extra coordinate factors through \(\pi_{\mathcal V}\), all vertices in any realization have the same extra value because every edge preserves agreement on the base. It need not be idempotent. A general supplied morphism satisfying \((*)\) need not be constant on comparable words. Over the trivial base a coordinate distinguishing \(\varepsilon\) from nonempty words satisfies \((*)\), although \(\varepsilon\le_1 a\). Trying all lifts covers both cases.

### The single use of the assumption

Every root of the duplicated premise has the same idempotent image. For an appended \(h=v_a^\omega\), let \(d\) be the prefix including the left context and \(y\) the suffix. Thus \(\mu(dh)=\mu(d)\). In the base quotient, with \(\pi_{\mathcal V}\) understood, \((*)\) gives both
\[
 (dhy)^\omega=(dy)^\omega,\qquad (ydh)^\omega=(yd)^\omega.
\]
Since \((ydh)^\omega h=(ydh)^\omega\), the second equality yields \((yd)^\omega h=(yd)^\omega\). Consequently
\[
 (dhy)^{\omega+1}=(dy)^\omega dhy=d(yd)^\omega hy=(dy)^{\omega+1}.
\]
The first equality changes the power of the entire word. The second absorbs the inserted idempotent after rotation. Retain both.

## A counterexample to deletion alone

Use the four-letter alphabet \(A=\{a,b,c,d\}\) and the languages
\[
 D=A^*ddA^*,\qquad G=A^*da^*dA^*,\qquad Q=A^*d\{a,b\}^*dA^*.
\]
Thus \(D\subseteq G\subseteq Q\). Each automaton has states \(0,1,2\) for no pending \(d\), a pending \(d\), and success, respectively. The letter \(d\) advances \(0\to1\to2\to2\). The letters allowed in the gap act as the identity. Every other letter resets states \(0,1\) to \(0\) and fixes \(2\).

Take as base all languages recognized by the transition morphism for \(G\), and as \(\mu\) the product of the transition morphisms for \(D,Q\). The base is finite, Boolean and quotienting. Its separation problem is decidable by testing image disjointness. Its level-one separation problem is also decidable, for example by the original augmented algorithm with the base oracle. The tests below in fact have explicit positive witnesses for both oracles.

Write \(I=(0,1,2), Z=(0,0,2), J=(1,1,2), F=(2,2,2)\) for transformations, in order of the states. All five values in the following table are idempotent.
\[
\begin{array}{c|ccccc}
 & t=\mu(a)=\mu(b)& l=\mu(c)&r=\mu((ad)^2)& e=\mu(cd)&m=\mu(dd)\\ \hline
 D&Z&Z&J&J&F\\
 Q&I&Z&F&J&F
\end{array}
\]
In particular \(tlt=l\) and \(rmr=m\). Write \(T_i\) for a root with \(i\) ordinary level-one leaves. The query on \(T_2\) is \((r,m,e)\).

1. Merge two leaves of the all-\(t\) premise on \(T_4\) around \(l\), giving \((t,t,t,l)\) on \(T_3\). Its spelling can be \(a\), since the diagonal premise reads \(a\). The premise also reads every positive power of \(b\). The only comparison is diagonal with value \(l\). In the closures the test has witnesses
   \[
      b^\omega\le_1 b^\omega c b^\omega.
   \]
   Indeed \(\pi_{\mathcal V}(b^\omega)=\pi_{\mathcal V}(c)=Z\), so Lifting applies. The right word has image \(l\).
2. Follow the spelling \(a\) by diagonal \(d\) and square the product. This gives the premise \((r,r,r,e)\) on \(T_3\), with spellings \((ad)^{2n}\) for every \(n\ge1\). Merge its two \(r\)-leaves around \(m\) to obtain the query. With \(h=(ad)^\omega\), the witnesses are
   \[
        h\le_1 hddh.
   \]
   Here \(\pi_{\mathcal V}(h)=\pi_{\mathcal V}(dd)=F\), and \(hddh\) has image \(m\), so it belongs to the closure of the diagonal comparison language.

The two merges pass on their own set. Both are direct query dependencies because the definition includes all legal successive root duplications. Four copies are within the bound. Monotonicity retains both merges and the spelling \((ad)^2\) through every round and to stabilization. The query is reduced, and §8 changes only higher-level tests. Both algorithms therefore accept.

Every representative of \(m\) belongs to \(\overline D\), hence to \(\overline G\). Every representative of \(e\) is outside \(\overline Q\), hence outside \(\overline G\). The two leaves cannot both agree with the root on \(G\). In particular the unrefined tests can fail even for the output of the algorithm, independently of the stronger contextual invariant. The first merge uses \(b\) to justify a spelling by \(a\). Their finite input images agree while their base images differ.

This disproves deletion with the tests otherwise unchanged. It does not exclude a different algorithm, or assert failure for every restricted class of queries.

## B. An upper bound suffices with either oracle

Let the base quotient have at most \(r\) idempotents. The product of **all** morphisms from \(A^*\) to monoids of size at most \((r+1)^r\), up to isomorphism, satisfies \((*)\). This coordinate is computable from \(A,r\) alone. The subsequent algorithm still calls the separation oracle.

Each syntactic monoid of a base language is a finite quotient of the base quotient, so has at most \(r\) idempotents by powering. In any such finite monoid let \(x\) act on the regular \(\mathcal L\)-classes by
\[
 L_a\cdot x=L_{ax}\quad\text{if } ax\mathrel{\mathcal R}a,
\]
leaving the value undefined otherwise. Indeed \(axb=a\) implies \(cxb=c\) for any left multiple \(c\) of \(a\). Thus the condition is independent of the representative, as is the resulting left class. A defined step keeps regularity. Since the right ideals can only decrease, a product gives a defined step precisely when each successive step is defined.

Each regular left class contains an idempotent, so there are at most \(r\) states. If idempotents \(e,f\) act alike, then \(L_{ef}=L_e\), whence \(e=s ef\) and \(ef=e\). The dual left action on regular right classes gives \(ef=f\) by evaluating at the class of \(f\). Thus the two actions together distinguish all idempotents. Each partial transformation monoid has at most \((r+1)^r\) elements. The two actions occur as **separate** coordinates of the universal product, using the opposite multiplication where needed.

If two profinite words agree under the product, their idempotent powers agree in both actions of every such syntactic monoid. Hence their powers agree on every base language. This proves \((*)\). The universal product need not factor through the base quotient.

## C. Keep the original tree coordinates and change the tests

Let \(\eta\) be any supplied or constructed coordinate satisfying \((*)\). Mark each formal merge by an idempotent \(e\) of its image. An actual witness \(h\) must have \(\eta(h)=e\). For this merge write \(B_e=\eta^{-1}(e)\) on finite words. In the regular substitution use \(L_p(E)\cap B_e\). Test inseparability by the supplied class of
\[
 \begin{cases}
 L_p(E)\cap B_e\ \text{from } L_q(E), & j=1,\\
 B_e\ \text{from } L_q(E), & j>1.
 \end{cases}
\]
In §8 use the replacement language on the right at higher levels. Filtering preserves actual premise limits by eventual agreement under \(\eta\). Actual comparisons have \(h\le_j z\), so they pass for the family of all actual merges and also at level one for the size-bounded family.

For soundness let \(w\) be the spelling limit of this merge, with \(\eta(w)=e\). For each affected branch the test supplies \(y_a\in\overline{B_e}\). At level one it is the tested premise limit. At higher levels it agrees on the base with the tested comparison limit. Induction and powering the contextual equality give
\[
 \pi_{\mathcal V}(v_a^\omega)
 =\pi_{\mathcal V}(y_a^\omega)
 =\pi_{\mathcal V}(w^\omega).
\]
At higher levels the first equality also uses \(z_a\le_{j-1}v_a\). In the common root \(v'\prod_a v_a^\omega\), first replace \(v'\) by \(w\) using the contextual invariant with the entire appended suffix. A nonempty appended product has the base image of \(w^\omega\). Apply A's calculation with \(\eta(ww^\omega)=\eta(w)\). No equality between \(\eta(v')\) and \(\eta(w)\) was assumed.

In §8 the bound on replacements must now work for comparisons generated at \(z\) with \(h\le_1 z\) and \(\eta(h)=e\). The replacement must be generated at some \(z'\) with \(h'\le_1 z'\) and \(\eta(h')=e\). Otherwise choose an escaping sequence, fix the mark and extract limits of both words together. The sequence lemma at level zero gives a single replacement at the limiting \(z\) infinitely often, with the limiting \(h\) as witness. This supplies the higher tests for the bounded family. The marks are finite, the intersections regular and all dependencies effective. The rank, finite radius and stabilization proofs still apply with the original tree bounds.

## Independent checks

The half-size search used five `tcs_searcher` instances, three fresh and two with prior work on transfer and uniformity. Their first findings preceded cross-disclosure. One fresh `tcs_auditor` undertook both scientific checks. This is one independent audit, half the usual complement. The auditor independently found a two-leaf counterexample and an action construction before seeing the proposed proofs, then verified A–C and the four-letter example. The two-rotation calculation above resolves an erroneous one-rotation shortcut considered during the audit. The coordinator checked the transition products independently.

The `tcs_student` and `tcs_argument` readers independently preferred A and reduction before lifting. The student stressed the need to allow any supplied coordinate meeting \((*)\), and estimated that A would take roughly the space of the existing §§6–8 and save about 60–100 source words compared with the proposed V2 treatment. These are estimates from source, not rendered page counts. The argument reviewer wanted the need to combine separately obtained roots stated where the assumption first appears. Both judged the two partial actions in B worthwhile only if the stronger uniformity result is a goal. C complicates the later proofs to preserve the original bounds.

The search used the installed TCS-writer profiles at revision `32a693f`. The five searchers and the auditor used GPT-6.3 Astra at maximum reasoning effort. The two comparison readers and the parallel `tcs_precision` reviewer used GPT-6.3 Astra at extra high effort. There were no profile substitutions.

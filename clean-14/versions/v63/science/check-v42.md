# Preliminaries, recognition and use of the finite-index criterion

[Starting paper](../versions/v41/paper.pdf) · [Order of the explanations](../reviews/full-paper/structure-v42.md) · [Prior scientific check](check-v39.md) · [Underlying arguments](sequences-v37.md)

## Checks before the edit

The changes concern how the paper presents the same proof. The scientist examined the proposals against v41, and the architect checked the dependencies first without proofs and then with them.

* In the opening formula the scope of the implication matters. Its negation-normal form has \(\neg(x<y)\lor\neg\mathbf b(y)\lor(y<z\land\mathbf c(z))\) inside the conjunction. The quantifier sequence is \(\exists\forall\exists\). Membership of the language requires the existence of a defining sentence, so giving a different two-block sentence suffices. Embedding the word \(a\) into \(ab\) preserves existential witnesses. The reverse separation uses \(\exists x\,\mathbf b(x)\).
* For each finite morphism the limiting image of \(a^{i!}\) exists by eventual periodicity. It cannot represent a word \(w\). The coordinate of a recognizer of \(\{w\}\) would have to accept eventually, whereas \(i!>|w|\) prevents acceptance. The finite coordinates specify \(\widehat\mu(u)\) independently of the approximating sequence. Taking the product of the first \(n\) coordinates only uses finite matching, so choosing the successive approximants does not assume existence of the extension.
* Fix an onto morphism \(\mu\colon A^*\to M\). The closure of \(L_s=\{w:\mu(w)=s\}\) consists precisely of profinite words with image \(s\) under the extension. The implication order on regular tests therefore gives witnesses \(u\le_j v\) with images \(s,t\) exactly when \(L_s\) is inseparable from \(L_t\) by \(\mathcal W_j\). For two children, separate tests of two such pairs may supply different parents. The common root still has to be required.
* Since \(\pi\) identifies agreement on the base, \(\pi(u)\) is idempotent exactly when \(u\) and \(u^2\) agree on the base. This condition allows \(u\ne u^2\). The factorial characterization uses both lifting of idempotents and approximation by words. The number of finite-word answer sets bounds the number of idempotents when the former is finite, since the powers converging to any one idempotent then admit a constant subsequence.
* The three requirements on \(\tau\colon M\to 2^N\) say exactly that its graph contains the unit pair, is closed under multiplication and projects onto \(M\). No projection onto \(N\) is assumed. The image is the union of the possible image sets.

## Proofs available to readers of §2

The dual description of the levels needs the quotienting hypothesis and closure of the polynomial closure under marked products. The induction puts \(\mathcal W_j\) and its dual inside \(\operatorname{Pol}(\operatorname{co}\mathcal W_j)\). Hence this lattice contains the Boolean algebra they generate and, by marked products, its polynomial closure. The opposite inclusion uses containment of the dual in that Boolean algebra.

Automata and finite monoid recognizers convert effectively in both directions. Matching longer finite lists proves the criterion for closure and its stability under further limits. For a finite tuple of witnesses one diagonal extraction suffices. For a continuous image, choose preimages along the sequence and extract before applying continuity. These arguments account for the later uses of projections, limits of products and simultaneous witnesses.

Eventual acceptance in a finite monoid proves the formula for the closure of a regular language. Closure and trace are inverse on regular languages and recognizable subsets. Closure of a product is the product of closures even for arbitrary languages, by taking limits of the two factors along the same subsequence. The Boolean operations require regularity in the assertion used here.

For compatibility of comparisons, match the two outside factors in a finite recognizer, then use the corresponding two-sided quotient. To recover each syntactic coordinate of a base language, finitely many two-sided quotients distinguish its possible values. Their Boolean combinations still belong to the base. This also justifies the use of the individual inverse images in the effective argument in §7. The power map preserves limits coordinatewise. Taking the power of an arbitrary preimage therefore lifts an idempotent through a continuous surjection.

## Scientific assessment of the review copy

The scientist compared the full v41 and [v42 sources](../versions/v42/paper.tex), inspected the [32 pages](../versions/v42/paper.pdf) and matched the six arguments in Appendix A to the prose and their uses. The checks found no new proof obligation or topological prerequisite. Both separation procedures, the order of the quantified witnesses, the bound on positions, the termination measure and the uniform inputs survive unchanged. No stronger assumption on the base or on a chosen representative enters the proof.

In particular Lemma 4.2 gives the distinguishing morphism from finite idempotent index. For applications starting with a morphism one needs the reverse direction of Corollary 4.3. Distinct idempotents of the base quotient lift to idempotents with distinct finite images, bounding their number. The three applications in §7 now cite this direction. The supporting lifting argument is in A.6.

There are two opportunities to make the reasoning easier to locate. In §3.1 the equivalence in Corollary 4.3 characterizes the finiteness of the whole set of idempotents. It would help to name this property again after discussing an individual idempotent. In §5.4 the first part of the proof of Lemma 5.5 proves that an actual merge passes the comparison with its own middle. Equality of the output sets alone would give only some proposed middle. Specify which part of the proof is being used.

The [source checks](../reviews/full-paper/sources-v28.md), [quantifier conventions](../reviews/full-paper/ranks-v29.md) and [scope notes](check-v37.md) still apply. No new external mathematical input is used. The bibliography in v42 is identical to that in v41.

## Questions arising from the independent reading

The base of dot-depth distinguishes the empty word from all nonempty words. In stating the transfer, testing a word after prefixing or suffixing an arbitrary fixed word expresses closure under the two word quotients. Testing for the presence of a specified prefix would be a different operation.

For the overview take a tuple already generated at \(u\). On a new edge of level \(k\) we may ask for any child tuple \(m\) generated separately at some \(z\) with \(u\le_k z\). The required joint generation at \(u\) is the content of Theorem 4.12. The single equation \(1p=m\) fits Proposition 6.3. The absence of a step to a later target is automatic for this one equation.

At an idempotent root \(h\) let \(B=R(h)\). Suppose \(y=xadb\) with \(a,b\) in the set \(F\subseteq B\) for the outer entries and \(d\in B\). If \(y\in xF\), keep the equation. Otherwise require \(xp=xa\) and \((xad)q=y\) with \(p,q\) consecutive in one tuple. The merged entry has \(x(pdq)=y\). The absence of a step in \(F\) from \(x\) to \(y\) is precisely what licenses the split. Lemma 6.2 handles different equations and gives distinct targets. This bounds multiplicities. Lemma 5.3 still has to exclude infinite recursive calls. The scientist confirmed both corrections independently of the student's opinion of their presentation.

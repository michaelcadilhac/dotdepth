# Scientific addendum for the revision of v32

[Baseline source](../versions/v32/paper.tex) · [Record at v32](../versions/v32/science/README.md) · [Structural decisions](../reviews/full-paper/plan-v33.md)

The proof and historical checks at v32 remain the source of the unchanged arguments. The scientist made the following checks before implementation.

## Alternation and separation

Over exactly \(A=\{a,b,c\}\), choose an \(a\) after which every \(b\) has a later \(c\). A last letter \(b\) violates the requirement after every possible choice. A final \(a\) is itself a witness, while a final \(c\) serves every \(b\) after any chosen \(a\). The empty word and words without \(a\) fail the existential requirement. The original syntax gives three blocks. The property is equivalently
\[
 \exists x\exists y\forall z\,
 (a(x)\land(a(y)\lor c(y))\land\neg(y<z)).
\]
For the trivial base, \(\{\varepsilon\}\) is the complement of the union of \(A^*dA^*\) over the letters \(d\). The two last-letter cases give \(A^*a\{\varepsilon\}\) and \(A^*aA^*c\{\varepsilon\}\), so their union belongs to the second positive half-level. The first consists of finite unions of scattered-subword tests. Each such test survives insertion. The language contains \(a\) and excludes \(ab\), so it is outside the first positive half-level. This establishes the least positive existential-starting block index. It makes no claim of minimality among Boolean levels. Inputting a language and its complement forces the separator to equal the language.

## Finite and cofinite tests

On the unary alphabet let \(X\) consist of the words of even length and \(Y\) of those of odd length. No finite language contains \(X\), and no cofinite language misses \(Y\). For any word in \(X\), its singleton is a test that no word in \(Y\) passes. For any finite family of tests, outside the union of their finite exceptional sets all words give the same answers. For \(n\ge 2\) the words \(a^{n!}\) and \(a^{n!+1}\) have the indicated parities. In any given finite monoid the powers of the letter eventually repeat with some period, so both sequences eventually stabilize in that coordinate. Their limits are in the respective closures, agree on every finite/cofinite test and differ on the parity test. This is agreement at the **base**. No implication at its polynomial closure is deduced merely from that agreement.

## Dependencies

For any quotienting Boolean algebra of regular languages, syntactic coordinates separate the quotient by agreement on its tests. A distinguishing context yields a quotient test. Finitely many distinguishing contexts isolate each given syntactic value. Conversely, each test depends on its own syntactic coordinate. Thus the quotient has the topology and multiplication of a closed submonoid of a product of finite monoids. This argument precedes any use of finite idempotent index. The idempotent power map is continuous coordinatewise. The images of the powers of finite words are therefore dense among idempotents, each fixed by the power map. This proves the equivalence with finitely many sets of eventual answers, since a finite set in this space is closed. For the finite recording morphism choose a distinguishing coordinate for each pair of distinct idempotents. Conversely each idempotent lifts along a continuous surjection by taking the idempotent power of a preimage, so a finite recording morphism bounds the number of idempotents.

The one-edge test forms the common automaton morphism \(\mu\), adjoins the recording morphism \(\delta\), and restricts to the image. On an input edge, exactness follows from attainment and deletion. Project away the \(\delta\) coordinates. Intersection with \(\mu(X)\times\mu(Y)\) is equivalent to **nonseparation**. Both alternative oracles remain available for fixed alphabet and base. Uniformity for varying bases requires the additional data specified in §5.

The existing publication checks for the [cited results](../reviews/full-paper/sources-v28.md) and [Place's rank convention](../reviews/full-paper/ranks-v29.md) continue to apply. The statement about Place passes in one direction from simultaneous rank witnesses to a single profinite realization, with one subsequence for the whole tuple. It gives no new complexity or priority claim.

## Scientific reading of the first full review copy

The scientist compared the [v34 source](../versions/v34/paper.tex) with v32, then inspected all 28 pages of the [rendering](../versions/v34/paper.pdf). The 14 facts have proofs. The statement of Lemma 4.3 now includes the reassembly of a simultaneous solution that v32 justified immediately after the lemma. The additional assertion uses consecutive split pairs, merges from right to left, and preserves the old entries. For an equation split at \(xadb=y\), the two requirements \(xp=xa\) and \((xad)q=y\) give \(x(pdq)=y\). The unmarked-copy argument is independent of attainment. Under \(h^2=h,\ hqh=q\), one can pass from \(h\le_{\mathcal L}q\) to \(h\le_{\operatorname{Pol}(\mathcal L)}q\) by replacing one of the unmarked interior copies of \(h\), using compatibility in the factor containing it, as proved in §3.3. The same implication applies to the example in §3.4. Neither the transfer theorem nor the effective inputs change.

The scientist identified a possible overreading of the motivation in §3.1. Agreement on powers in the base quotient suffices **only for the comparison with edge index \(k=1\)**. At \(k=2\) take the trivial base, a morphism recording nonemptiness, a doubled edge to a leaf, the all-empty premise at \(\varepsilon\) and the nonempty middle at a letter. The base powers agree, but \(\{\varepsilon\}\in\mathcal W_2\) forces every child above \(\varepsilon\) to be \(\varepsilon\), and the empty image has only that preimage. Thus no merge of the proposed kind gives a nonempty child. The algorithm and the proof already use the reversed comparison at \(k>1\). The motivation must state the same restriction.

For the overview the independent child tuple must be generated at its root. Merely being realizable on a tree with repeated positions need not suffice. The two flanks are consecutive and belong to one idempotent premise. The test with larger \(k\) looks for some roots of the premise and middle with the reversed comparison, without imposing idempotence on the premise root. The proof recovers an actual idempotent root by taking its idempotent power. Keeping that same premise allows replacement of the middle by \(emf\), preserving the output since \(e(emf)f=emf\). Nothing in the proof requires every competing method to remember the entire profinite word.

The scientist also recommended counting every root-to-leaf path in the logic convention, including paths ending in constants. For example \(\forall x\,\bot\) is true only of the empty word and must not pass an existential-only path test by ignoring its leaf.

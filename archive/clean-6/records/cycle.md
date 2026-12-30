# A three-cycle obstruction to one insertion

This concerns two **modified** rules for the setup of `clean-5/main.tex`. The paper uses a star and neither conclusion below contradicts any stated result of the paper.

For an idempotent set \(X\subseteq H\) write \(B_m(X)=X\cup X\{m\}X\). In a round let \(t=(l,X)\) be the entire old value and let the output value be \((l,B_m(X))\). As in the text, retain all old pairs, add the specified pairs in parallel and take the closed submonoid they generate. Compare two choices of generator.

1. Require \(h^2=h\) and \(t^2=t\in Q(h)\), together with \(h\leq_{\mathcal V}z\) and \(m\in S(z)\). Insert at \(h\). For this rule the analogue of Lemma `lem:power` fails. Even the analogue of Lemma `lem:table` fails for exact occurrence.
2. Allow arbitrary \(h\), keep \(t^2=t\in Q(h)\) and the same comparison and middle value, and insert at \(h^\omega\). Now the exhibited output occurs by definition. For this rule literal copying of a round after extending the tuple can lose an old value. The construction in Proposition `prop:rewrite` fails in its general polynomial-closure scope.

## Data and hypotheses

Let \(H\) be the monoid of the following partial maps on three points, applied from left to right. Include identity \(1\), the cycle \(g=(123)\), \(g^2\), the nine matrix units \(e_{ij}\) taking \(i\) to \(j\) alone, and the empty map \(0\). This is closed under composition. The three permutations form a group and any composite containing a matrix unit or zero has rank at most one. Put

\[
 F=\{0,e_{11},e_{22},e_{33}\},\qquad U=B_g(F)=F\cup\{e_{12},e_{23},e_{31}\}.
\]

Then \(F^2=F\). For every matrix unit \(F\{e_{ij}\}F=\{0,e_{ij}\}\). Also \(U^2=F(\{g\}F)^*=\{0\}\cup\{e_{ij}:1\le i,j\le 3\}\).

Use the alphabet \(a,b,c_{ij}\) with all nine \(c_{ij}\). Define morphisms into \(H,\mathbb Z/3\mathbb Z,2^H\), respectively, by

| letter | \(\mu\) | \(\delta\) (additive) | \(\alpha\) |
|---|---|---|---|
| \(a\) | \(e_{11}\) | 1 | \(F\) |
| \(b\) | \(g\) | 1 | \(\varnothing\) |
| \(c_{ij}\) | \(e_{ij}\) | 0 | \(\varnothing\) |

The value \(\alpha(\varepsilon)\) is \(I=\{1\}\). The monoid of values for the active coordinate is the full powerset monoid, even though the starting morphism itself only hits \(I,F,\varnothing\). Here \(\mu\) is onto. Suppress hats on the continuous extensions. Take \(\mathcal V\) to be all languages recognized by \(\delta\). This is a finite quotienting Boolean algebra, with comparison precisely equality under \(\delta\), also on profinite words. Set \(\mathcal W=\operatorname{Pol}(\mathcal V)\), \(S=\mathsf I(\mu)\), \(Q=\mathsf I(\alpha)\), with a trivial other coordinate. Both are graphs of continuous morphisms, so they are closed submonoids and satisfy the factorization condition `eq:cuts`. No previous rounds are needed.

The exact set of middle values of group image zero is

\[
 K=\mu(\delta^{-1}(0))=\{1,0\}\cup\{e_{ij}:1\le i,j\le 3\}.
\]

Indeed any word containing a letter other than \(b\) has rank at most one. A power of \(b\) of group image zero has image \(1\). The words \(\varepsilon,c_{ij},c_{11}c_{22}\) realize all listed values. Finite and profinite words give the same joint finite images.

**The bound `eq:bound` holds at every word.** Every word of group image zero lies above \(\varepsilon\) in \(\mathcal W\), by polynomial insertion there, or by observing that a marked product containing \(\varepsilon\) has no marks. Consequently

\[
 K\{\mu(u)\}K\subseteq D^S_{\mathcal W}(u).
\]

If \(\alpha(u)=F\), then \(\mu(u)=e_{11}\) since on finite words \(F\) occurs precisely on nonempty powers of \(a\), and the joint image is unchanged on passage to limits. Hence the left side contains every matrix unit by \(e_{i1}e_{11}e_{1j}=e_{ij}\), and contains zero. When \(\alpha(u)=I\) the image is \(1\), and the empty set needs no check. Thus all hypotheses on the starting data of `lem:power` and on the first round of `sec:identities` hold in the general polynomial setting.

## Failure of exact occurrence in rule 1

Take \(h=a,z=b,m=g\). The values under \(\delta\) coincide, and the entire old tuple is idempotent with set coordinate \(F\). The proposed analogue of `lem:power` would put \(U\) at \(a^\omega\).

For any actual insertion in rule 1 the idempotent word has group image zero, as does the middle word. All values in \(K\) can be used at both \(\varepsilon\) and \(a^\omega\), with old values \(I\) and \(F\), respectively. An empty set stays empty. Thus the nonempty generators in the finite projection are exactly

\[
 I,\quad F,\quad F\cup\{e_{ij}\},\quad I\cup\{e_{ij}\},\quad I\cup\{0\}.
\]

There are 18 distinct nonempty generators after removing duplications. Limits introduce no additional finite values, and every product of projected generators lifts to a product of pairs by choosing their witnessing words independently.

**No product equals \(U\).** In a nonempty product every offered off-diagonal edge survives by choosing identity or suitable diagonals in the other factors. Thus any product equal to \(U\) offers only cycle edges off the diagonal. It must offer all three because a path leaving vertex \(i\) must use the unique allowed edge from \(i\). Each factor offers at most one off-diagonal edge. An occurrence of \(e_{12}\) before \(e_{23}\) gives \(e_{13}\), using identity or suitable diagonals elsewhere. Hence all occurrences of \(e_{23}\) must precede all occurrences of \(e_{12}\). Cyclically, all occurrences of \(e_{31}\) must precede those of \(e_{23}\), and all occurrences of \(e_{12}\) must precede those of \(e_{31}\). This is impossible.

The obstruction is to **exact equality**. At \(a^\omega\) insert the individual cycle edges from the corresponding \(c_{ij}\) into \(F\). The product contains \(U\), and its square is \(U^2\). This is available in the very same round. In particular this example does not refute a cofinality or greatest-set claim, or the starred conclusion in the paper. It uses a general starting morphism into a set coordinate, so it does not establish failure for the special ordinary starting pair \((\mu,\{\mu\})\).

## Failure of copying in rule 2

Take \(R\) to be one round of rule 2 on \(Q,S\) as above. Then \(U\in R(a^\omega)\). Take \(T=\mathsf I(\delta)\) and collect above words at the same level \(\mathcal W\). Since \(\mathcal W\) contains all \(\delta\)-languages,

\[
 D^T_{\mathcal W}(u)=\{\delta(u)\}.
\]

Apply the recipe `eq:start`, `eq:old` for Proposition `prop:rewrite` with rule 2 throughout. The starting morphism is \(u\mapsto(\alpha(u),\{\delta(u)\})\). The first block of new-coordinate rounds is inert. In fact the singleton coordinate is idempotent precisely at group image zero, the only allowable middle value then being zero too. The powered word still has group image zero. Products and limits preserve the forced singleton. The joint bound holds initially, and the old coordinate still satisfies its bound at the copied round.

Copying the old round now requires \(\{\delta(h)\}\) to be idempotent. Thus \(\delta(h)=\delta(z)=0\) for each new generator, and its projection is among the generators of rule 1. In fact the projections give precisely that list, using the same two idempotent words. The copied output keeps the correct singleton coordinate, so all later new-coordinate rounds are again inert, with their bound satisfied. Consequently the old projection omits \(U\) everywhere. Already `eq:collect` with \(u=a^\omega,l=U,J=\varnothing\) fails.

This disproves only the **literal copying construction** for the modified rule. It does not exclude other ways of computing a collecting relation.

## Scope

* The setup in `sec:identities` permits arbitrary polynomial closures of quotienting lattices prior to the occurrence computation. The sentence at the start of `sec:eval` explicitly confirms this scope for Proposition `prop:rewrite`. Both the old round and the collecting level above use the first polynomial level over the same finite Boolean group base. There is no requirement there that the level being copied differ from or precede the collecting level. This is also an example for an unguarded modification at that group level.
* In the literal logical hierarchy \(\mathcal V=\Pi_{i-1}[<]\) the proposed cyclic base is unavailable. This example makes no higher-level logical claim. In fact for logical rounds \(i=1,2\) one can use the very same middle word at \(h^\omega\). At level one the comparison is automatic. At level two, \(z\leq_{\Sigma_1}h\leq_{\Sigma_1}h^\omega\), by scattered subword preservation under positive powers and limits. The value \(t\) persists by idempotence.
* The group comparison `eq:groupcomparison` in the occurrence algorithm includes \(h\equiv_{\mathcal G}\varepsilon\equiv_{\mathcal G}z\). For \(\mathcal G=\mathcal V\) this excludes \(a,b\). If explicitly imposed on the modified semantic rule, the guard prevents this example. In the paper it is automatic for actual idempotent words. It cannot simply be treated as automatic for arbitrary \(h\). Choosing trivial \(\mathcal G\) and putting the cyclic information in the finite base does not yield a counterexample to the guarded trace setup either. That setup requires a separate finite base coordinate outside all sets in every starting morphism. Denote it by \(\eta\) to distinguish it from our cyclic map. On guarded words \(h,h^\omega\), idempotence of the input tuple gives \(\eta(h)=\eta(h^\omega)\). By `eq:identity` they then agree on the base in both directions, forcing \(\delta(h)=0\) when the base contains the cyclic languages.
* The starred rule in the paper avoids both failures. At an idempotent word a single round of products already generates the whole star from the one-insertion terms. At arbitrary \(h\), `lem:power` recovers the full star at \(h^\omega\) through simultaneous insertion. Keeping the starred rule therefore requires no change to the given proof.

## A local repair for copying if rule 2 is desired

Preserve the original idempotence test on the coordinates belonging to each round when it was defined. In later copies, power every additional coordinate to its idempotent power and impose no further idempotence test. Equivalently for a different uniform rule one can test only the active set \(F^2=F\) and output \((l^\omega,B_m(F))\). This latter choice changes the rule on the other old coordinates as well.

Here is the lifting step. Write \(u=h^\omega\) and let \(r\) be the original output. The copied insertion at \(h\) now supplies \((r,K')\) at \(u\) with \(K'=D(h)^\omega\). Indeed the full set \(D(h)\) accompanies the old tuple \(t\) before the copy. Although \(K'\) need not equal \(D(u)\), it satisfies

\[
 K'D(u)=D(u)K'=D(u).
\]

Choose \(n>0\) with \(D(h)^n=K'\) and a subsequential limit \(v\) of \(h^{j!-n}\) as \(j\) tends to infinity. Then \(u=vh^n=h^nv\), so multiplicativity gives \(D(u)=D(v)K'=K'D(v)\) and the displayed identity follows from idempotence. The old relation already contains \(t^\omega\) at \(u\), paired with \(D(u)\) by collection. Since \(t^\omega r=r\), multiplication at \(u\) recovers \((r,D(u))\). For soundness the copied new coordinate lies in \(D(u)\) by closedness of support. This proves the local projection and lifting repair. Any algorithm changing the rule also needs to respect the chosen idempotence test when computing occurrences.

## What the example says about the final rule

With the rule adopted in [clean-6](../main.tex), the additional coordinate no longer prevents copying. The same witnesses a and b yield the old value U accompanied by the singleton containing group image zero at the powered word. In particular the unrestricted rule has U as an exact occurrence.

This also shows why the group restriction in Section 8 must apply to the construction for which occurrences are being computed. Take the group base itself to consist of the languages recognized by the cyclic morphism above. The auxiliary morphism for the finite comparison in Section 8 can be trivial. In the restricted round, only words with cyclic image zero qualify. The original first set coordinate therefore has exactly the generator list of rule 1, so U is absent. Filtering just the recursive query would miss a genuine generator of the unrestricted round. For the complete computation of common witnesses, the greatest-set proof applies with or without this restriction.

## Reproduction

Run `python3 records/cycle.py` using the Python standard library. The script derives the allowed middle images and generators by enumerating the joint morphism \((\alpha,\mu,\delta)\). An idempotent joint image is realized by an idempotent profinite word by taking the omega power of any representative. A breadth-first search under set multiplication then gives the following counts.

```
joint images, idempotents, group-zero middle values: 37 7 11
nonempty generators, nonempty products: 18 546
nonempty product cardinalities: [(1, 1), (2, 10), (3, 21), (4, 46), (5, 82), (6, 114), (7, 126), (8, 93), (9, 42), (10, 10), (11, 1)]
U occurs: False   U squared occurs: True
```

Including the absorbing empty set gives 547 values. The algebraic contradiction above is independent of this search.

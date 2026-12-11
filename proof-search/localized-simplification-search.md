# A direct finite enrichment argument, and the remaining completeness problem

## Outcome of this search

The most useful positive result is a short proof of the **correctness of finite enrichment** in the original variety setting. It chooses one common witness for each record and substitutes those witnesses into a lower-level comparison. No burst or lift construction is needed.

This does not yet replace the corrected proof. The difficulty is completeness: the finite construction can reach a fixed point without satisfying the original stability condition. A four-element monoid gives an explicit example, starting from the prescribed diagonal stage of the old construction.

There are two distinct conclusions.

* For the old finite-expansion approach, the correctness argument can be much shorter. A new completeness argument is still required.
* For the current proof, replacing its compact stages by recognizable relations while preserving cuts is impossible in general, even for a fixed finite list of permitted observations.

Neither conclusion rules out a clean finite proof. They identify more precisely what such a proof must establish. I have retained the current general proof architecture and kept the results of this search in this separate note. The overall cleanliness grade remains **7/10**. Section 9 records a subsequent finite-table simplification at the genuine fourth level; it does not settle completeness of the smaller finite saturation studied here.

Throughout, the background on varieties, profinite words, polynomial closure, pairs, and factorization forests is that of *main.tex*. The comparison and insertion facts are also recalled in the accompanying proof proposal.

## 1. A short correctness proof for finite enrichment

Here \(\mathbf V\) is a variety of finite ordered monoids, interpreted across alphabets, and \(\mathbf W=\operatorname{Pol}(\mathbf V)\). This hypothesis matters: arbitrary substitutions preserve its comparisons. The result below is not asserted for an arbitrary quotienting lattice on one fixed alphabet.

Fix a surjective morphism \(\mu:A^*\to M\), extended to \(K=\widehat{A^*}\). Call a record \((s,F)\in M\times2^M\) simultaneously correct if some \(h\in K\) satisfies
\[
\mu(h)=s,\qquad
\forall f\in F\ \exists v_f\in K:
\quad h\le_{\mathbf W}v_f,\quad\mu(v_f)=f.
\tag{1}
\]
The witness \(h\) is common to all members of \(F\). Products, weakening of \(F\), and profinite limits of word-record pairs preserve (1).

Let \(N\subseteq M\times2^M\) be a finite submonoid containing the ambient unit \((1,\{1\})\), and suppose every record in \(N\) is simultaneously correct. Write \(\eta(s,F)=s\). Treat \(N\) as an ordinary finite monoid when taking its \(\mathbf V\)-pairs.

**Finite enrichment lemma.** If \(t=(e,F)\in N\) is idempotent and \((t,r)\) is a \(\mathbf V\)-pair of \(N\), then
\[
g(t,r)=\bigl(e,F\cup F\{\eta(r)\}F\bigr)
\tag{2}
\]
is simultaneously correct.

**Proof.** Choose one common witness \(h_q\) for every record \(q\in N\). Substitute \(h_q\) for the letter \(q\), obtaining a continuous morphism
\[
\sigma:\widehat{N^*}\longrightarrow K.
\]
If \(\Gamma:\widehat{N^*}\to N\) is evaluation, then \(\sigma(w)\) realizes the record \(\Gamma(w)\). For finite words this follows from multiplication; for profinite words it follows from closedness. The empty word causes no problem because \(N\) contains the ambient unit.

Choose \(u\le_{\mathbf V}v\) with \(\Gamma(u)=t\) and \(\Gamma(v)=r\), and put \(a=\sigma(u)\), \(z=\sigma(v)\). Substitution gives \(a\le_{\mathbf V}z\). Since \(t^2=t\), both \(a^\omega\) and \(a^{\omega+1}\) retain record \(t\). The polynomial-closure inequality from *main.tex* gives
\[
a^{\omega+1}\le_{\mathbf W}a^\omega z a^\omega.
\tag{3}
\]
For each \(f,f'\in F\), choose upper witnesses \(a^\omega\le_{\mathbf W}v_f,v_{f'}\), with images \(f,f'\). Then
\[
a^{\omega+1}\le_{\mathbf W}a^\omega z a^\omega
\le_{\mathbf W}v_fzv_{f'},\qquad
\mu(v_fzv_{f'})=f\eta(r)f'.
\tag{4}
\]
The same source \(a^{\omega+1}\) already realizes every member of \(F\). Thus it realizes (2). \(\square\)

The preservation of comparisons under \(\sigma\) needs no extra theorem about substitution by infinite words. For each finite ordered \(\mathbf V\)-monoid recognizing a test on \(A^*\), compose its continuous morphism with \(\sigma\). The images of the finitely many letters of \(N\) define a morphism into that same monoid, to which \(u\le_{\mathbf V}v\) applies.

### Several middle records

The old update uses all eligible middle records at once. This introduces no further synchronization problem.

For a fixed idempotent \(t=(e,F)\), every record \(g(t,r)\) contains \(t\) and satisfies
\[
t\,g(t,r)=g(t,r)\,t=g(t,r),
\tag{5}
\]
because \(F^2=F\). Therefore the product of the finitely many records \(g(t,r)\) has a support containing
\[
F\ \cup\!\!\bigcup_{r:\ (t,r)\text{ a }\mathbf V\text{-pair}}
F\{\eta(r)\}F.
\]
Each factor is simultaneously correct, so their product is too. Weakening gives exactly the combined update. If there are no middle records, retain \(t\).

This is the mathematical reason the individual common sources need not coincide. The enlarged records absorb their old idempotent record; multiplication preserves every requested contribution.

### Internal units in the old construction

The argument also handles a monoid whose internal unit \(c\) is not the ambient unit of \(M\times2^M\). Ordinary substitution still realizes the evaluation record of every **nonempty** profinite word. Replace witnesses \(u\le_{\mathbf V}v\) by
\[
c^\omega u c^\omega
\ \le_{\mathbf V}\
c^\omega v c^\omega.
\]
Both words are nonempty and their evaluations remain \(t,r\). The same proof applies. If a stage is only a semigroup, adjoin the ambient unit before taking pairs. Thus the unit convention does not force a return to burst and lift.

This proves the correctness part of the old finite construction directly. It does not establish that its terminal expansion is stable.

## 2. A concrete finite saturation whose exactness remains open here

The preceding lemma suggests a particularly small alternative to the old replacement of maximal records. Retain every old record.

Start with the downward closure of the diagonal:
\[
N_0=\{(s,F):s\in M,\ F\subseteq\{s\}\}.
\]
At each step, form all records (2) using idempotents and \(\mathbf V\)-pairs of the current monoid \(N_n\), then take the submonoid generated by these records and \(N_n\), followed by weakening:
\[
N_{n+1}
=\downarrow\left\langle
N_n\cup
\{g(t,r):t^2=t,\ (t,r)\text{ a }\mathbf V\text{-pair of }N_n\}
\right\rangle.
\tag{6}
\]
Everything here is finite. The sequence increases inside \(M\times2^M\), so it terminates. Every record at every stage is simultaneously correct by Section 1. If \(\mathbf V\)-pairs are computable, the sequence is computable.

The inclusions of stages preserve the ambient unit. Consequently, an earlier \(\mathbf V\)-pair remains a pair in each later stage: interpret its witnessing words through the inclusion. There is no hidden nonmonotonicity in (6).

The exact question is whether the terminal set contains **every** true simultaneous \(\mathbf W\)-record:
\[
N_\infty
\stackrel{?}{=}
\{(\mu(h),F):h\in K,\ 
F\subseteq\{\mu(v):h\le_{\mathbf W}v\}\}.
\tag{7}
\]
Only the inclusion from left to right has been proved in this note.

Equation (7) is a more concrete simplification target than a new property of varieties or an expression calculus. If proved under the desired hypotheses, it would give the finite-expansion proof we have been seeking. The results below neither prove nor refute it.

### The missing step is comparison lifting

The soundness proof goes from an abstract comparison to actual words: choose common witnesses, then substitute. Completeness would have to recover enough abstract comparisons from actual configurations.

In particular, an actual semantic stage may contain
\[
(H,t),\qquad H^2=H,\qquad H\le_{\mathbf V}Z.
\tag{8}
\]
Forgetting the word coordinate tells us that \(t\) occurs. It does not show that the finite monoid of occurring records has a \(\mathbf V\)-pair \((t,r)\) with \(\eta(r)=\mu(Z)\). The common witness chosen for the abstract letter \(t\) need not be this \(H\), and substitution only supplies the forward implication.

A proof of (7) might avoid lifting each individual configuration (8). But it must supply a valid completeness argument in place of that unproved step. The factorization-forest proof of completeness in *main.tex* uses its stronger, per-element stability condition, which (6) does not establish.

## 3. Why stationary maximal records do not give the old stability

The following example starts from the diagonal and follows the original construction exactly. It demonstrates a failure of the claimed stability, not merely a missing justification in its proof.

Let
\[
M=\langle a\mid a^4=a^2\rangle=\{1,a,e,g\},
\qquad e=a^2,\quad g=a^3.
\]
The elements \(e,g\) form a two-element group with identity \(e\); the element \(a\) precedes that group in the sequence of powers. Take \(\mathbf V=\mathbf{SL}\), the Boolean semilattice variety, using equality orders. Its comparisons are equality of content: two profinite words agree in all semilattices exactly when they have the same set of letters.

Use these six records:

| Record | Value |
|---|---|
| \(U\) | \((1,\{1\})\) |
| \(A\) | \((a,\{a\})\) |
| \(t\) | \((e,\{e\})\) |
| \(r\) | \((g,\{g\})\) |
| \(T\) | \((e,\{e,g\})\) |
| \(R\) | \((g,\{e,g\})\) |

The old diagonal stage is \(\{U,A,t,r\}\). Its update fixes \(U,A,r\) and sends \(t\) to \(T\). Indeed, \(A^2\) and \(A^3\) have the same content, evaluate to \(t,r\), and
\[
e\,\eta(r)\,e=ege=g.
\]
The resulting generated monoid is
\[
N=\{U,A,t,r,T,R\}.
\]
Its maximal records are
\[
K=\{U,A,T,R\}.
\]
They generate \(N\), because \(A^2=t\) and \(A^3=r\).

The update fixes every member of \(K\). The records \(A,R\) are not idempotent. The support of \(T\) is the group \(\{e,g\}\), and
\[
\{e,g\}\,s\,\{e,g\}=\{e,g\}
\qquad(s\in M).
\]
For \(U\), any word evaluating to \(U\) uses only the letter \(U\), or is empty. A word with the same content also evaluates to \(U\); hence its only semilattice pair is \((U,U)\).

It follows that the next generated monoid is again \(N\), with the same maximal set \(K\). Nevertheless, \(t\) remains unstable:
\[
(t,r)\text{ is a }\mathbf{SL}\text{-pair},
\qquad ege=g\notin\{e\}.
\tag{9}
\]

The exact error is visible in two evaluations of the old update \(\mathrm{TL}\):
\[
\mathrm{TL}(AA)=\mathrm{TL}(A)\mathrm{TL}(A)=t,
\qquad
\mathrm{TL}(t)=T.
\tag{10}
\]
In the first expression the argument is a word of two maximal record letters. In the second it is their product, treated as one record letter. The update is a morphism on the free semigroup of record letters; it is not an endomorphism of their evaluated monoid.

All six records are simultaneously correct. For a concrete realization, use the unary alphabet \(\{b\}\) with \(\mu(b)=a\). The diagonal records are immediate. At \(H=b^\omega\), insertion gives
\[
H\le_{\operatorname{Pol}(\mathbf{SL})}HbH,
\qquad \mu(H)=e,\quad\mu(HbH)=g.
\]
This realizes \(T\); multiplying by the diagonal \(b\)-record realizes \(R\).

The example does **not** exhibit a missing true record in the stationary table. In fact, it already contains all true records with their source image included, up to weakening. Finite words are isolated by \(\operatorname{Pol}(\mathbf{SL})\)-singletons, while infinite unary words have only the images \(e,g\). Its role is precise: stationary maximal records, even with correctness and a genuine unit, do not imply the old stability. A completeness proof for a weaker finite saturation remains a separate possibility.

## 4. Why recognizable replacements cannot preserve the present cuts

Another proposed simplification was to replace each actual compact stage by a finite recognizable representative, sufficient for the comparisons needed later. There is a sharper obstruction than the fact that the exact rows need not be recognizable.

Let \(L\) be a finite ordered monoid and \(E\subseteq K\times L\) a weakened, closed, product-closed relation containing its unit. Say that it admits cuts when
\[
(xy,l)\in E
\Longrightarrow
\exists p,q:\quad
(x,p),(y,q)\in E,\quad l\le pq.
\tag{11}
\]
This is the cut condition of the current proof.

**Literal determination.** If every row \(E_l\) is clopen, then \(E\) is the closed weakened monoid generated by its records at \(\varepsilon\) and at the letters.

**Proof.** Repeatedly cut any finite word \(a_1\cdots a_n\) at its letter boundaries. Its record is dominated by a product of records carried by those letters, so it belongs to the generated relation. The empty word is included among the generators. Finite words in a clopen row are dense in that row. Closedness of the generated relation supplies every remaining point. The reverse inclusion is product closure and weakening. \(\square\)

Consequently, a recognizable relation that admits cuts and has exactly the diagonal literal records is diagonal everywhere.

But correct saturation stages at the second positive pure-order level have diagonal records at **every finite word** and can already have a non-diagonal record after one round. Reuse the unary morphism of Section 3 and put
\[
P_1=\operatorname{Pol}(\{\varnothing,A^*\}),\qquad
P_2=\operatorname{Pol}(\operatorname{Bool}(P_1)).
\]
The words \(H=b^\omega\) and \(Z=b^{\omega+1}\) have the same finite scattered subwords, so
\[
H\equiv_{\operatorname{Bool}(P_1)}Z.
\]
The actual first insertion stage for \(P_2\) therefore contains
\[
(H,T),\qquad T=(e,\{e,g\}).
\tag{12}
\]
Every finite singleton belongs to \(\operatorname{Bool}(P_1)\). Hence a finite word has itself as its only \(P_2\)-upper word, and every correct stage has exactly its diagonal finite-word records.

Literal determination now rules out a recognizable cut-admitting replacement that preserves both the literal records and occurrence of \(T\).

### This already concerns finitely many row observations

The replacements in the current proof must retain their prescribed source images under \(\mu\). Since \(\mu\) isolates \(\varepsilon\) and \(b\), a row with source image \(\mu(\ell)\) is a subset of \(\{\ell\}\). Its nonemptiness is therefore exactly the assertion that it contains the literal \(\ell\).

Thus finitely many plain row-nonemptiness observations determine all the literal records. Together with nonemptiness of row \(T\), their answers cannot be reproduced by a recognizable cut-admitting relation. No additional comparison query is needed for this obstruction.

Splitting the finite records does not evade the argument. Under an order-preserving monoid map \(p:L'\to L\), the weakened projection has rows
\[
E_l=\bigcup_{l\le p(l')}E'_{l'}.
\]
Finite unions preserve clopenness; products, weakening, and cuts also pass to this projection. Thus an arbitrary finite recognizable refinement satisfying the same conditions would yield the same contradiction.

This excludes that particular replacement strategy. It does not exclude an abstract finite expansion realized through substitutions by profinite words: such a realization need not have recognizable rows over the original alphabet.

## 5. What finite observation does give

There is a positive fact about the actual semantic construction. Refine its initial recognizer by any finite morphism \(\theta:K\to S\), retaining the extra image in all source and target records. At every fixed old round, weakened projection of the refined construction gives exactly the old stage.

For products and decoration, lift the actual factors and the actual upper witnesses. For an old insertion at an idempotent source \(H\) and idempotent record \(t\), lift its record to some \(u\) at the same \(H\), then power it. Since the record projection \(p\) is monotone,
\[
p(u^\omega)\ge t^\omega=t.
\]
The actual middle word is unchanged. Its refined insertion projects to a record dominating the required old insertion. This proves the reverse inclusion; the forward inclusion follows by projection.

Consequently, for the internally constructed stages, the existing exact procedure can compute
\[
\pi\bigl((Q_n)_t\cap\theta^{-1}(s)\bigr)
\tag{13}
\]
by rerunning the construction with refined records and taking a finite union over the refined rows. Here \(\pi\) is the group observation of the proof proposal. The stage number \(n\) is kept fixed; a changed stabilization bound is not being identified with the old one.

Thus the current procedure can expose arbitrary finite word observations of its constructed stages. This is useful, but its proof still uses that procedure. Moreover, the recognizable envelope
\[
\theta^{-1}\bigl(\theta((Q_n)_t)\bigr)
\]
generally loses the cut property, as Section 4 shows.

Compactness also ensures that a fixed finite list of closed existential comparison diagrams has all its finite outputs captured by a sufficiently fine common quotient. The reason is that a false output eventually disappears from a decreasing family of compact approximations; there are only finitely many false outputs to exclude. This does not supply an effective stopping test before those outputs are known. It therefore does not replace the comparison induction.

## 6. Simplifications considered and rejected

### Putting every additional comparison at one index

This can be done exactly. Let \(U_s=\mu^{-1}(s)\). If \(\mathbf J\) is a lower-index family, form the already defined decorated relation \(S=A_{\mathbf J}(U)\). A source \(x\) satisfying demands \(D\) is equivalent to
\[
\exists y\in S_{(\mu(x),D)}:\quad x\le_{P_h}y,
\]
where \(h\) exceeds all indices in \(\mathbf J\). The forward implication takes \(y=x\); the reverse transfers the lower witnesses along the stronger comparison.

The same encoding works before closed generation, using the principal downset of the record \((\mu(x),D)\). Products of principal downsets are principal, so factorwise encodings and their projections preserve products and limits.

However, this introduces the extra decorated full-word target \(S\), and its computation still requires the lower comparisons it stores. The revised induction needs that construction at initialization and again when an earlier constrained stage becomes a target. It eliminates the mixed index notation by adding a reduction lemma and dependencies on lower full-word procedures.

An independent reader compared the proposed rewrite with the existing proof and recommended keeping the existing version. I agree: this is a valid reduction, but it does not reduce the mathematical obligations. Combining several targets into one larger tagged target has the same drawback.

### Restricting the statement to the second positive level

For an isolated level-two computation with no incoming family, plain exact observations of the actual rows suffice. Its reverse query is at level one, whose target needs no further comparison allowance.

At level three, that reverse query itself creates auxiliary stages. Their computations ask for a new comparison into an already constrained earlier stage, while retaining the old requirements. This is the point where the uniform family reappears. The restricted simplification is useful for a level-two proof, but does not remove a component from the general hierarchy proof.

## 7. Consequence for the write-up

The current proof still has two substantive parts:

1. A bounded completion of witnessed expansions, proving correctness and completeness of the semantic construction.
2. Exact computation of its constrained observations throughout the hierarchy.

This search has not proved that the second part can be replaced by the finite saturation (6). It has also not proved that the second part is unavoidable in every possible proof.

I made one small change to the actual proof: the induction now allows its family of top-index comparisons to be empty, so a separate branch is unnecessary. I did not add the common-index encoding, tagged targets, finite envelopes, or a new abstract property to its definitions.

The new finite enrichment lemma belongs in the research account for now. It substantially shortens the correctness argument of a prospective finite proof, but the existing witnessed-expansion soundness argument is already shorter still. Adding the lemma there would not simplify that proof.

**The next mathematical target is (7): completeness of the finite saturation that retains all records.** A direct proof would make the short enrichment lemma decisive. A counterexample would identify which additional source information an abstract finite construction must retain. Both outcomes would be more informative than renaming the current family of procedures.

The grade remains **7/10 overall**, with the semantic organization stronger than the effective presentation. The search sharpened the unresolved problem and removed an unnecessary branch; it did not remove enough of the effective induction to justify a higher grade.

## 8. Why the general proposal should be tested at \(\Sigma_4\)

The subsequent companion note proves finite saturation exact for pure-order \(P_2=\Sigma_2\). Its key step uses scattered subwords. That special-case proof does not address the nested comparisons responsible for the general effective induction. We therefore use \(P_4=\Sigma_4\) as the next substantive test.

### The shared source in a \(P_4\) computation

An insertion into a \(P_4\) stage \(Q_n\) asks
\[
\exists z,h:\quad \mu(z)=r,\quad h\in(Q_n)_t,
\quad z\le_{P_3}h.
\]
Computing this comparison creates auxiliary \(P_3\) stages. Their insertions can ask
\[
\exists h,v:\quad h\in(Q_n)_t,\quad v\in T_q,
\quad h\le_{P_2}v.
\]
Thus the computation returns to the earlier \(P_4\) stage with an added \(P_2\)-condition. Rebuilding that stage must retain this condition while further reverse queries introduce more targets. One reaches requirements
\[
h'\in(Q_{n-1})_{t'},\qquad
\forall i\ \exists v_i\in T^{(i)}_{q_i}:\quad
h'\le_{P_2}v_i.
\]
The source is shared; the upper witnesses are independent. Separate existential answers do not establish their simultaneous realization. The general proof handles this with its additional families. The subsequent fourth-level replacement summarized in Section 9 keeps this same-source information in a finite decorated target table.

### A precise distinction from the preceding level

For any closed, weakened, product-closed finite-record relation \(R\) containing its unit and admitting cuts, and any row \(r\), the set
\[
\{x:\exists y\in R_r,\ x\le_{P_1}y\}
\tag{14}
\]
is clopen. It can be computed from the nonempty rows and the records present at each letter.

**Proof.** Use the record monoid as automaton states, start at its unit, and accept at records dominating \(r\). Add an \(\varepsilon\)-transition \(p\to pq\) whenever \(R_q\ne\varnothing\), and an \(a\)-transition \(p\to pq\) whenever \(a\in R_q\). Cuts and products show that its language \(D\) is exactly the finite scattered subwords of words in \(R_r\). The language is regular and downward closed, so it belongs to \(\operatorname{co}P_1\): a subsequence-minimal rejected word in an \(n\)-state complete DFA has length less than \(n\), since a repeated-state loop could be deleted.

The finite forbidden-pattern description gives \(R_r\subseteq\overline D\). If \(x\le_{P_1}y\in R_r\), then \(y\le_{\operatorname{co}P_1}x\), so \(x\in\overline D\). Conversely, the set in (14) is closed by compactness and contains \(D\), hence contains \(\overline D\). This proves equality. \(\square\)

The analogous assertion for \(P_2\) fails. If a row \(R_r\) is nonempty but contains no finite word, then
\[
\{x:\exists y\in R_r,\ x\le_{P_2}y\}
\tag{15}
\]
is nonempty but contains no finite word either: the singleton test \(\{x\}\in P_2\) forces every \(P_2\)-upper word of a finite \(x\) to equal \(x\). A nonempty clopen set contains a finite word, so (15) is not clopen.

Such rows occur in the generated auxiliary targets. Reuse the unary example \(\mu(b)=a\), \(a^4=a^2\), and put \(H=b^\omega\), \(t_0=(e,\{e\})\), \(T=(e,\{e,g\})\). All unary \(P_j\) for \(j\ge2\) consist of finite or cofinite languages, so \(H\) and \(b^{\omega+1}\) agree at the lower class of the \(P_4\) construction. Its first stage \(Q_1\) therefore contains \((H,T)\). Correctness excludes every finite word from \((Q_1)_T\).

In the auxiliary \(P_3\) completion with target \(Q_1\), diagonal generation already puts \((H,(e,\downarrow t_0))\) in the initial stage. Insert using the middle \(H\in(Q_1)_T\), with its reflexive lower comparison. Since \(t_0Tt_0=T\), the first auxiliary stage contains \((H,(e,\downarrow T))\). This row is nonempty and has no finite words: a finite source could only have itself as a \(P_3\)-upper word, whereas \((Q_1)_T\) has none. Its \(P_2\) lower image is therefore nonclopen. This gives a generated target of the kind used on returning to the \(P_4\) stage; it does not claim that this particular unary example forces every query of the general procedure.

At \(P_3\), the corresponding return introduces \(P_1\)-conditions of the regular form (14). This does not by itself solve their intersection with the existing compact source rows. It does explain why that case can conceal the additional difficulty visible at \(P_4\): the new conditions can no longer all be replaced by ordinary regular-language tests.

The general simplification target remains completeness of the finite saturation. It is enough to prove that a terminal finite table containing one actual semantic stage also contains every insertion from that stage. A proof may disregard insertions that add no missing record; unrestricted lifting of every actual comparison is stronger than needed and is false. Neither the \(P_2\) theorem nor the different fourth-level construction below supplies this missing argument for the smaller saturation.

## 9. A finite target theorem that does close the fourth-level computation

The note *sigma4-finite-target-proof.md* proves a stronger second-level fact and uses it inside the actual fourth-level recursion.

For a closed, weakened, product-closed target relation admitting cuts, with prescribed content and isolated literal images, its entire second-level lower cones are determined by its finite occupied-record table. They need not be clopen. The proof is a relative completion: at an idempotent word \(H\),
\[
Z\le_{P_1}H
\quad\Longleftrightarrow\quad
\operatorname{cont}(Z)\subseteq\operatorname{cont}(H).
\]
Powering an occupied idempotent full record preserves all its joint requirements. The projected relative second-level insertion is therefore exactly a finite content test. Applying this calculation with arbitrary finite source observations proves equality of the actual closed lower cones.

At the fourth level, let \(Q_n\) be an outer stage and \(R_{n,m}\) the plain third-level completion into \(Q_n\). The finite tables computed are
\[
\operatorname{pr}A_{2,T}(Q_n),
\qquad
\operatorname{pr}A_{2,T}(R_{n,m}).
\]
In the outer reverse comparison \(z\le_{P_3}h\), the entire second-level profile transfers between \(z\) and \(h\), since they agree on \(\operatorname{Bool}(P_2)\). The auxiliary target thus stays the plain \(Q_n\).

In an auxiliary insertion, the already computed table
\[
S=\operatorname{pr}A_{2,T}(R_{n,m})
\]
is the next second-level target for a query on \(Q_n\). Its selected row retains the old \(T\)-requirements at the same upper word. Target invariance licenses using \(S\) as finite input, without consulting its construction. Every such recursive query decreases the outer stage; the auxiliary completion has a fixed finite round bound.

This supplies a complete finite computation of the pure-order fourth-level records without the general effective Lemma 4. It retains semantic Lemma 3 and the common-source insertion realization. The target monoids can grow by \(L\mapsto N_3\times\mathcal D(L)\), but only a bounded number of times. Thus it is a different finite construction, not a proof of exactness of (6).

The new note also gives a boundary counterexample. Targets built from the principal ideals of \((ab^N)^\omega\) and \((ab^{N+p})^\omega\), chosen to have the same prescribed finite image, have equal occupied tables but different third-level lower cones. The failure persists after any fixed finite refinement. It rules out simply repeating the same target-invariance theorem one level higher; it does not exclude stronger descriptions for the particular generated targets.

## Source and verification note

The finite enrichment proof and the explicit maximal-record counterexample were derived during this search and independently audited. The counterexample concerns the construction and stability proof in *main.tex*. Its small multiplication table and exact semilattice pairs were also checked by finite enumeration; the proof above does not depend on that enumeration.

The cut condition, actual saturation stages, decorated relations, and exact computation are those defined in *polynomial-closure-proof-proposal.md*. Literal determination and the finite-observation argument were derived from those definitions. No claim of a new general polynomial-closure transfer theorem is made in this note.

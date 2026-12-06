# Finite target data in the fourth-level proof

## What changes

The constrained targets arising in fourth-level completion have a finite invariant: their \(\Sigma_2\) lower cones depend only on their ordered monoid of occupied records and prescribed word images. This includes the nonrecognizable targets that occur inside the proof.

Consequently, the fourth-level argument can use finite monoids and their downsets throughout its effective part. The general effective lemma of the previous proposal, accepting further families of comparisons and their computations, is unnecessary here.

The semantic completion theorem is retained. The finite construction is larger than the original saturation inside \(M\times2^M\): some of its targets are decorated auxiliary expansions. Their size can grow, but each such enlargement accompanies a decrease of the outer saturation round. This gives a complete finite computation at the fourth level.

This note proves that specialized replacement. It recalls the precise semantic theorem it uses from *polynomial-closure-proof-proposal.md*, including the source replacement supplied by completeness. It does not reprove that theorem's factorization-forest argument. Apart from the standard comparison facts of the manuscript, the remaining ingredients are proved below. In particular, the general effective Lemma 4 is not a dependency.

## 1. The relations and the semantic completion theorem

Write \(K=\widehat{A^*}\), and work in the pure-order hierarchy
\[
P_1=\operatorname{Pol}(\{\varnothing,A^*\}),\qquad
P_{j+1}=\operatorname{Pol}(\operatorname{Bool}(P_j)).
\]
Thus \(P_j=\Sigma_j[<]\). Comparisons have the convention of the manuscript:
\[
x\le_{P_j}y
\quad\Longleftrightarrow\quad
\text{every \(P_j\)-language true at \(x\) is true at \(y\)}.
\]
In this hierarchy,
\[
P_j=\operatorname{Pol}(\operatorname{co}P_{j-1})
\qquad(j\ge2).
\tag{1}
\]
Indeed, this polynomial closure contains \(P_{j-1}\): at \(j=2\), it contains the polynomials over the trivial base, and at higher levels it contains the polynomials over \(\operatorname{Bool}(P_{j-2})\). It also contains \(\operatorname{co}P_{j-1}\). Polynomial closure and lattice closure therefore give all of \(P_j\); the opposite inclusion is immediate.

Refine the given finite morphism \(\mu:A^*\to M\), once, so that it records content and isolates \(\varepsilon\) and each letter. We assume it is surjective, extend it to \(K\), and write
\[
U_s=\mu^{-1}(s).
\]
Every record used below prescribes the \(\mu\)-image of its source. Thus a relation \(R\subseteq K\times L\), on a finite ordered monoid \(L\), has a morphism \(d_L:L\to M\), constant on comparable records, such that
\[
R_l\subseteq\mu^{-1}(d_L(l)).
\]

The target relations are closed, contain their unit, are weakened in their record coordinate, and are closed under products. They also admit cuts:
\[
xy\in R_l
\quad\Longrightarrow\quad
\exists p,q:\ x\in R_p,\ y\in R_q,\ l\le pq.
\tag{2}
\]
These conditions are satisfied by the semantic stages in the proposal.

The **occupied table** of \(R\) is
\[
T=\{l\in L:R_l\ne\varnothing\},
\]
with its inherited multiplication, order, and source-image map \(d_L\). It is a downward closed submonoid containing the unit. Empty rows can be discarded, so we can regard \(T\) itself as the record monoid of the target.

For a finite ordered monoid \(L\), let \(\mathcal D(L)\) be its downsets, with multiplication given by downward closure of pointwise products and unit \(\downarrow1\). For a fixed target \(R\), put
\[
D_{j,R}(x)=\{r:\exists y\in R_r,\ x\le_{P_j}y\}.
\]
These downsets have closed entry conditions. Transfer of a source cut to the same upper word, followed by (2), gives
\[
D_{j,R}(xy)=D_{j,R}(x)D_{j,R}(y).
\tag{3}
\]
For a source relation \(B\), attach the requirements by
\[
A_{j,R}(B)_{(l,F)}
=\{x\in B_l:F\subseteq D_{j,R}(x)\}.
\tag{4}
\]
There is one source \(x\); the upper witness for each member of \(F\) may be different.

Write \(\langle B\rangle\) for closed generation under products and weakening, and \(\operatorname{pr}B\) for its occupied table.

### The semantic theorem retained from the proposal

Let \(\mathcal W=\operatorname{Pol}(\mathcal V)\), with the same definition (4) using \(\mathcal W\)-comparisons. Start at
\[
E_0=\langle A_{\mathcal W,R}(B)\rangle.
\]
At an idempotent word and full record
\[
(H,(l,F))\in E_m,\qquad H^2=H,\qquad(l,F)^2=(l,F),
\]
an actual word \(Z\in R_r\) satisfying \(H\le_{\mathcal V}Z\) allows the insertion
\[
(H,(l,F\cup F(\downarrow r)F)).
\tag{5}
\]
Take closed products and weakening after each round.

**Relative semantic completion.** The stages are sound and become stationary within a bound depending only on the finite record monoid; its cardinality is a sufficient bound. Their final stage has the following completeness property:
\[
x\in\langle B\rangle_l
\quad\Longrightarrow\quad
\exists h\equiv_{\mathcal V}x:
\quad (h,(l,D_{\mathcal W,R}(x)))\in E_\infty.
\tag{6}
\]
The old source record \(l\), and hence its prescribed finite image, is retained.

This is Lemma 3 of the proposal. In particular, completeness gives equality of the occupied tables, without asserting that all requirements are attached to the original source \(x\). The agreement in (6) is important below.

If \(B\) admits cuts, every stage does too. If \(C_m\) is the relation of elementary additions, one may use
\[
G_m=E_m\cup E_mC_mE_m,\qquad E_{m+1}=\langle G_m\rangle.
\tag{7}
\]
The padding makes \(G_m\) admit cuts. To see the essential point, refine a cut \(H=xy\) with \(H=HH\). One side of the cut retains an intact copy of \(H\); place the new record on that copy and old records on the remaining factors. If \(t\) is the old idempotent record and \(g\) its enlargement, \(tg=gt=g\). These identities give the required domination of records. Products and limits preserve cuts.

## 2. The finite target theorem

**Theorem 1 — Second-level target invariance.** For targets satisfying the conditions above, the closed sets
\[
\{x:\exists y\in R_r,\ x\le_{P_2}y\}
\tag{8}
\]
are determined by the occupied table of \(R\), including its ordered multiplication and source-image map.

More precisely, the images of these sets and their simultaneous intersections under every finite source morphism are computable from that finite data.

The theorem concerns the actual closed sets, which need not be recognizable. Its proof comes from a slightly more useful relative statement.

### Relative closed generation at level two

Suppose the finite table
\[
N_0=\operatorname{pr}\langle A_{2,R}(B)\rangle
\tag{9}
\]
is known. Then
\[
\operatorname{pr}A_{2,R}(\langle B\rangle)
\tag{10}
\]
is computed from \(N_0\) and the occupied table \(T\) of \(R\) by the following finite saturation.

At every occupied idempotent record \((l,F)\), and for every \(r\in T\) such that
\[
\operatorname{cont}(d_T(r))
\subseteq
\operatorname{cont}(d_L(l)),
\tag{11}
\]
add
\[
(l,F\cup F(\downarrow r)F).
\tag{12}
\]
Close under products and weakening, and repeat until the table stops changing.

**Proof.** An idempotent profinite word \(H\) has every finite word over its content as a scattered subword. To obtain a prescribed sequence of letters, choose them in successive copies in \(H=H^k\). Consequently,
\[
Z\le_{P_1}H
\quad\Longleftrightarrow\quad
\operatorname{cont}(Z)\subseteq\operatorname{cont}(H).
\tag{13}
\]

Apply relative semantic completion with
\[
\mathcal V=\operatorname{co}P_1,\qquad
\operatorname{Pol}(\mathcal V)=P_2.
\]
An actual insertion has \(H\le_{\operatorname{co}P_1}Z\), equivalently \(Z\le_{P_1}H\), so it passes exactly the content test (11).

Conversely, let \((l,F)\) be an occupied idempotent record passing that test. Choose any old source \(h\) at this record and any \(Z\in R_r\). The word \(H=h^\omega\) retains the entire record \((l,F)\), because that record is idempotent. Its content is still the content prescribed by \(l\). Equation (13) gives \(Z\le_{P_1}H\), so (12) is realized by an actual semantic insertion.

Projection to a finite record monoid commutes with closed generation. Thus every finite round is exactly the projection of its semantic round. The update depends only on the present table, so a stationary finite table cannot conceal a later change of eligibility. Soundness and (6) identify its value with (10). \(\square\)

This argument retains all requirements at a single powered source. Replacing a joint record by separate pairwise tests would not prove it.

### Proof of Theorem 1

Fix any additional continuous morphism \(\theta:K\to H\) to a finite monoid. Use the literal source generators, recording both \(\mu\) and \(\theta\). Their closed generation gives all words with these prescribed finite images.

The initial second-level decoration of a literal is explicit. Each \(\ell\in A\cup\{\varepsilon\}\) has itself as its only \(P_2\)-upper word, and \(\mu\) isolates \(\ell\). Therefore
\[
\ell\in R_r
\quad\Longleftrightarrow\quad
r\in T\ \text{and}\ d_T(r)=\mu(\ell).
\tag{14}
\]
Taking finite product closure gives (9). The relative calculation computes all \((\mu,\theta)\)-images of simultaneous intersections of the sets (8).

Only the source was refined by \(\theta\). Target rows need no additional observation; (11) still uses their prescribed content.

If two targets have the same finite data, all these finite images agree. The sets are closed, and closed subsets of \(K\) are determined by their images under all finite morphisms: a point outside a closed set has a recognizable clopen neighborhood disjoint from it. This proves Theorem 1. \(\square\)

The consequence used from now on is precise: a previously computed occupied table can replace the entire target relation in a second-level comparison. Its construction history is no longer an input.

## 3. The one local insertion calculation

We need to compute second-level requirements on the next stage of a third- or fourth-level completion. The following calculation is common to both.

Let \(E\) be the old stage of a \(P_j\) completion, \(j\in\{3,4\}\), with top target \(V\). Its records are \(t=(l,F)\). Fix an incoming second-level target \(R\), whose occupied table is \(T\). Suppose
\[
\operatorname{pr}A_{2,R}(E)
\tag{15}
\]
is known.

For each idempotent full record
\[
\lambda=(t,D),\qquad t=(l,F),
\]
and each top-target record \(r\), consider the single comparison
\[
z\in V_r,\qquad z\le_{P_{j-1}}h,\qquad
h\in A_{2,R}(E)_\lambda.
\tag{16}
\]
When it succeeds, retain the finite label
\[
(t[r],D),\qquad
t[r]=(l,F\cup F(\downarrow r)F).
\tag{17}
\]

**Lemma 2 — Insertion labels suffice after generated closure.** The finite downward monoid closure of the old table (15) and the successful labels (17) is exactly
\[
\operatorname{pr}\langle A_{2,R}(G)\rangle,
\qquad G=E\cup ECE,
\tag{18}
\]
where \(C\) consists of the actual Boolean-lower elementary insertions defining the next stage.

**Proof: realizing a successful label.** Choose the actual words \(z,h\) from (16), and put
\[
x=h^\omega,\qquad p=h^{\omega-1},\qquad y=pzx.
\tag{19}
\]
Both \(p\) and \(x\) retain the entire idempotent record \(\lambda\). Also
\[
x^2=x,\qquad xy=yx=y,\qquad
y\le_{P_{j-1}}phx=x.
\]
Thus \(x\le_{\operatorname{co}P_{j-1}}y\). The polynomial insertion principle and (1) give
\[
x\le_{P_j}xyx=y.
\tag{20}
\]

For every \(f,f'\in F\), choose \(P_j\)-upper witnesses of \(p\) and \(x\) in \(V_f\) and \(V_{f'}\). Their sandwich around the same middle word \(z\) lies in \(V_{frf'}\) and is a \(P_j\)-upper of \(x\). Since
\[
\operatorname{Bool}(P_{j-1})\subseteq P_j,
\]
it is an eligible middle for an original Boolean-lower insertion at \(x,t\).

Multiply these actual elementary insertions at the same idempotent word \(x\). Their records dominate (17), since
\[
\bigcup_{f,f'\in F}
F(\downarrow(frf'))F
=F^2(\downarrow r)F^2
=F(\downarrow r)F,
\tag{21}
\]
and each enlarged record absorbs the old \(t\) on both sides. The incoming support \(D\) is retained because \(D^2=D\). If \(F\) is empty, (17) is already an old record. Thus every successful label belongs to the right-hand side of (18).

**Proof: covering the actual generators.** At an actual insertion source \(H\), its full incoming profile \(D_{2,R}(H)\) is idempotent by (3). Choose this profile as \(D\). The original Boolean-lower premise implies the reverse comparison in (16), so an enumerated label dominates every demanded decoration of that elementary insertion.

For a padded generator, transfer the cuts of its source to each of its incoming upper witnesses. Equation (3) decomposes the required incoming records among the two old outside factors and the central insertion. The finite product of their labels dominates the requested label. Old generators are already present in (15). Hence finite product closure contains the projection of every decorated generator, while the realization above puts all computed labels inside its generated projection. These two inclusions give (18). \(\square\)

Apply the relative calculation of Section 2 to (18). It computes exactly
\[
\operatorname{pr}A_{2,R}(\langle G\rangle).
\tag{22}
\]
This last completion is necessary: extra comparisons may first hold at a limit of products. Finite multiplication of generator labels alone would not justify (22).

All that remains at the fourth level is to decide (16) from earlier finite tables.

## 4. The fourth-level computation

Keep the original semantic fourth-level stages \(Q_n\) plain, on the record monoid
\[
N_4=M\times2^M.
\tag{23}
\]
They start with the diagonal \(Q_0\), have top target \(U\), and use the lower class \(\operatorname{Bool}(P_3)\). Let \(b_4=|N_4|\), a sufficient semantic round bound.

For each \(n\), form the relative third-level stages \(R_{n,m}\) whose source generators are literals and whose top target is the plain relation \(Q_n\). Their record monoid is
\[
N_3=M\times\mathcal D(N_4).
\tag{24}
\]
They use the lower class \(\operatorname{Bool}(P_2)\). Let \(b_3=|N_3|\). Neither their semantic definition nor this bound depends on an incoming second-level target.

For any target \(R\) with occupied table \(T\), use the notation
\[
\begin{aligned}
\mathsf Q(n,T)&=\operatorname{pr}A_{2,R}(Q_n),\\
\mathsf F(n,m,T)&=\operatorname{pr}A_{2,R}(R_{n,m}).
\end{aligned}
\tag{25}
\]
Theorem 1 makes this notation independent of the choice of a realizing relation \(R\). These are finite tables; each records several independent upper witnesses in one target, all attached to a common source.

**Theorem 3 — Finite fourth-level computation.** For every target \(R\) satisfying the preceding conditions, the table \(\mathsf Q(n,T)\) is computable from \(n,\mu\), and its finite occupied table \(T\). In particular, \(\operatorname{pr}Q_{b_4}\), and hence all simultaneous \(P_4\)-records for \(\mu\), are computable without the general effective Lemma 4.

### Initial tables

The initial outer relation \(Q_0\) is generated by diagonal literal records. Decorate those generators using (14), take finite downward monoid closure, and apply the relative second-level calculation. This gives \(\mathsf Q(0,T)\).

The initial auxiliary relation \(R_{n,0}\) is equally explicit. A literal has itself as its only \(P_3\)-upper word. Moreover, soundness and diagonal inclusion imply that every \(Q_n\) has exactly the diagonal records at a literal. If
\[
d_s=(s,\{s\})\in N_4,
\]
the maximal initial auxiliary record at the literal \(\ell\) is
\[
\bigl(\mu(\ell),\downarrow d_{\mu(\ell)}\bigr).
\tag{26}
\]
Attach the incoming literal profile from \(T\), take finite product closure, and apply the same relative second-level calculation. This gives \(\mathsf F(n,0,T)\), with no recursive query. In fact these initial auxiliary relations are independent of \(n\).

### The auxiliary third-level step

Assume \(\mathsf Q(n,S)\) can be computed for the occupied table \(S\) of every target satisfying Section 1. We compute \(\mathsf F(n,m,T)\) by induction on \(m\).

Suppose its current value is known and write
\[
S=\mathsf F(n,m,T).
\tag{27}
\]
This is the complete occupied table of the actual target
\[
A_{2,R}(R_{n,m}),
\]
on \(N_3\times\mathcal D(T)\). Decoration preserves all the required target conditions.

At an idempotent record \(\lambda=(t,D)\in S\), the reverse test (16), now with \(j=3\), is
\[
z\in(Q_n)_r,\qquad z\le_{P_2}h,\qquad
h\in A_{2,R}(R_{n,m})_\lambda.
\tag{28}
\]
It is exactly the finite lookup
\[
(r,\downarrow_S\lambda)\in\mathsf Q(n,S).
\tag{29}
\]
The table \(S\) was computed before this query. By Theorem 1, no other information about its realizing relation is needed.

The old \(T\)-requirement is contained in the selected row \(\lambda\). It is enforced at the same word \(h\) used in the reverse comparison. A separate \(T\)-requirement at \(z\) is unnecessary: its witnesses already follow by transitivity from \(z\le_{P_2}h\).

Use these lookups in Lemma 2, and then perform relative second-level completion with the original target \(T\). This gives \(\mathsf F(n,m+1,T)\).

At \(m=b_3\), relative third-level completeness gives the exact table of mixed requirements
\[
\mu(z)=s,\qquad
F\subseteq D_{3,Q_n}(z),\qquad
D\subseteq D_{2,R}(z).
\tag{30}
\]
Here is the point requiring the full statement (6). Completeness may replace \(z\) by \(z'\); it retains its finite image and gives
\[
z'\equiv_{\operatorname{Bool}(P_2)}z.
\]
Thus every incoming second-level requirement keeps its original upper witness. Soundness gives the reverse inclusion. No assertion that the final stage contains the full profile at the original \(z\) is needed.

### The outer fourth-level step

To compute \(\mathsf Q(n+1,T)\), first compute \(\mathsf Q(n,T)\) and the auxiliary table \(\mathsf F(n,b_3,T)\).

For an idempotent decorated outer record \((t,D)\), the reverse test (16) is now
\[
\mu(z)=r,\qquad z\le_{P_3}h,\qquad
h\in(Q_n)_t,\qquad D\subseteq D_{2,R}(h).
\tag{31}
\]
Because \(P_3\) contains \(\operatorname{Bool}(P_2)\),
\[
z\le_{P_3}h\quad\Longrightarrow\quad
z\equiv_{P_2}h
\quad\Longrightarrow\quad
D_{2,R}(z)=D_{2,R}(h).
\tag{32}
\]
The incoming demand therefore moves exactly from \(h\) to \(z\). The top target stays the plain \(Q_n\).

Using (30), test (31) by the lookup
\[
\bigl((r,\downarrow_{N_4}t),D\bigr)
\in\mathsf F(n,b_3,T).
\tag{33}
\]
Lemma 2 and relative second-level completion then give exactly
\(\mathsf Q(n+1,T)\).

### Why this terminates

We have proved by induction on \(n\) that the function \(T\mapsto\mathsf Q(n,T)\) is computable on the finite tables of these targets. While constructing its value at \(n+1\), the auxiliary loop has the fixed finite bound \(b_3\), and each query (29) is to the already constructed function at \(n\). Its input \(S\) is an already computed finite table.

The semantic definition of \(S\) mentions \(Q_n\), but its construction history is not consulted in (29). This is precisely the content of Theorem 1. There is no call to the outer table currently being constructed.

For an explicit size bound, start the final computation with \(T=M\), realized by \(U\). Each recursive change of target replaces its ambient monoid \(L\) by
\[
N_3\times\mathcal D(L).
\tag{34}
\]
Each such change decreases the outer stage by one. Thus at most \(b_4\) nestings of (34) occur. Equivalently, all targets are downward closed submonoids of members of the finite list
\[
V_0=M,\qquad V_{i+1}=N_3\times\mathcal D(V_i),
\qquad 0\le i<b_4.
\tag{35}
\]
Here a downward closed submonoid \(T\subseteq V_i\) containing its unit has \(\mathcal D(T)\) embedded in \(\mathcal D(V_i)\), with the same order, products, and unit. Thus discarding empty target rows preserves this bound.

The empty incoming demand in \(\mathsf Q(b_4,M)\) gives exactly \(\operatorname{pr}Q_{b_4}\). The relative semantic theorem identifies this with all true simultaneous \(P_4\)-records. This proves Theorem 3. \(\square\)

## 5. What has actually been simplified

The proof now has three substantive statements.

1. **Semantic completion.** Bounded saturation yields all required records, with source replacement preserving the lower theory.
2. **Second-level target invariance.** The relevant lower cones of a target depend only on its finite occupied table.
3. **Fourth-level computation.** Those finite tables suffice to compute the semantic stages, by the two lookups (29) and (33).

The general procedure taking arbitrary further comparison families has disappeared from this fourth-level argument. Its disappearance is justified by Theorem 1; it is not achieved by giving that procedure a new name.

The returning target \(S\) in (27) still contains real additional information. Dropping its incoming annotation would lose the fact that the upper word \(h\) satisfies the old requirements. Keeping that annotation in a finite table is the remaining cost.

The result does not identify these tables with the original saturation inside \(M\times2^M\). Completeness of that smaller finite saturation remains open in this search. Nor does this note replace the all-level effective proof: Theorem 1 is a second-level theorem, and an extension beyond the fourth-level argument would need a corresponding reason that the next constraints have finite sufficient descriptions. The appendix shows that its direct third-level analogue is false, even after an arbitrary fixed finite refinement of \(\mu\).

## Appendix A. Concept audit

| Concept | Why it remains |
|---|---|
| Word-record relation | It retains the common source required by semantic insertion. Its finite projection alone does not generally determine higher comparisons. |
| Occupied table with multiplication, order, and source image | This is exactly the finite information proved sufficient by Theorem 1. Nonemptiness without the algebraic operations or prescribed content would not support the saturation. |
| Content and isolated literals in \(\mu\) | Content decides the insertion test (11); literal isolation gives the complete initialization (14). Both are fixed finite refinements. |
| Downsets | They express weakening and let cut transfer turn supported requirements into an exact product, as in (3). |
| One decoration \(A_{2,R}\) | It retains all incoming requirements at their common source. There is no independently defined calculus or extra property of the hierarchy. |
| Cuts and padding | Cuts are needed for (3) and for the finite product treatment of generators. Padding preserves cuts after an insertion. |
| The source replacement in semantic completeness | At the final auxiliary stage it must preserve every incoming \(P_2\) comparison. Omitting this detail would leave (30) unjustified. |
| The plain auxiliary \(P_3\) completion | It answers the outer reverse comparison. Equation (32) is what lets its target remain plain and its round bound stay independent of \(T\). |
| The decorated returning target \(S\) | It binds the old demands to the same upper word in (28). Its finite table is already known when it is used. |
| Two stage indices | One records outer \(P_4\) saturation; one records the intervening \(P_3\) completion. The former strictly decreases at recursive calls, and the latter has a fixed finite bound. |

The normalization \(p=h^{\omega-1}\), \(x=h^\omega\), \(y=pzx\) stays inside Lemma 2. It is a proof calculation, not an object in the theorem statements. Arbitrary finite observers are used only to prove target invariance; they are not carried through the fourth-level recurrence. The list (35) is an optional termination bound, not another structure to be manipulated by the main proof.

## Appendix B. Assessment

Relative to the old *main.tex* at 10/10, this specialized fourth-level effective argument is about **8/10 in cleanliness**, once the semantic theorem is available. Its central new theorem has a direct mathematical meaning, and the effective proof now exchanges ordinary finite data.

The full general proposal remains at **7/10**. A fourth-level simplification does not improve the presentation of its unresolved all-level effective induction by itself. The present proof also retains two saturation stages and larger auxiliary monoids; it does not yet recover the old single finite-expansion narrative.

The next useful improvement would remove a mathematically identified cost: either prove completeness of a smaller finite expansion, or find an intrinsic finite description for the higher constraints that replaces the current general effective induction. Renaming the nested target tables or hiding the two inductions inside a new property would not improve this proof.

## Appendix C. Why the same finite target theorem does not propagate

Theorem 1 cannot be extended to \(P_3\) on the same class of targets by recording more information in a fixed finite word morphism.

Fix any surjective finite morphism \(\mu:\{a,b\}^*\to M\), including any desired finite refinement. Powers of \(\mu(b)\) are eventually periodic, so there are \(N\ge1\) and \(p>0\) with
\[
\mu(b^N)=\mu(b^{N+p}).
\]
Put
\[
H=(ab^N)^\omega,\qquad
J=(ab^{N+p})^\omega,\qquad
e=\mu(H)=\mu(J).
\tag{36}
\]
On the finite ordered monoid
\[
L=M\times\{0,1\},
\]
multiply the second coordinate by Boolean disjunction and order \(0\le1\) at each fixed first coordinate. For either idempotent word \(E\in\{H,J\}\), define
\[
R^E_{(s,0)}=\mu^{-1}(s),\qquad
R^E_{(s,1)}=\mu^{-1}(s)\cap KEK.
\tag{37}
\]

These relations satisfy all the target conditions. The set \(KEK\) is a closed two-sided ideal, so products and weakening are immediate. For cuts, if \(xy=uEv=uEEv\), refine the cut \(x\mid y\) against these displayed factors. A single cut cannot split both copies of \(E\); at least one whole copy remains in \(x\) or in \(y\). Hence at least one factor lies in \(KEK\), which gives the required marker \(1\) in (2).

Both relations have exactly the same occupied table:
\[
\{(s,0):s\in M\}
\ \cup\
\{(s,1):s\in MeM\}.
\tag{38}
\]
They also have the same prescribed source-image map.

Nevertheless their \(P_3\) lower cones differ. The word \(H\) contains the finite contiguous factor
\[
w=ab^Na,
\]
whereas \(J\) avoids it. These assertions follow from their finite powers and the clopenness of the factor test. Every word of \(KHK\) contains \(w\).

The language of words containing \(w\) belongs to \(P_2\): write the letters of \(w\) as marked letters, with \(\{\varepsilon\}\in\operatorname{co}P_1\) between adjacent letters. Its complement therefore belongs to \(\operatorname{co}P_2\subseteq P_3\).

The word \(J\) lies in \(R^J_{(e,1)}\), so it belongs to that row's \(P_3\) lower cone. It cannot be \(P_3\)-below any word of \(R^H_{(e,1)}\): the \(P_3\)-test “avoids \(w\)” is true at \(J\) and false throughout that row.

Thus even the same finite multiplication, order, occupied records, and arbitrarily refined prescribed source images do not determine a target's third-level lower cones.

This counterexample concerns the full class of targets used in Theorem 1. It does not show that every such target arises as an auxiliary stage of the fourth-level construction. It rules out a direct generalization based on these target axioms and fixed finite images alone; a restricted theorem for generated targets, or a target-dependent finite description, remains a separate possibility.

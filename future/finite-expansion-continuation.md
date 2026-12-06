# Finite expansions: canonical enlargement and the source obstruction

> **Update after the fourth-level test.** The exact tagged-transition cover in Section II does not satisfy (C2) in general: an explicit aperiodic fourth-level example now disproves it. Its structural lemma remains correct. The new note `fourth-level-expansion-test.md` proves the counterexample, gives a simple stable cover on the same monoid, and develops a revised flow whose inputs are source-containing records. The revised flow satisfies (C1) and passes that example; its general fourth-level stability remains unproved.

## Assessment

The strongest new positive result is a canonical operation on the regular records of the finite saturation. It enlarges supports, preserves their source images and Green equivalences, is idempotent, and moves every changed record strictly downward in both Green preorders. Its fixed idempotents satisfy the local insertion condition. This gives the finite saturation a proved algebraic structure suited to an expansion argument.

There is also a sharper obstruction to the proposed reconstruction of source relations from their occupied tables. The greatest cut-admitting realization of a table has an intrinsic factorization formula. It is exact for complete second-level profiles, but it adds a false source profile after the first genuine insertion round at every level at least three. The same example changes a second-level query needed in the fourth-level proof, including at the terminal stage.

These results do **not** yet replace the complete effective proof. A finite relational expansion can be extracted from the canonical finite flow, and all of its structural support conditions can be checked. Subsequent work disproves lower-pair stability for this particular extraction at the fourth level. Section II states the correct abstract stability condition and proves explicitly why it would suffice for simultaneous completeness; its original extraction cannot supply that condition.

The resulting candidate proof architecture is precise:

1. Construct the sound finite table by inserting the entire middle support.
2. Use greatest absorbing extensions to obtain the canonical operation on regular records.
3. Construct a finite relational expansion whose supports remain in that table, and prove its lower-pair stability.
4. Apply the factorization-forest argument to obtain all simultaneous records.

Steps 1, 2, and a structural construction for 3 are proved below. Step 4 is proved conditional on the stability clause of 3. A different finite construction is now required for that clause. The reconstruction result in Section III and the later fourth-level counterexample rule out two specific constructions; they do not rule out the finite-expansion route itself.

The separate fifth-level companion extends the existing effective method using a bounded finite array of second-level observations. Its finite bounds are a new technical result, but its nested completions make it less clean than the fourth-level specialization. It is not substituted for the main proof here.

## Scope and notation

The notions from the old manuscript are assumed, especially profinite comparisons, ordinary variety pairs, Green relations, polynomial insertion, and profinite factorization forests. The finite algebra in Section I applies to a positive variety across alphabets. The explicit source obstruction and the higher-level comparisons use the pure-order hierarchy \(P_j=\Sigma_j[<]\).

All new algebraic constructions and the obstruction are defined and proved below. The positive second-level realization corollary invokes the target-invariance theorem of the fourth-level companion; the negative example does not depend on that theorem. The use of a published product expansion in Section II is stated separately from the elementary construction of its relational supports.



## I. The sound finite saturation and its canonical enlargement

The finite saturation considered here is sound and has several useful
algebraic properties: it commutes with finite quotients, supports of
iterated tables can be flattened, and its terminal table carries a
canonical blowup operator on regular records. These statements do not
establish completeness. They apply to an arbitrary positive variety
\(\mathbf V\), interpreted across alphabets; taking
\(\mathbf V=\operatorname{co}P_3\) gives the fourth-level instance.

### 1. The finite saturation and its soundness

Put \(\mathbf W=\operatorname{Pol}(\mathbf V)\). For a finite monoid
\(M\), give \(M\times2^M\) the multiplication and order
\[
(s,F)(t,G)=(st,FG),
\qquad
(s,F)\le(t,G)\iff s=t\text{ and }F\subseteq G.
\]
Its unit is \((1,\{1\})\). Write
\[
\eta(s,F)=s,\qquad\rho(s,F)=F.
\]
For a finite monoid \(N\), a \(\mathbf V\)-pair \((q,r)\) means that
there are profinite words \(u\le_{\mathbf V}v\) over the alphabet \(N\)
whose evaluations in \(N\) are \(q,r\). This definition uses the underlying ordinary monoid; support inclusion is only the auxiliary weakening order.

Start with
\[
C_0(M)=\{(s,F):F\subseteq\{s\}\}.
\]
Given \(C_n(M)\), retain its records and adjoin
\[
g(t,r)=\bigl(e,F\cup F\rho(r)F\bigr)
\tag{1}
\]
whenever \(t=(e,F)\) is idempotent and \((t,r)\) is a
\(\mathbf V\)-pair of \(C_n(M)\). Close under products and weakening to
obtain \(C_{n+1}(M)\). This increasing sequence lies in the finite set
\(M\times2^M\), so it becomes stationary; denote its terminal value by
\(C(M)\).

Fix a surjective morphism \(\mu:A^*\to M\), extended to
\(K=\widehat{A^*}\). A record \((s,F)\) is **simultaneously correct** if
there is one \(h\in K\) such that
\[
\mu(h)=s,
\qquad
\forall f\in F\ \exists v_f\in K:
\quad h\le_{\mathbf W}v_f,\quad\mu(v_f)=f.
\tag{2}
\]

**Proposition 1.** Every record of \(C(M)\) satisfies (2).

**Proof.** Diagonal records satisfy (2). Products and weakening preserve
it, and the relation of correct word–record pairs is closed by
compactness. Suppose that every record in the current finite monoid
\(N\) is correct. Choose a common witness \(h_q\) for each \(q\in N\),
and substitute \(h_q\) for the letter \(q\). Products and closedness
ensure that the substituted image of any profinite word realizes its
evaluation record in \(N\).

For the pair in (1), this substitution gives words
\[
a\le_{\mathbf V}z
\]
realizing \(t,r\), respectively. Comparisons are preserved because
\(\mathbf V\) is a variety across alphabets. For each
\(m\in\rho(r)\), choose
\[
z\le_{\mathbf W}z_m,
\qquad\mu(z_m)=m.
\]
Since \(\mathbf V\subseteq\mathbf W\), we have
\(a\le_{\mathbf V}z_m\). The polynomial-closure insertion inequality
therefore yields
\[
a^{\omega+1}\le_{\mathbf W}a^\omega z_m a^\omega.
\tag{3}
\]
The idempotence of \(t\) ensures that both \(a^\omega\) and
\(a^{\omega+1}\) retain the record \(t\). Replacing the two outside
copies of \(a^\omega\) in (3) by their independently chosen upper
witnesses gives every image \(fmf'\), with \(f,f'\in F\), above the
same source \(a^{\omega+1}\). That source also supports every member of
\(F\). Hence it realizes (1), completing the induction. ∎

### 2. Compatibility with finite quotients

For a monoid morphism \(p:M'\to M\), define
\[
p_\#(s,F)=(p(s),p(F)).
\]
This is a monoid morphism compatible with weakening.

**Theorem 2.** If \(p\) is surjective, then for every \(n\ge0\),
\[
p_\#\bigl(C_n(M')\bigr)=C_n(M).
\tag{4}
\]
In particular,
\[
p_\#\bigl(C(M')\bigr)=C(M).
\tag{5}
\]

**Proof.** The statement holds at round zero. Images commute with
products and weakening: any subset of \(p(F)\) is the image of a subset
of \(F\). Lower pairs are preserved by monoid morphisms, by applying
the induced map of canonical alphabets to their witnesses. Thus,
assuming (4) at round \(n\), every refined insertion projects to an
insertion allowed at round \(n+1\).

Conversely, consider an insertion at \(t=(e,F)\in C_n(M)\), with
\(t^2=t\) and \((t,r)\) a \(\mathbf V\)-pair. By induction,
\[
p_\#:C_n(M')\longrightarrow C_n(M)
\]
is surjective. Choose a section on letters and lift profinite witnesses
for \((t,r)\). We obtain \(U\le_{\mathbf V}V\) whose evaluations
\(q',r'\in C_n(M')\) satisfy
\[
p_\#(q')=t,\qquad p_\#(r')=r.
\]
The record \(q'\) need not be idempotent. Normalize the comparison as
\[
U^\omega
=U^{\omega-1}UU^\omega
\le_{\mathbf V}U^{\omega-1}VU^\omega.
\tag{6}
\]
Its evaluations are
\(q'^\omega\) and \(q'^{\omega-1}r'q'^\omega\), whose projections
are \(t\) and \(trt\). Apply (1) at the idempotent \(q'^\omega\).
The projected support is
\[
F\cup F\rho(trt)F
=F\cup F\bigl(F\rho(r)F\bigr)F
=F\cup F\rho(r)F,
\tag{7}
\]
because \(F^2=F\). Thus the desired insertion lifts exactly. Products
and weakening finish the induction. Taking the eventual values gives
(5). ∎

The full middle support is essential in (7): it absorbs the additional
outside copies introduced by the normalization. The forward argument
also gives
\[
p_\#\bigl(C_n(M')\bigr)\subseteq C_n(M)
\]
for arbitrary monoid morphisms \(p\), without surjectivity.

### 3. Flattening iterated tables

Let \(S=C(M)\), with its inherited maps \(\eta:S\to M\) and
\(\rho:S\to2^M\). Define
\[
\Phi:S\times2^S\longrightarrow M\times2^M,
\qquad
\Phi(t,G)=\left(\eta(t),\bigcup_{q\in G}\rho(q)\right).
\tag{8}
\]

**Theorem 3.** The map \(\Phi\) restricts to a surjective monoid
morphism
\[
\Phi:C(C(M))\longrightarrow C(M)
\tag{9}
\]
and preserves weakening.

**Proof.** Multiplicativity follows from
\[
\bigcup_{q\in G,\,r\in H}\rho(qr)
=\left(\bigcup_{q\in G}\rho(q)\right)
 \left(\bigcup_{r\in H}\rho(r)\right).
\]
The unit is preserved, and weakening is immediate. Each diagonal record
\((t,\{t\})\) maps to \(t\); its weakenings also map into \(S\).

Induct on the rounds constructing \(C(S)\). Suppose their images so far
belong to \(S\). The image of a lower pair is then a lower pair in
\(S\), and idempotents map to idempotents. An inner insertion replacing
\(G\) by \(G\cup GJG\) changes its flattened support from
\[
H=\bigcup_{q\in G}\rho(q)
\]
to
\[
H\cup H\left(\bigcup_{r\in J}\rho(r)\right)H.
\]
This is exactly a full-middle insertion in the terminal table \(S\).
Thus every inner round maps into \(S\). Surjectivity follows from the
diagonal records. ∎

### 4. Greatest absorbing extensions

For this section, let \(S\) be any finite submonoid of
\(M\times2^M\), with the inherited order. Terminality is not required.
For an idempotent \(e\in S\), set
\[
\mathcal B_e=\{q\in S:e\le q,\ eq=qe=q\}.
\tag{10}
\]

**Lemma 4.** The set \(\mathcal B_e\) has a greatest member \(A_e\),
which is idempotent. Moreover,
\[
A_{A_e}=A_e.
\tag{11}
\]
If \(x,y\in S\) satisfy \(xyx=x\) and \(yxy=y\), and
\(e=xy\), \(f=yx\), then
\[
A_f=yA_ex,
\qquad
A_e=xA_fy.
\tag{12}
\]

**Proof.** The set \(\mathcal B_e\) contains \(e\) and is closed
under products. For \(q,r\in\mathcal B_e\),
\[
qr\ge qe=q,
\qquad
qr\ge er=r.
\]
The product of all its members therefore dominates every member and is
its greatest element \(A_e\). Since \(A_e^2\in\mathcal B_e\) and
\(A_e^2\ge A_e\), maximality gives \(A_e^2=A_e\).

If \(q\in\mathcal B_{A_e}\), then \(q\ge A_e\ge e\) and
\[
eq=eA_eq=A_eq=q,
\qquad
qe=qA_ee=qA_e=q.
\]
Thus \(q\in\mathcal B_e\), so \(q\le A_e\), proving (11).

Under the hypotheses of (12), the maps
\[
\mathcal B_e\longrightarrow\mathcal B_f,\quad q\longmapsto yqx,
\qquad
\mathcal B_f\longrightarrow\mathcal B_e,\quad r\longmapsto xry
\]
are inverse order isomorphisms. For example, \(yqx\ge yex=f\), it
absorbs \(f\) on both sides, and \(x(yqx)y=eqe=q\). They therefore
carry greatest members to greatest members, proving (12). ∎

### 5. A canonical blowup on regular records

Use Green's preorders
\[
q\le_{\mathcal L}r\iff q\in Sr,
\qquad
q\le_{\mathcal R}r\iff q\in rS.
\]
For a regular record \(q\), choose a reflexive inverse \(q'\):
\[
qq'q=q,
\qquad
q'qq'=q'.
\]
Put \(e=qq'\), \(f=q'q\), and define
\[
\beta(q)=A_eq=qA_f.
\tag{13}
\]
The equality follows from (12). Set \(\beta(q)=q\) when \(q\) is
nonregular.

**Theorem 5.** This definition is independent of the chosen inverse.
The map \(\beta:S\to S\) satisfies:

1. \(q\le\beta(q)\), with \(\eta(\beta(q))=\eta(q)\);
2. \(q\mathrel{\mathcal L}r\) implies
   \(\beta(q)\mathrel{\mathcal L}\beta(r)\), and likewise for
   \(\mathcal R\);
3. either \(\beta(q)=q\), or
   \(\beta(q)<_{\mathcal L}q\) and
   \(\beta(q)<_{\mathcal R}q\);
4. \(\beta^2=\beta\).

**Proof.** Suppose \(q'\) and \(q''\) are two reflexive inverses, and
write \(e=qq'\), \(d=qq''\). Then \(ed=d\) and \(de=e\).
Applying (12) to \(d,e\) gives
\[
A_d=eA_ed=A_ed.
\]
Since \(dq=q\), we obtain \(A_dq=A_eq\), proving independence.

For regular \(q\), the inequality \(e\le A_e\) gives
\[
q=eq\le A_eq=\beta(q).
\]
The first coordinates agree because \(A_e\) and \(e\) have the same
first coordinate. The nonregular case is immediate.

For Green compatibility, suppose \(q\mathrel{\mathcal L}r\) are
regular and choose an idempotent \(f\) in their common
\(\mathcal L\)-class. Formula (13) can use this same right idempotent
for both records: if \(f=cq\), then \(qf=q\) and \(fc\) is a
reflexive inverse of \(q\) with \((fc)q=f\). Thus
\[
\beta(q)=qA_f,
\qquad
\beta(r)=rA_f.
\]
Writing \(q=ar\) and \(r=bq\) proves
\(\beta(q)=a\beta(r)\) and \(\beta(r)=b\beta(q)\). The
\(\mathcal R\) argument is dual. Regularity is constant on
\(\mathcal L\)- and \(\mathcal R\)-classes, so classes of nonregular
records are fixed pointwise.

Formula (13) gives
\[
\beta(q)\le_{\mathcal L}q,
\qquad
\beta(q)\le_{\mathcal R}q.
\]
If \(\beta(q)\mathrel{\mathcal L}q\), write
\(q=u\beta(q)\) and multiply on the right by \(q'\). This yields
\(e=uA_e\), so \(e\mathrel{\mathcal L}A_e\). Idempotents in the
same \(\mathcal L\)-class satisfy \(eA_e=e\), whereas the definition
of \(A_e\) gives \(eA_e=A_e\). Hence \(e=A_e\) and
\(\beta(q)=q\). The dual argument applies to \(\mathcal R\).
Every nontrivial change is therefore strict in both preorders.

Finally, \(A_eq\) is regular with reflexive inverse \(q'A_e\), and
its left idempotent is
\[
(A_eq)(q'A_e)=A_e.
\]
Using (11),
\[
\beta(\beta(q))=A_{A_e}\beta(q)=A_e\beta(q)=\beta(q).
\]
Nonregular records are fixed by definition. ∎

**Corollary 6.** Let \(q\) be regular, with the notation of (13).
The record \(\beta(q)\) is the greatest extension \(r\ge q\) such
that
\[
er=r=rf.
\tag{14}
\]
Moreover, for \(a\in S\),
\[
\begin{aligned}
aq\mathrel{\mathcal L}q
&\quad\Longrightarrow\quad\beta(aq)=a\beta(q),\\
qa\mathrel{\mathcal R}q
&\quad\Longrightarrow\quad\beta(qa)=\beta(q)a.
\end{aligned}
\tag{15}
\]

**Proof.** The record \(\beta(q)\) satisfies (14). If another
extension \(r\) does, then \(rq'\in\mathcal B_e\), whence
\[
r=(rq')q\le A_eq=\beta(q).
\]
For the first identity in (15), use a common right idempotent \(f\)
in the \(\mathcal L\)-class of \(aq,q\):
\[
\beta(aq)=aqA_f=a\beta(q).
\]
The second identity is dual. ∎

### 6. Stability supplied by terminality

Assume now that \(S=C(M)\). Write \(H=\rho(A_e)\) for an
idempotent \(e\in S\). Then
\[
(A_e,r)\text{ a }\mathbf V\text{-pair}
\quad\Longrightarrow\quad
H\rho(r)H\subseteq H.
\tag{16}
\]
Indeed, terminality places the update
\[
g=\bigl(\eta(e),H\cup H\rho(r)H\bigr)
\]
in \(S\). The identities \(eA_e=A_ee=A_e\) imply \(eg=ge=g\),
and \(g\ge A_e\ge e\). Thus \(g\in\mathcal B_e\), so
\(g\le A_e\). Since the reverse inequality also holds, \(g=A_e\),
which proves (16).

In particular, an idempotent fixed by \(\beta\) satisfies (16) with
its own support, because \(\beta(e)=A_e\). This is a stability
statement for these particular idempotents. It does not make every
record stable or prove that \(C(M)\) contains every true simultaneous
\(\mathbf W\)-record.


## II. The finite expansion still needed for completeness

The algebra above provides sound finite tables and a canonical enlargement of regular records. To recover the old proof architecture, one must turn them into a finite relational expansion satisfying the original stability condition.

### A precise sufficient statement

Let \(S=C(M)\). Seek a finite monoid \(N\), a surjective monoid morphism \(\eta_N:N\to M\), and nonempty supports \(\rho_N(n)\subseteq M\) such that

\[
\begin{gathered}
\eta_N(n)\in\rho_N(n),\qquad
(\eta_N(n),\rho_N(n))\in S,\\
\rho_N(n)\rho_N(m)\subseteq\rho_N(nm),
\end{gathered}
\tag{C1}
\]

and

\[
n^2=n,\quad(n,m)\text{ a }\mathbf V\text{-pair of }N
\quad\Longrightarrow\quad
\rho_N(n)\{\eta_N(m)\}\rho_N(n)\subseteq\rho_N(n).
\tag{C2}
\]

These are the relational-expansion and stability conditions of the old manuscript, with the extra requirement that every support already belongs to the computed table.

**Proposition C1.** If a finite expansion satisfying (C1)–(C2) exists, then \(C(M)\) is exactly the table of true simultaneous \(\mathbf W=\operatorname{Pol}(\mathbf V)\) records.

**Proof.** Fix a surjective morphism \(\mu:A^*\twoheadrightarrow M\), and choose for each letter \(a\) an element \(n_a\in N\) above \(\mu(a)\). Let \(\lambda:A^*\to N\) be the resulting morphism, so \(\eta_N\lambda=\mu\). We claim

\[
u\le_{\mathbf W}v
\quad\Longrightarrow\quad
\mu(v)\in\rho_N(\lambda(u)).
\tag{C3}
\]

Use the profinite factorization forest for \(\lambda\) and the cut-transfer lemma from the old manuscript. For \(u=\varepsilon\), the comparison gives a \(\mathbf V\)-pair \((1_N,\lambda(v))\); (C2), with \(1_M\in\rho_N(1_N)\), proves (C3). For a letter \(a\), transfer its marked cut to write \(v=v_1av_2\) with \(\varepsilon\le_{\mathbf W}v_1,v_2\), and use the empty-word case, diagonal containment and support multiplication.

At a binary forest node, transfer the cut to the same upper word and multiply the two inductive support inclusions. At an idempotent node write

\[
u=u_1u'u_2,\qquad
\lambda(u_1)=\lambda(u')=\lambda(u_2)=\lambda(u)=n=n^2,
\]

where the two outer factors have smaller depth. Transfer the cuts to \(v=v_1v'v_2\). Induction puts \(\mu(v_1),\mu(v_2)\) in \(\rho_N(n)\). The middle comparison gives the \(\mathbf V\)-pair \((n,\lambda(v'))\), so (C2) gives \(\mu(v)\in\rho_N(n)\). This proves (C3).

The same \(\lambda(u)\) works for every upper word \(v\). Therefore the entire true profile

\[
D(u)=\{\mu(v):u\le_{\mathbf W}v\}
\]

lies in \(\rho_N(\lambda(u))\). By (C1) and weakening, \((\mu(u),D(u))\in C(M)\). Soundness of the finite saturation gives the opposite inclusion. \(\square\)

This checks the simultaneous conclusion explicitly. The argument does not require attaching the computed record to every original source word in a semantic realization.

### What a finite flow already gives

The canonical operator \(\beta\) proved above satisfies the blowup axioms of Henckell–Herman [1, Definition 6.2]. Their product expansion [1, Section 7] supplies a finite flow with values in the following family of sets. This invokes their finite construction; it does not invoke a stability theorem for the present variety.

Discard empty supports, and put

\[
G=\{(s,f): (s,F)\in S,\ f\in F\}\subseteq M\times M.
\tag{C4}
\]

Identify \((s,F)\), for \(F\ne\varnothing\), with the homogeneous set \(\{(s,f):f\in F\}\subseteq G\). These sets contain all singletons of \(G\) and are closed under multiplication and nonempty subsets. Removing empty records changes neither the Green preorders nor regularity among the remaining records: an empty-support multiplier cannot produce a nonempty product. Thus the proved properties of \(\beta\) apply to this family without modification.

For clarity, the finite-flow information needed below is just a finite automaton over \(G\), an initial state \(I\), and a homogeneous value \(v(q)\) in that family at every noninitial state, satisfying

\[
g\in v(I\cdot g),\qquad
v(q)\{g\}\subseteq v(q\cdot g).
\tag{C5}
\]

Positive inputs leave \(I\) and never return to it. The cited construction supplies these properties. We now give the additional elementary argument that turns the flow into an actual relational expansion.

**Lemma C2.** From such a finite flow one can effectively construct a finite monoid and supports satisfying every condition in (C1).

**Proof.** Let \(\tau:G^+\twoheadrightarrow T\) be its transition morphism. For each transition \(t\), take the evaluations of all words inducing that transition:

\[
R_t=\{\operatorname{ev}_G(w): w\in G^+,\ \tau(w)=t\}.
\tag{C6}
\]

Induction using (C5) shows

\[
\varnothing\ne R_t\subseteq v(I\cdot t).
\tag{C7}
\]

Thus \(R_t\) is homogeneous and is an allowed set by weakening. Its common first coordinate defines \(\eta_T(t)\). Concatenation gives

\[
R_tR_u\subseteq R_{tu}.
\tag{C8}
\]

Since these sets are nonempty, their first coordinates satisfy \(\eta_T(tu)=\eta_T(t)\eta_T(u)\).

Restrict to the transition subsemigroup \(T_\Delta\) generated by the diagonal inputs \((s,s)\), for \(s\in M\). Every \(t\in T_\Delta\) has a diagonal-word representative, so

\[
(\eta_T(t),\eta_T(t))\in R_t.
\]

Adjoin a fresh identity, obtaining \(N=T_\Delta^1\). On its old elements define

\[
\eta_N(t)=\eta_T(t),\qquad
\rho_N(t)=\{f:(\eta_T(t),f)\in R_t\}.
\tag{C9}
\]

Give the new identity source \(1_M\) and support \(\{1_M\}\). The map is a monoid morphism and is onto, since every diagonal input supplies its chosen source \(s\). Equations (C7)–(C9) prove table membership, source containment, and support multiplication. The diagonal unit handles the new identity.

Everything is finite: generate the subsemigroup of \(G\times T\) generated by \((g,\tau(g))\) and read its preimages over \(T\). This computes every set (C6). \(\square\)

Using raw root-state values \(v(I\cdot t)\) as supports would not justify (C8); using transition preimages is essential to this argument.

### Why this particular cover cannot supply stability

The finite expansion in Lemma C2 fails (C2) on the actual terminal fourth-level table constructed in `fourth-level-expansion-test.md`. Every support in that example is contained in \(\{s,0\}\). A zero-only tagged input activates a persistent ideal coordinate in the product flow, so it cannot induce the same transition as a diagonal word with nonzero source. Consequently the exact extracted supports are singletons, even though the saturation has already computed \((e,\{e,0\})\). A genuine \(\operatorname{co}P_3\)-pair then violates (C2).

The original attempted transport argument therefore cannot be completed for this cover. Its two identified difficulties were:

* The function \(n\mapsto(\eta_N(n),\rho_N(n))\) is only submultiplicative, so it cannot push lower pairs into \(S\) as a monoid morphism would.
* Different entries of \(R_n\) can be witnessed by input words with different lower theories. Even if \(n^2=n\), (C8) gives only \(\rho_N(n)^2\subseteq\rho_N(n)\), not an idempotent record with that support.

The subgroup bounds in the cited product-expansion theorem do not establish stability for arbitrary \(\mathbf V\)-pairs. Nor do quotient naturality or flattening supply the missing source comparison.

There is also a unit qualification for a general lower variety: support \(\{1_M\}\) need not satisfy (C2) if \(\varepsilon\) has nontrivial lower upper words. At the fourth level this particular issue disappears. For \(\mathbf V=\operatorname{co}P_3\), the test \(\{\varepsilon\}\) belongs to \(\mathbf V\), and the freshly adjoined identity has only the empty word in its diagonal-input preimage. Every lower pair from that identity is therefore trivial. The new counterexample concerns a different idempotent and does not use the unit qualification.

Constructing another finite expansion satisfying (C1)–(C2) would complete the proposed finite-expansion route. The new note proves that source-containing records suffice at every saturation round and uses those records themselves as inputs to a revised finite flow. Its structural conditions and its repair of the displayed fourth-level example are proved; its general fourth-level stability remains open. A propagation theorem for arbitrary \(\mathbf V\) would require further work, including the unit qualification.


## III. Reconstructing a source relation from its finite table

There is a natural strongest candidate for reconstruction: allow a word at a record precisely when **every finite factorization of that word can be labelled by the table**. This candidate has a clean universal property. It nevertheless fails on the actual first insertion round at every pure-order level at least three, including level four.

### The greatest realization of a table

Put \(K=\widehat{A^*}\), and fix a continuous morphism \(\mu:K\to M\). A finite table is an ordered monoid \(T\) with a morphism \(d:T\to M\), constant on comparable elements. A realization is a closed relation \(R\subseteq K\times T\) satisfying:

* \((x,t)\in R\) implies \(\mu(x)=d(t)\);
* \((\varepsilon,1)\in R\), and \(R\) is closed under products and weakening in \(T\);
* if \((xy,t)\in R\), there are \((x,p),(y,q)\in R\) with \(t\le pq\).

The last condition says that records admit cuts. The occupied table consists of the records with nonempty rows. In this section, all records of \(T\) are assumed occupied in at least one realization.

Write \(T_s=d^{-1}(s)\). For a nonempty finite factorization \(\pi:x=x_1\cdots x_k\), set

\[
P_T(\pi)=\downarrow(T_{\mu(x_1)}\cdots T_{\mu(x_k)}),
\qquad
\Phi_T(x)=\bigcap_{\pi}P_T(\pi).
\tag{R1}
\]

Factors may equal \(\varepsilon\), but \(k\ge1\). Define

\[
(R_T^{\max})_t=\{x:t\in\Phi_T(x)\}.
\tag{R2}
\]

**Theorem R1.** The relation \(R_T^{\max}\) is the greatest realization of \(T\).

**Proof.** Refinement of a factorization can only decrease its set \(P_T(\pi)\). Any two finite factorizations of a free profinite word have a common refinement, by equidivisibility. Since \(T\) is finite, the intersection in (R1) is attained by a single finite factorization: choose factorizations excluding each missing record and refine them together.

Concatenating attaining factorizations for \(x\) and \(y\) gives

\[
\Phi_T(xy)\subseteq\downarrow\bigl(\Phi_T(x)\Phi_T(y)\bigr).
\]

For the reverse inclusion, refine any factorization of \(xy\) together with the cut \(x\mid y\). Membership of \(p\in\Phi_T(x)\) and \(q\in\Phi_T(y)\) supplies labels on the two sides whose products dominate \(p\) and \(q\). Regrouping according to the original factorization shows that its label products dominate \(pq\). Thus

\[
\Phi_T(xy)=\downarrow\bigl(\Phi_T(x)\Phi_T(y)\bigr).
\tag{R3}
\]

This gives both multiplication and cuts. The one-factor factorization prescribes the source image. Weakening is automatic. Every factorization of \(\varepsilon\) consists of empty words, and the unit allows any element of \(T_1\) to be distributed across them. Hence \(\Phi_T(\varepsilon)=T_1\), in particular the unit is present. This explains why the empty factorization was excluded.

For closedness, the complement of row \(t\) is the union, over finite image sequences \(s_1,\ldots,s_k\) with

\[
t\notin\downarrow(T_{s_1}\cdots T_{s_k}),
\]

of the recognizable clopen sets

\[
\mu^{-1}(s_1)\cdots\mu^{-1}(s_k).
\]

Finally, repeated cuts in any realization force every occupied pair \((x,t)\) to pass every factorization test in (R1). Every realization is therefore contained in \(R_T^{\max}\). A realizing relation for \(T\) witnesses that every row of (R2) is nonempty. \(\square\)

The theorem does not assert that these closed rows are recognizable or that comparisons with them are automatically decidable.

#### Why this candidate works at the second level

This paragraph uses one already proved result from the fourth-level companion: the \(P_2\) lower cones of a target depend only on its occupied table, including its order and source-image map. Here \(P_j=\Sigma_j[<]\), and \(\mu\) is refined to record content and isolate the literals.

For an admissible target \(R\), put

\[
D_{j,R}(x)=\{r:\exists y\in R_r,\ x\le_{P_j}y\},
\qquad
A_{j,R}(B)_{(l,F)}=\{x\in B_l:F\subseteq D_{j,R}(x)\}.
\tag{R4}
\]

The demands in \(F\) share their source \(x\); their upper witnesses may differ. Let \(U_s=\mu^{-1}(s)\).

**Corollary R2.** The full second-level profile relation \(A_{2,R}(U)\) is the greatest realization of its occupied table. Moreover, second-level decoration preserves greatest realizations.

**Proof.** Let \(B=A_{2,R}(U)\), and let \(Z\) be another realization of its occupied table. If \(x\in Z_{(s,F)}\), target invariance and reflexivity give \(y\in B_{(s,F)}\) with \(x\le_{P_2}y\). Transitivity transfers every demand in \(F\) to \(x\); its record prescribes \(\mu(x)=s\). Thus \(x\in B_{(s,F)}\), proving maximality.

More generally, suppose \(B\) is greatest and \(Z\) realizes the table of \(A_{2,R}(B)\). Projecting \(Z\) to its old record coordinate gives a realization of the table of \(B\), hence a subrelation of \(B\). The preceding lower-cone argument then transfers the incoming demands to the same source. Therefore \(Z\subseteq A_{2,R}(B)\). \(\square\)

### A failure on the actual generated stages

We now give a fixed explicit morphism for which greatest realization adds a false source profile at the first genuine insertion round. No arbitrary auxiliary ideal is used.

Use \(A=\{a,b,c\}\). Let \(\mu\) record content, length truncated at two, first and last letters, and the parity of the number of contiguous occurrences of \(ab\). For nonempty words, the endpoint and parity coordinates multiply by

\[
(f,l,p)(f',l',p')=
\bigl(f,l',p+p'+[l=a\text{ and }f'=b]\bigr),
\tag{R5}
\]

with parity modulo two. Take \(M\) to be the image. The truncated length isolates \(\varepsilon\) and the letters.

Put

\[
H=(acbc)^\omega,\qquad J=(abc)^\omega,
\qquad Z=(abc)^{\omega+1}.
\tag{R6}
\]

These words have the same content, truncated length and endpoints. Since the boundary \(c\mid a\) contributes no \(ab\), their images satisfy

\[
\mu(H)=\mu(J)=e,\qquad\mu(Z)=g,
\qquad e^2=e,\quad eg=ge=g,\quad g^2=e.
\tag{R7}
\]

The word \(H\) avoids \(ab\). Every word of \(U_g\) contains \(ab\): this holds for the finite words in that preimage, and the occurrence test is clopen. On the other hand, \(J\) and \(Z\) agree on every first-order language, since their images agree in every finite aperiodic monoid.

Fix \(j\ge3\). The actual \(P_j\) stages \(Q_n\) start at the weakened diagonal. An insertion at an idempotent word \(x\), carrying an idempotent record \((s,F)\), permits

\[
\bigl(x,(s,F\cup F\{\mu(z)\}F)\bigr)
\quad\text{if }x\equiv_{P_{j-1}}z.
\tag{R8}
\]

Each round is closed under products, weakening and limits. These are the Boolean-lower semantic stages of polynomial completion. Their soundness follows directly from the polynomial insertion inequality.

The initial record \((e,\{e\})\) at \(J\) is idempotent. Equation (R8) with middle \(Z\) therefore gives

\[
(J,t)\in Q_1,
\qquad t=(e,\{e,g\}).
\tag{R9}
\]

However, avoiding \(ab\) is a \(\operatorname{co}P_2\) language, hence a \(P_j\) language. It separates \(H\) from every possible upper witness with image \(g\). Consequently

\[
(H,t)\notin Q_n\quad\text{for every }n,
\tag{R10}
\]

and the same pair is absent from the full true profile relation.

**Theorem R3.** If \(T_n=\operatorname{pr}Q_n\), then

\[
(H,t)\in R_{T_n}^{\max}\setminus Q_n
\qquad(n\ge1).
\tag{R11}
\]

The conclusion holds at the terminal stage and also for the full relation of true \(P_j\) profiles.

**Proof.** It suffices to check every finite factorization of \(H\) against \(T_1\), since the labels used remain available later. Take \(H=x_1\cdots x_k\). At least one factor \(x_i\) is infinite. It avoids \(ab\), has truncated length two, and has full content: every length-four factor of the periodic word \((acbc)^\omega\) contains all three letters, and an infinite profinite word has a finite prefix of length four. The latter follows from

\[
\overline{A^{\ge4}}=\bigcup_{w\in A^4}wK.
\]

Let \(f,l\) be the first and last letters of \(x_i\), and put \(p=fc\), \(q=cl\). These words and their boundaries with \(J\) contain no \(ab\). Thus

\[
\mu(pJq)=\mu(x_i)=s_i,
\]

whereas \(\mu(pZq)=s_i^+\) differs only by its parity coordinate. Multiplying (R9) by the diagonal records of \(p\) and \(q\) gives the actually occupied label

\[
\bigl(s_i,\{s_i,s_i^+\}\bigr)\in T_1.
\tag{R12}
\]

Label every other factor by its diagonal record. The product of these labels is exactly \(t\): choosing \(s_i\) gives \(e\); choosing \(s_i^+\) changes only one parity coordinate, with all boundary contributions unchanged, and gives \(g\). Every factorization therefore passes (R1). Equation (R10) proves strictness. The same labels persist in every later stage and in the full true relation. \(\square\)

The diagonal itself is a greatest realization. Thus a genuine insertion round leaves the class, and completing the saturation does not restore membership in it.

#### The extra words change a query needed at level four

Refine \(\mu\) by a finite morphism \(\nu\) recognizing occurrence of \(ab\). Let \(V\) be the target of all \(\nu\)-preimages, with its source-image map to \(M\), and choose \(r=\nu(H)\). Its row \(V_r\) contains \(H\) and consists entirely of words avoiding \(ab\).

Every genuine source in row \((Q_n)_t\) contains \(ab\), by soundness and the demanded upper image \(g\). Since containing \(ab\) is a \(P_2\) test, no such source has a \(P_2\)-upper word in \(V_r\). Hence

\[
A_{2,V}(Q_n)_{(t,\downarrow r)}=\varnothing.
\tag{R13}
\]

After greatest realization, \(H\) itself supplies the missing witness:

\[
H\in A_{2,V}(R_{T_n}^{\max})_{(t,\downarrow r)}.
\tag{R14}
\]

The failure therefore affects an actual source observation used by the fourth-level recurrence. It is not confined to an irrelevant difference of closed sets.

This disproves the proposed **pointwise replacement by greatest realization**. It does not prove that two actual stages with equal tables have different observations, that every possible finite invariant fails, or that a finite stable cover cannot exist. A cover may replace sources while preserving the finite records needed by completeness; the counterexample leaves that route open.


## IV. Which concepts earn a place in the proof?

The distinction between a research result and a concept needed in the final proof matters here. The following is the editorial decision for each introduced object.

| Concept or result | Mathematical purpose | Decision for the main proof |
|---|---|---|
| A record \((s,F)\) with a common source | Retains simultaneous upper requirements; separate pairwise witnesses do not support the insertion argument. | Keep. |
| The update using \(F\rho(r)F\) | Uses every already supported middle value; makes quotient normalization exact. | Keep for this finite-saturation route. Do not silently replace it by the earlier point-middle update. |
| The greatest absorbing extension \(A_e\) | Gives a canonical, genuinely greatest choice under the necessary local units. | Keep if this route proves completeness. |
| The operation \(\beta\) | Extends that canonical choice to regular records, with the strict Green descent needed by a finite expansion. | Keep together with \(A_e\) as one algebraic lemma. |
| Quotient compatibility and flattening | Show coherence of the finite construction and remove specific lifting/iteration concerns. They do not transport actual source comparisons. | Supporting results until used in the stability proof. No extra abstract terminology is needed. |
| Homogeneous sets and the finite flow | Connect the proved algebra to an existing finite expansion construction. | Keep inside the construction lemma only if its stability is proved. Do not make them the organizing objects of the whole paper. |
| Transition preimages \(R_t\) | Supply the relational multiplication that raw state values do not guarantee. | Necessary inside this particular cover construction. Hide them after the lemma has established (C1). |
| The greatest realization \(R_T^{\max}\) | Gives a precise reconstruction proposal and makes its failure testable. | Keep as a structural appendix or research explanation; remove from the main proof, where it currently replaces no operation. |
| The parity morphism and \(H,J,Z\) | Prove that actual generated stages, including terminal ones, fail that reconstruction in a query relevant at level four. | Keep as the one source counterexample in this continuation. No collection of additional generic source examples is needed here. |
| The selected realizations \(E_n\) in the appendix | Show that each finite candidate table occurs inside its actual fourth-level semantic stage, with cuts. | Supporting result for further comparison arguments; not an additional object in the proposed main proof. |
| The bounded arrays in the fifth-level companion | Replace a procedure-valued input by finite data with an explicit a priori bound. | Technical companion. They do not remove the nested comparisons and do not improve the main proof merely by being finite. |

No new calculus, class of expressions, categorical packaging, or general-purpose property of a variety is introduced. The proposed main statement remains about finite relational expansions and their supports.

### Cleanliness grade

With the old manuscript fixed at 10/10, the complete all-level proposal remains **7/10**. The fourth-level finite-target specialization remains about **8/10**, once semantic completion is available. The fifth-level finite-array extension is about **7/10**: it reaches further, but retains more nested completions and is less clean.

The finite-expansion route in this note is not a completed proof, so it should not receive a higher proof grade on the strength of its missing stability clause. The new algebra makes that route more concrete; the counterexample removes an attractive but invalid reconstruction. Neither reduces the effective induction in the currently complete proof.

The improvement worth seeking is now specific: establish (C2), first at the fourth level, for a corrected construction such as the flow over source-containing records. The original exact tagged-fiber construction is excluded by the later counterexample. A successful corrected proof would replace an entire layer of semantic source bookkeeping. Merely restating that bookkeeping as a property of the finite flow would not supply the desired simplification.

## References and dependencies

1. Karsten Henckell and Samuel Herman, [*Product Expansions Redux*](https://arxiv.org/pdf/2110.11513), especially Definition 6.2 and Section 7. Used for the standard blowup terminology and the finite flow construction. Its subgroup upper-bound application is not used as a theorem about the lower-variety pairs considered here.
2. The accompanying [fourth-level finite-target proof](sandbox:/workspace/scratch/5ae6428a543d/output/sigma4-finite-target-proof.md), Theorem 1, supplies second-level target invariance for Corollary R2. Its semantic-completion dependency is stated there.
3. The old manuscript's polynomial insertion inequality, cut-transfer lemma, and profinite factorization forest are the language-theoretic ingredients of Proposition 1 and Proposition C1. The flawed stability argument for its proposed finite expansion is not used.

The new algebra, the structural transition-preimage construction, and the actual-stage counterexample were checked independently. Later independent checks establish the fourth-level failure of (C2) for the particular tagged-fiber cover. They do not establish (C2) for the revised flow or a general finite stable-cover theorem.


## Appendix. The small tables occur inside the actual fourth-level stages

The following supporting fact connects the finite candidate to the semantic stages used in the fourth-level computation. It does not prove the missing stability condition.

Fix a surjective \(\mu:A^*\twoheadrightarrow M\), and take \(\mathbf V=\operatorname{co}P_3\), so \(\operatorname{Pol}(\mathbf V)=P_4\). Let \(Q_n\) be the actual Boolean-lower fourth-level stages defined by (R8).

**Proposition A1.** For each \(n\), there is a closed weakened multiplicative relation \(E_n\), containing the diagonal and admitting cuts, such that

\[
\operatorname{pr}E_n=C_n(M),\qquad E_n\subseteq Q_n.
\tag{A1}
\]

**Proof.** Start with the diagonal. Suppose \(E_n\) has been chosen. Substitute one actual witness in \(E_n\) for each canonical record letter in a pair used by the finite update. This gives

\[
z\le_{P_3}a,\qquad (a,t),(z,r)\in E_n,
\qquad t=(e,F)=t^2.
\]

Put \(x=a^\omega\), \(p=a^{\omega-1}\). Both carry the record \(t\). For each \(m\in\rho(r)\), choose a \(P_4\)-upper word \(z_m\) of \(z\) with image \(m\). Since \(P_4\) contains \(\operatorname{Bool}(P_3)\), the words \(z,z_m\) agree on \(P_3\), so \(z_m\le_{P_3}a\).

For \(y_m=pz_mx\),

\[
x^2=x,\qquad xy_m=y_mx=y_m,\qquad y_m\le_{P_3}x.
\]

Insertion for \(P_4=\operatorname{Pol}(\operatorname{co}P_3)\) gives \(x\le_{P_4}y_m\). Choose upper witnesses \(p_f,x_{f'}\) of \(p,x\), respectively, with images \(f,f'\in F\). Then

\[
x\le_{P_4}p_fz_mx_{f'},\qquad
\mu(p_fz_mx_{f'})=fmf'.
\]

The middle word on the right agrees with \(x\) on \(P_3\). It therefore supplies an actual Boolean-lower insertion at that same idempotent source \(x\). Its elementary label has support

\[
F\cup F\{fmf'\}F\subseteq F\cup F\rho(r)F,
\]

so it belongs to \(C_{n+1}(M)\), and its record absorbs \(t\) on both sides. Multiply these elementary additions at \(x\). Their product dominates each of them and hence dominates the desired finite update, because

\[
\bigcup_{m,f,f'}F\{fmf'\}F
=F^2\rho(r)F^2=F\rho(r)F.
\]

Cross terms are harmless: the product already belongs to the product-closed table \(C_{n+1}(M)\), and weakening gives the requested update. If \(F\) or \(\rho(r)\) is empty, retain the old record.

Choose this finite collection of actual additions for every required finite update and call their union \(B_n\). Put

\[
E_{n+1}=\langle E_n\cup E_nB_nE_n\rangle,
\tag{A2}
\]

where brackets mean closed generation under products and weakening. Padding preserves cuts. To check the essential case, cut an elementary source \(x=uv\) and refine against \(x=xx\). If \(u=xw\) and \(wv=x\), cut the old record \(t\) along \(w\mid v\) and put the new label \(g\) on the intact first copy of \(x\); the product of the resulting labels dominates \(gt=g\). The other case uses the intact last copy and \(tg=g\). Products, weakening and compact limits preserve this cut property.

All labels in (A2) remain in \(C_{n+1}(M)\), and every generating update of that table has just been realized. Every chosen addition is a genuine insertion from \(Q_n\). This proves both assertions of (A1) by induction. \(\square\)

After the fixed content and literal refinement, second-level target invariance therefore applies to \(E_n\) with finite table \(C_n(M)\). This does not answer the next reverse third-level comparison into a specified source row, and it does not lift such a comparison to the canonical record alphabet.

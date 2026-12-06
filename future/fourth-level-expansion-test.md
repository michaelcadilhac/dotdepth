# Finite expansions at the fourth level: retain the source in every support

## Result and present status

The finite-flow proposal now has a genuine fourth-level test. It gives three conclusions.

1. The cover obtained from **exact transition fibers of the previously proposed, unanchored product flow is not stable**. The failure occurs on an aperiodic monoid whose full-middle saturation is already complete after one round. It is therefore a failure of that cover construction, not evidence that the saturation is incomplete.
2. On this same example, the desired relational expansion is particularly simple: it lives on the original monoid. The correct supports are singletons or sets of the form \(\{s,0\}\). The product flow loses the enlargement to zero when its inputs are single tagged values.
3. There is a more direct construction to investigate. The saturation can be computed using only records that contain their own source, with no change to any round after ordinary weakening. Run the finite flow over those records themselves and take unions of their supports along transition fibers. This yields all the structural conditions of a correct relational expansion and removes the fourth-level obstruction below.

The general lower-pair stability of this revised construction is **not proved**. In particular, this note does not replace the complete proof by a claimed finite-expansion theorem. Its positive contribution is a proved reduction of the saturation and a cleaner finite-flow construction; its negative contribution identifies exactly why the preceding construction cannot supply the missing theorem.

The proof is organized around the fourth-level example and the two different ways of retaining its information. A contextual order on supports is recorded in Appendix B as an alternative finite certificate. It is not proposed as an additional organizing concept for the main proof.

## 1. The finite saturation and the theorem we still need

We assume the standard notions and comparison lemmas of `main.tex`, including polynomial insertion and the stable-expansion completeness argument. Put

\[
P_j=\Sigma_j[<],\qquad
\mathbf V=\operatorname{co}P_3,\qquad
\mathbf W=\operatorname{Pol}(\mathbf V)=P_4.
\]

For a finite monoid \(M\), records are pairs \((s,F)\in M\times2^M\), with

\[
(s,F)(t,G)=(st,FG),\qquad
(s,F)\le(t,G)\iff s=t\text{ and }F\subseteq G.
\]

Write \(\eta(s,F)=s\) and \(\rho(s,F)=F\). Start with all weakenings of the diagonal. At each round, for every idempotent \(t=(e,F)\) and every ordinary \(\mathbf V\)-pair \((t,r)\) in the current finite monoid, adjoin

\[
\bigl(e,F\cup F\rho(r)F\bigr),
\tag{1}
\]

then close under multiplication and weakening. Denote the rounds by \(C_n(M)\) and the terminal monoid by \(C(M)\). The lower pairs are computed in the underlying ordinary monoid, not in the auxiliary support order.

This construction is sound: every computed support has one common \(P_4\)-lower witness. For (1), choose common witnesses for the finitely many current records and substitute them into the lower-pair witnesses. Polynomial insertion permits the entire middle support between two independently chosen boundary witnesses. Products, weakening, and profinite limits preserve this common-source property.

The missing general result is the existence of a finite monoid \(N\), a surjective morphism \(\eta_N:N\to M\), and nonempty supports \(\rho_N(n)\) such that

\[
\begin{aligned}
&\eta_N(n)\in\rho_N(n),
&&\bigl(\eta_N(n),\rho_N(n)\bigr)\in C(M),\\
&\rho_N(n)\rho_N(m)\subseteq\rho_N(nm),
\end{aligned}
\tag{2}
\]

and

\[
n^2=n,\quad(n,m)\text{ a }\mathbf V\text{-pair}
\quad\Longrightarrow\quad
\rho_N(n)\{\eta_N(m)\}\rho_N(n)\subseteq\rho_N(n).
\tag{3}
\]

Conditions (2) give a correct finite relational expansion. Condition (3) is its stability. The valid factorization-forest argument from the old manuscript then proves simultaneous completeness of the table. The previous continuation proved (2) for one particular flow construction and left (3) open. Section 4 below disproves (3) for that construction.

## 2. A fourth-level example whose saturation is completely explicit

### 2.1. An actual third-level comparison

Let \(B=\{a,b,c\}\), and let \(L\subseteq B^*\) be the language of words avoiding the contiguous factor \(ab\). Then \(L\in\operatorname{co}P_2\). Introduce a new letter \(d\), put \(D=B\cup\{d\}\), and define

\[
K=D^*\setminus D^*dLdD^*.
\tag{4}
\]

Thus \(K\) says that every completed gap between consecutive \(d\)'s contains \(ab\). Since the middle factor \(L\) contains no \(d\), the displayed delimiters are consecutive. We have \(K\in\operatorname{co}P_3\).

Set

\[
x=(acbc)^\omega,\qquad y=xabx,
\]

and

\[
u=(dy)^\omega,\qquad
v=(dy)^{\omega-1}dx(dy)^\omega.
\tag{5}
\]

The scattered-subword comparison \(ab\le_{P_1}x\) gives \(x\le_{P_2}y\) by polynomial insertion. Hence \(y\le_{\operatorname{co}P_2}x\), and multiplication gives

\[
u\le_{\operatorname{co}P_2}v.
\]

Now \(u^2=u\) and \(uvu=v\). A further insertion therefore yields

\[
u\le_{P_3}v.
\tag{6}
\]

Every completed \(d\)-gap in \(u\) contains \(ab\), while \(v\) has the displayed gap \(dxd\), which avoids it. Consequently

\[
u\in\overline K,\qquad v\notin\overline K.
\tag{7}
\]

These assertions can equally be checked on sufficiently large finite-power approximations. This supplies the required comparison explicitly; no appeal to an abstract strictness theorem for the hierarchy is needed.

### 2.2. The block monoid

Let \(\nu:D^*\twoheadrightarrow T\) be the syntactic morphism of \(K\). The complement of \(K\) is a two-sided ideal. All words outside \(K\) are therefore syntactically equivalent, and their image is an absorbing zero \(\zeta\in T\). Thus

\[
K=\nu^{-1}(T\setminus\{\zeta\}),\qquad
\nu(u)\ne\zeta,\quad\nu(v)=\zeta.
\tag{8}
\]

Every fiber of \(\nu\) belongs to \(\operatorname{Bool}(P_3)\): a syntactic fiber is a Boolean combination of the finitely many two-sided quotients of \(K\). The monoid \(T\) is aperiodic.

Add an outer delimiter \(\#\), let \(A=D\cup\{\#\}\), and form the disjoint union

\[
M=T\;\sqcup\;(T\times T)\;\sqcup\;\{0\}.
\tag{9}
\]

The new zero \(0\) is distinct from \(\zeta\). Extend multiplication in \(T\) by

\[
\begin{aligned}
t(p,q)&=(tp,q),\\
(p,q)t&=(p,qt),\\
(p,q)(r,s)&=
\begin{cases}
(p,s),&qr=\zeta,\\
0,&qr\ne\zeta,
\end{cases}
\end{aligned}
\tag{10}
\]

and make \(0\) absorbing. The unit is \(1_T\).

Here is the interpretation that verifies the multiplication and associativity. Extend \(\nu\) to \(\mu:A^*\to M\) by \(\mu(\#)=(1_T,1_T)\). A word without \(\#\) receives its \(T\)-image. A word with a completed outer gap in \(K\) receives zero. Every other word containing \(\#\) receives the pair of images of its initial and final partial gaps. Concatenation of these summaries is exactly (10). Every summary occurs, so \(\mu\) is onto.

The zero language is

\[
\mu^{-1}(0)=A^*\#K\#A^*\in P_4.
\tag{11}
\]

This monoid is aperiodic: its top part \(T\) is aperiodic, and a block element \((p,q)\) squares either to itself or to zero.

### 2.3. All possible fourth-level supports

**Lemma 1.** Every true simultaneous \(P_4\)-record has support contained in

\[
\{t\}\quad(t\in T),\qquad
\{b,0\}\quad(b\in T\times T),\qquad
\{0\}\quad\text{at source }0.
\tag{12}
\]

**Proof.** Presence and absence of \(\#\) are both \(P_4\)-tests. In the absence of \(\#\), all \(T\)-fibers are \(P_4\)-languages, so an upper word has the same \(T\)-image.

For a source with a delimiter, the first-gap image \(p\) is tested by

\[
\nu^{-1}(p)\;\#\;A^*,
\]

and the last-gap image \(q\) by

\[
A^*\;\#\;\nu^{-1}(q).
\]

These are \(P_4\)-languages. Indeed, the fibers belong to \(\operatorname{Bool}(P_3)\subseteq P_4\), and \(P_4\) is closed under marked products. Regard the fibers as languages over \(A\), restricted to \(D^*\). An upper word must preserve both gap images. Its image is therefore the same block element unless it becomes zero. Finally, (11) forces any upper word of a zero source to remain zero. ∎

Put

\[
H=(\#v)^\omega,\qquad Z=(\#u)^\omega.
\tag{13}
\]

By (6),

\[
Z\le_{P_3}H,
\qquad H\le_{\operatorname{co}P_3}Z.
\tag{14}
\]

Their images are

\[
\mu(H)=e=(1_T,\zeta),\qquad e^2=e\ne0,
\qquad \mu(Z)=0.
\tag{15}
\]

Map each alphabet letter to its diagonal record. Equations (14)–(15) give a lower pair in \(C_0(M)\), so the first update contains

\[
(e,\{e,0\}).
\tag{16}
\]

For arbitrary \(p,q\in T\), multiply this record on the left by the diagonal \(p\)-record and on the right by the diagonal \((\zeta,q)\)-record. The result is

\[
\bigl((p,q),\{(p,q),0\}\bigr).
\tag{17}
\]

Lemma 1 and soundness now determine the entire terminal table:

\[
\begin{aligned}
C(M)=C_1(M)=
&\{(t,F):t\in T,\ F\subseteq\{t\}\}\\
{}\cup{}&\{(b,F):b\in T\times T,\ F\subseteq\{b,0\}\}\\
{}\cup{}&\{(0,F):F\subseteq\{0\}\}.
\end{aligned}
\tag{18}
\]

This is also the full table of true simultaneous records. Every allowable support in (12) was computed in the first round, and no true support lies outside that list.

## 3. The simple relational expansion that the example already admits

Take \(N=M\), let \(\eta_N\) be the identity, and define

\[
\rho_*(t)=\{t\}\quad(t\in T),\qquad
\rho_*(b)=\{b,0\}\quad(b\in T\times T),\qquad
\rho_*(0)=\{0\}.
\tag{19}
\]

Its records belong to (18). Directly from (10),

\[
\rho_*(s)\rho_*(t)=\rho_*(st).
\tag{20}
\]

Thus even equality holds in the multiplicative condition of (2).

Stability has two substantive cases. For a block idempotent \(b\),

\[
bMb\subseteq\{b,0\}.
\tag{21}
\]

Therefore \(\rho_*(b)\{m\}\rho_*(b)\subseteq\rho_*(b)\) for every middle element \(m\), without any lower-pair premise.

For an idempotent \(t\in T\), collapse the block ideal and the outer zero to a fresh zero, giving

\[
\pi:M\to T^0.
\]

The equality-ordered monoid \(T^0\) belongs to \(P_4\). Its top fibers belong to \(\operatorname{Bool}(P_3)\), with an additional test excluding letters outside \(T\); its fresh-zero fiber is an occurrence test. If \((t,m)\) is a \(\operatorname{co}P_3\)-pair, polynomial insertion in this quotient gives

\[
t=t\pi(m)t.
\tag{22}
\]

This forces \(m\in T\) and \(tmt=t\), proving stability of the singleton support. The case of the outer zero is immediate.

Hence (19) is a correct stable relational expansion. No further finite state information is needed for this example.

## 4. Why the previous exact-fiber construction loses the enlargement

The previous construction represented a nonempty record \((s,F)\) by the homogeneous set \(\{(s,f):f\in F\}\). Its input alphabet was the pair graph

\[
G=\{(s,f):(s,\{f\})\in C(M)\}.
\]

It applied the canonical blowup and the product flow to these single tagged inputs. A transition's support was then the set of second-coordinate evaluations of words inducing exactly that transition. Finally, the transition monoid was restricted to diagonal inputs.

For the table (18), every input is diagonal or has the form \((s,0)\).

### The persistent ideal

In the monoid of nonempty records, put

\[
\mathcal Z=\{(s,\{0\}):(s,\{0\})\in C(M)\}.
\tag{23}
\]

This is a two-sided ideal. The canonical blowup fixes it. To check the latter, nonregular records are fixed by definition. For a regular record, its local idempotent also has support \(\{0\}\). An absorbing extension with support \(F\) would have to satisfy \(\{0\}F=F\), forcing \(F=\{0\}\).

The product-flow formulas have a simple persistence property: an input in an ideal preserved by the blowup leaves an occupied coordinate in that ideal, and some such coordinate remains occupied thereafter. A same-class update retains a nonempty coordinate; a reset passes the old value times the new input downward. That output and its blowup remain in the ideal and are eventually retained at a lower coordinate. The null-coordinate rule also retains a nonempty suffix. Finitely many coordinates prevent indefinite downward passage.

These are precisely the local cases in Henckell–Herman, *Product Expansions Redux*, Sections 7.5–7.8. The persistence conclusion is independent of the allowed activator and ordering choices. The global value is a product of the retained local values, so an input \((s,0)\) forces its second support to be exactly \(\{0\}\) forever.

### The resulting contradiction

Let \(n\) be a transition with a diagonal representative and nonzero source image \(s\). Its root value contains \(s\). A word with first evaluation \(s\) and second evaluation zero must have used an off-diagonal input: a word made entirely of diagonal inputs has equal evaluations. By persistence, that word has zero-only root support and therefore cannot induce \(n\).

Since (18) allows only \(s\) or zero, the exact fiber support is

\[
\rho_{\mathrm{exact}}(n)=\{s\}.
\tag{24}
\]

The same singleton conclusion holds for source zero and for the adjoined unit. Thus the extracted cover has only diagonal supports, although the table already contains every record in (17).

Let \(\lambda:A^*\to N\) send each letter to its diagonal-input transition, and set

\[
n=\lambda(H),\qquad m=\lambda(Z).
\]

Then \(n^2=n\), and (14) supplies a genuine ordinary \(\operatorname{co}P_3\)-pair \((n,m)\). But

\[
\rho_{\mathrm{exact}}(n)=\{e\},\qquad \eta_N(m)=0,
\]

so

\[
\rho_{\mathrm{exact}}(n)\{\eta_N(m)\}\rho_{\mathrm{exact}}(n)
=\{0\}\not\subseteq\{e\}.
\tag{25}
\]

This disproves stability at the genuine fourth level. The issue is unrelated to the fresh identity. It also survives the Boolean presentation \(P_4=\operatorname{Pol}(\operatorname{Bool}(P_3))\): insertion gives \(H\le_{P_4}HZH\), hence agreement on all Boolean third-level tests, and the pair \((n,nmn)\) gives the same failure.

## 5. A reduction that removes unnecessary records

Call a record source-containing when \(s\in F\). Define \(R_n(M)\) by the same saturation, with only source-containing records and source-containing weakenings; compute its lower pairs in \(R_n(M)\) itself.

**Theorem 2.** For every round,

\[
C_n(M)=\mathord\downarrow R_n(M),
\qquad
R_n(M)=\{(s,F)\in C_n(M):s\in F\}.
\tag{26}
\]

In particular, both constructions stabilize at the same round, and

\[
(s,F)\in C_n(M)\Longrightarrow(s,F\cup\{s\})\in C_n(M).
\tag{27}
\]

**Proof.** Inclusion \(R_n\subseteq C_n\) follows inductively because ordinary monoid morphisms preserve lower pairs. Suppose \(C_n=\downarrow R_n\). The finite relation monoid

\[
E=\{(t,u)\in C_n\times R_n:t\le u\}
\]

projects onto \(C_n\). Lift a lower pair \((t,r)\) through this projection by a section on canonical letters; no homomorphic section is needed. Let the lifted second-coordinate evaluations be \(u,v\), so \(u\ge t\), \(v\ge r\). If \(t=(e,F)\) is idempotent, normalize the lifted comparison to

\[
U^\omega\le_{\mathbf V}U^{\omega-1}VU^\omega.
\tag{28}
\]

The corresponding pair in \(R_n\) has idempotent first value \(u^\omega\) and second value \(u^{\omega-1}vu^\omega\). Their supports contain \(F\) and \(F\rho(r)F\), respectively. The full-middle insertion at \(u^\omega\) therefore dominates (1), using \(F^2=F\). Products of dominating records dominate products, so weakening proves the next-round equality.

A source-containing weakening of a record in \(R_n\) remains in \(R_n\), which gives the second equality in (26) and then (27). Units and empty supports introduce no exception: the relation monoid has the actual diagonal unit, and a weakening with empty support is covered by the same argument. ∎

The map \((s,F)\mapsto(s,F\cup\{s\})\) is not a monoid morphism. The proof does not use it to transport lower pairs. The relation-monoid lift is what justifies changing the construction.

## 6. The revised finite flow: use the records as its inputs

Put \(R=R_\infty(M)\). This is already a relational expansion: its support map is multiplicative and contains the source. What it lacks is stability at all idempotents.

Compute the canonical blowup **inside \(R\)**. For an idempotent \(a\), let

\[
A_a=\max\{q\in R:a\le q,\ aq=qa=q\}.
\]

For regular \(q\), with a reflexive inverse \(q'\), set

\[
\beta(q)=A_{qq'}q;
\]

fix nonregular records. The algebra proved in the preceding continuation applies to any finite submonoid of the record monoid, so it applies to \(R\): the maximum exists, the definition is inverse-independent, and \(\beta\) is an idempotent inflationary blowup with the required Green properties.

Now use **all records of \(R\) as input letters**. A letter \(q\) enters the product flow as \(\beta(q)\). All Green classes and activators are computed in \(R\).

This extension of the published construction requires its own justification because \(R\) is not closed under arbitrary subsets. The regular and null component formulas use finite multiplication, Green relations, and activators. Their local identity says that old value times incoming label equals raw output times new value. Replacing each raw output by its blowup enlarges it. Telescoping through the coordinates therefore gives, for a noninitial state \(p\) and an input \(q\in R\),

\[
v(p)q\le v(p\cdot q),
\qquad
q\le v(I\cdot q).
\tag{29}
\]

All values stay in \(R\). A positive input is eventually consumed by a core coordinate, so a nonempty word does not return to the initial state. Neither subset closure nor the presence of all singleton tagged sets is used in this proof. Those requirements were needed only for the old choice of input labels.

Let \(\tau:R^*\twoheadrightarrow N\) be the transition morphism, with a fresh identity, and let \(\pi:R^*\to R\) be ordinary evaluation. For a nonidentity transition define

\[
\eta_N(n)=\eta(\pi(w))\quad(\tau(w)=n),
\qquad
\rho_N(n)=\bigcup_{\tau(w)=n}\rho(\pi(w)).
\tag{30}
\]

At the identity use \(\eta_N(1)=1_M\), \(\rho_N(1)=\{1_M\}\).

**Proposition 3.** Formula (30) is well defined and satisfies every condition in (2).

**Proof.** For every nonempty word \(w\), iterating (29) yields

\[
\pi(w)\le v(I\cdot\tau(w)).
\tag{31}
\]

All records in a transition fiber have the source of that one root value. Their union support also lies below its support. Each record in the union contains its own source, so the union does too; source-containing weakening puts the resulting record in \(R\). This proves well-definedness, soundness, and source containment. Evaluation and concatenation prove that \(\eta_N\) is a morphism and that \(\rho_N(n)\rho_N(m)\subseteq\rho_N(nm)\). Diagonal input records make \(\eta_N\) surjective. ∎

Everything in (30) is finite and effective once the current table and lower-pair information are available: compute the finite image of \((\tau,\pi)\) in \(N\times R\) and take the indicated unions.

This formulation removes the pair graph, singleton tagged inputs, and restriction to diagonal transitions from the construction. The supports themselves are the input information.

### Why it passes the fourth-level test

For the table (18), \(R\) contains the diagonal top and zero records, and, at each block source \(b\), the records \((b,\{b\})\) and \((b,\{b,0\})\). The canonical blowup identifies these two block records:

\[
\beta(b,\{b\})=\beta(b,\{b,0\})=(b,\{b,0\}).
\tag{32}
\]

For example, use the reflexive inverse \((\zeta,\zeta)\) of \(b=(p,q)\). Its local diagonal idempotent has the full absorbing extension given by (17), which proves (32). All other record types are fixed.

Replacing each input record of a word by its full record from (19) therefore leaves its transition unchanged. Their support product is \(\rho_*(\eta_N(n))\), by (20). Soundness gives the reverse inclusion, using (12). Thus throughout this example

\[
\rho_N(n)=\rho_*(\eta_N(n)).
\tag{33}
\]

The revised cover is the pullback of the simple stable cover from Section 3. In particular, it satisfies (3) here.

**Remaining theorem.** The assertion that (30) satisfies (3) for arbitrary \(M\) at the fourth level remains open. Source containment and (31) do not by themselves transport lower comparisons or make arbitrary supports in an idempotent transition fiber stable. This obligation is still substantial and must not be hidden inside the words “finite flow.”

## 7. Consequences for the proof's structure

The useful reduction is to perform the saturation with source-containing records. Ordinary weakening can be postponed to the readout. This deletes records from the actual calculation and gives every flowing support its intended meaning: it contains the value being expanded.

The revised flow is a more economical candidate for the missing expansion theorem. It is built directly over the computed record monoid, and it carries the computed supports into a finite relational expansion. Its structural proof is complete. Its stability proof is not.

The fourth-level example shows why the earlier construction should be discarded: it made target values into independent singleton inputs, and exact transition equality then separated the zero target from its source. The new construction keeps the whole computed support when it becomes an input. This is a mathematical distinction in what the expansion remembers, not a change of notation.

For a finished proof, the desired main structure is still: a sound saturation, a finite stable relational expansion supported by that saturation, and the forest completeness theorem. Until the middle theorem is proved generally, the complete witnessed-expansion proof remains the valid main argument.

### Concept audit

| Concept | Why it is needed | Place in a future main proof |
|---|---|---|
| A source and a simultaneous support | A later insertion must use two boundary choices above one source. Pairwise data alone do not express this. | Keep. |
| Source containment | It is available at every round and makes support-valued inputs into actual relational expansions. | Build it into the definition; do not add a separate named class. |
| Full-middle insertion | It preserves simultaneous witnesses and absorbs the extra sandwiches in the lifting proof. | Keep as the saturation rule. |
| The canonical blowup | It supplies a finite flow from the saturated regular structure. | Keep inside the construction lemma only if its stability proof succeeds. |
| The finite flow and transition fibers | They give a finite multiplicative organization of the supports, with (2) proved. | Construction detail, not the organizing language of the paper. |
| Contextual support order | It supplies an alternative finite sufficient certificate, but its general membership claim is unproved. | Appendix/research only. |
| The block monoid and nested-gap witnesses | They distinguish a real fourth-level obstruction from a low-level artifact. | Counterexample only; not new objects in the general proof. |

No calculus, expression language, or ad hoc property of a variety is needed for these results. The all-quotient cone relation and the broader substitution machinery investigated alongside them are omitted: they did not remove the remaining stability obligation.

### Grade

With the old manuscript fixed at 10/10 for cleanliness, the complete all-level proof remains **7/10**, and the fourth-level finite-target specialization remains about **8/10** once semantic completion is supplied. This continuation does not justify raising either grade: it has not shortened the complete effective induction.

The revised candidate is cleaner than the previous flow candidate because it deletes intermediate objects and has a clear semantic reason for its input labels. A higher grade for a *proof* would require the general stability theorem, not merely the successful example. The next useful step is to prove that theorem for (30), or find a genuine fourth-level counterexample to it. Introducing another layer of definitions before resolving that question would not improve the encapsulation.

## Appendix A. A small concrete realization

The language \(K\) has a four-state minimal DFA, with initial state \(0\), accepting states \(0,1,2\), and letter transformations

\[
a=(0,2,2,3),\quad b=(0,1,0,3),\quad
c=(0,1,1,3),\quad d=(1,3,3,3).
\]

Its transition monoid has 15 elements. Hence the conceptual block monoid has \(15+15^2+1=241\) elements.

The outer zero language has a five-state syntactic DFA, with initial state \(3\), accepting state \(4\), and transformations

\[
\begin{aligned}
a&=(0,2,2,3,4),& b&=(0,1,0,3,4),\\
c&=(0,1,1,3,4),& d&=(1,3,3,3,4),\\
\#&=(4,4,4,0,4).
\end{aligned}
\]

Its transition monoid has 31 elements and is aperiodic. The exhibited nonzero idempotent and zero become

\[
e'=(4,4,4,3,4),\qquad 0'=(4,4,4,4,4).
\]

This is a quotient of (9). Exact quotient naturality of the full-middle construction transfers the support bound \(F\subseteq\{s,0'\}\) and the first-round record \((e',\{e',0'\})\). The same persistent-ideal argument gives the unanchored-flow counterexample on this smaller monoid. The quotient argument uses the usual lift of lower-pair witnesses along an epimorphism, followed by normalization (28); the full middle support absorbs the normalization sandwiches.

The two finite transformation-monoid counts and aperiodicity were checked by direct generation. They are supplementary checks; the conceptual proof does not depend on the numerical sizes.

## Appendix B. The alternative contextual-order certificate

For the original tagged flow, let \(P\) be its transition monoid with a fresh identity, let \(F(t)\) be the nominal root second support, and let \(R_t\) be the exact tagged evaluations in the fiber of \(t\). Set \(F(1)=\{1_M\}\). Define

\[
t\preceq u
\iff
\forall\ell,r\in P:\quad F(\ell ur)\subseteq F(\ell tr),
\tag{34}
\]

and enlarge a diagonal-transition support to

\[
\overline\rho(n)=\bigcup_{n\preceq u}\operatorname{pr}_2R_u.
\tag{35}
\]

The preorder is stable under multiplication. Formula (35) contains the old support and lies inside \(F(n)\); concatenation proves support multiplication. Hence it satisfies (2).

If the finite ordered quotient \(\Theta=P/{\equiv_\preceq}\) belongs to \(\operatorname{Pol}(\mathbf V)\), polynomial insertion gives \(n\preceq nmn\) for every idempotent lower pair \((n,m)\). If the two boundary values are witnessed in fibers \(u,v\) above \(n\), their product with \(\eta_N(m)\) lies in the fiber \(umv\), and

\[
n\preceq nmn\preceq umv.
\]

This proves (3). Equivalently, it suffices that all regular support-absence languages

\[
\{w:f\notin F(\tau(w))\}
\]

belong to \(\operatorname{Pol}(\mathbf V)\). This is a finite certificate; no uniform proof of that membership is available here.

For the block example, the certificate can be proved completely. A diagonal block input blows up to its full support from (19). An off-diagonal input forces zero-only support by Section 4. Thus for every tagged word

\[
F(\tau(w))=\rho_*\bigl(\operatorname{pr}_2\operatorname{ev}_G(w)\bigr).
\]

Since \(\rho_*\) is injective and multiplicative, (34) reduces to reverse inclusion of these root supports. The quotient \(\Theta\) is exactly \(M\) ordered by the strict relations \(b<0\) for block elements \(b\), with all other distinct elements incomparable. The idempotent-pair cases (21)–(22) prove \(e\le eme\), so the polynomial-closure criterion gives \(\Theta\in P_4\). Consequently (35) recovers the simple expansion (19) throughout the example.

This establishes that the order repair works here. The source-containing flow of Section 6 reaches the same result with fewer objects, which is why it is the preferred next candidate.

## References and verification

- `main.tex`: polynomial insertion, ordinary variety pairs, Green relations, and the valid stable-expansion completeness argument. No disputed stabilization claim is used.
- The preceding continuation, `finite-expansion-continuation.md`: full-middle soundness, exact quotient naturality, and the canonical absorbing-extension algebra. Its particular exact tagged-fiber stability candidate is corrected by the counterexample above.
- Karsten Henckell and Samuel Herman, [*Product Expansions Redux*](https://arxiv.org/pdf/2110.11513), Sections 6–7: the finite local product-flow formulas. The extension to support-valued input records is justified in Section 6 of this note; no general lower-pair stability theorem is attributed to that paper.

The fourth-level counterexample, the direct stable cover, the source-containing reduction, and the finite-flow extension received independent mathematical checks. Those checks establish the stated results, not the unproved general stability of (30).

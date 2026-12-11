# Finite second-level observations through the fifth level

This technical companion extends the finite-target calculation. Throughout,
\(P_j=\Sigma_j[<]\) is the pure-order hierarchy. The positive result
below is a fifth-level extension of the finite-target argument. It
uses the semantic relative-completion theorem and the common-source local
insertion calculation, but **does not invoke effective Lemma 4**.

The input describing an incoming third-level target is a bounded finite
array of second-level source observations. No procedure is passed as an
input. Explicit numerical recurrences bound the array required before the
calculation starts.

The result does not establish the analogous sixth-level statement. It also
does not restore invariance of actual third-level lower cones. Two
obstructions explaining these qualifications appear at the end.

## 1. Notation and the finite array

Use the notation and target hypotheses of
`proof-search/sigma4-finite-target-proof.md`. In particular, every target is a
closed, weakened, multiplicative word-record relation admitting cuts,
contains its unit, and has prescribed source images under one finite
morphism

\[
\mu:K\longrightarrow M
\]

which records content and isolates the literals. Empty rows can be removed.
Write \(A_{j,R}\) for attachment of \(P_j\) upper requirements.

For a finite tuple \(\mathbf T=(T_1,\ldots,T_k)\) of occupied target
tables, put

\[
|\mathbf T|=\sum_i |T_i|,
\qquad
A_{2,\mathbf T}=A_{2,T_1}\cdots A_{2,T_k}.
\]

The choice of a realizing target for each \(T_i\) is immaterial by
second-level target invariance. The requirements have independent upper
witnesses but one common source. The decoration monoid has at most
\(2^{|\mathbf T|}\) elements in these coordinates.

For an actual target \(R\), its **second-level source observations through
size \(b\)** are the finite array

\[
\mathcal O_b(R)=
\left(
\operatorname{pr}A_{2,\mathbf T}(R)
\right)_{|\mathbf T|\le b}.
\tag{1}
\]

The index set is finite: enumerate finite ordered monoids on the canonical labelled sets \([d]\)
of size at most \(b\), their maps to \(M\), and tuples of total size at
most \(b\). The empty tuple records \(\operatorname{pr}R\).

Some formal ordered tables have no realizing target over \(K\). Store a
well-typed finite subset at every formal index, with arbitrary values at
unrealizable indices. Filling an array may run the construction on such
indices; no semantic claim is made for those branches. For a realizable
input, all queries that determine its answer concern actual constructed
relations, and induction supplies the exact entries at those indices.
Thus arbitrary entries elsewhere do not affect correctness. All loops and
bounds are finite on formal inputs; a malformed intermediate table may be
assigned a fixed default value. No test of realizability or procedure for
answering later questions is part of the input.

The second-level content saturation extends componentwise to the finite
tuple \(\mathbf T\). Its idempotent choice is made in the entire decorated
record, so all components retain the same powered source. This is the
only extension of the second-level theorem needed below.

## 2. A finite-array lemma for third-level closed generation

Let \(B\) be a closed weakened generator relation admitting cuts and
containing its unit, on a record monoid \(L_B\) of size \(c\). Its records
prescribe the \(\mu\)-images of their sources. Let \(R\) be a target on a monoid of
size \(r\), and let \(\mathbf T\) be a tuple of second-level target tables
of total size \(q\). Suppose the finite table

\[
N_0=
\operatorname{pr}
\left\langle A_{2,\mathbf T}A_{3,R}(B)\right\rangle
\tag{2}
\]

is known.

**Lemma 1.** The table

\[
\operatorname{pr}A_{2,\mathbf T}A_{3,R}(\langle B\rangle)
\tag{3}
\]

is computable from \(N_0\), the finite tables \(\mathbf T\), and the finite
array \(\mathcal O_g(R)\), where

\[
g=c\,2^{r+q}.
\tag{4}
\]

**Proof.** Form the plain relative \(P_3\) stages \(E_v\), with source
generators \(B\) and top target \(R\). Their record monoid is
\(L_B\times\mathcal D(R)\), so \(c2^r\) is a valid round bound.

The initial stage is
\(E_0=\langle A_{3,R}(B)\rangle\).
Apply the relative second-level content saturation to (2). This gives
exactly

\[
\operatorname{pr}A_{2,\mathbf T}(E_0).
\]

Suppose \(S_v=\operatorname{pr}A_{2,\mathbf T}(E_v)\) is known. This is
the occupied table of an actual admissible target and has size at most
\(g\). At each idempotent full decorated record \(\lambda=(t,D)\), the
local insertion calculation requires

\[
z\in R_s,
\qquad z\le_{P_2}h,
\qquad h\in A_{2,\mathbf T}(E_v)_\lambda.
\tag{5}
\]

This is exactly a lookup in the \(S_v\)-entry of
\(\mathcal O_g(R)\):

\[
(s,\downarrow_{S_v}\lambda)
\in\operatorname{pr}A_{2,S_v}(R).
\]

The common-source insertion calculation gives the exact finite monoid
closure of the decorated generators for the next stage. Relative
second-level content saturation then gives
\(\operatorname{pr}A_{2,\mathbf T}(E_{v+1})\).

At the bounded last stage, relative \(P_3\) completeness preserves
\(\operatorname{Bool}(P_2)\)-theory and the old source record. Hence the
replacement source retains every incoming \(P_2\) upper witness.
Soundness and this completeness statement identify the final table with
(3). All target-source lookups used in the calculation occur in the
single finite array (1), with bound (4). \(\square\)

This lemma is stronger than merely computing third-level profiles of all
words: the generator relation \(B\) can be a padded next-stage generator
relation, and (2) already binds all requirements to its actual source.

### A useful immediate corollary

For a target \(R\) on \(L\), the simultaneous third-level records of full
\(\mu\)-preimages into \(R\) are determined and computed by a finite array of
second-level source observations of \(R\). One can use

\[
b=|M|2^{|L|}
\]

and literal generators in Lemma 1, with no incoming second-level tuple.
Equivalently, only the tables of possible occupied submonoids of
\(M\times\mathcal D(L)\) are needed as second-level observation targets.
This concerns fixed finite source images, not actual lower-cone equality.

## 3. Two plain families of semantic stages

Let \(Q_n\) be the original plain \(P_5\) completion stages with top
target \(U\), the full \(\mu\)-preimage relation. Their record monoid is

\[
N_5=M\times2^M,
\qquad a=|N_5|.
\tag{6}
\]

For every \(n\), let \(C_{n,m}\) be the plain relative \(P_4\) stages
with literal source generators and top target \(Q_n\). Their record
monoid is

\[
N_C=M\times\mathcal D(N_5),
\qquad c=|N_C|.
\tag{7}
\]

The bounds \(a\) and \(c\) are fixed before any incoming observation is
chosen. In particular, the semantic relations \(C_{n,m}\) do not contain
an incoming third-level target in their definition.

For an incoming third-level target \(R\) and an incoming second-level
tuple \(\mathbf T\), define the finite tables

\[
\begin{aligned}
E_n(R,\mathbf T)
&=\operatorname{pr}A_{3,R}A_{2,\mathbf T}(Q_n),\\
F_{n,m}(R,\mathbf T)
&=\operatorname{pr}A_{3,R}A_{2,\mathbf T}(C_{n,m}).
\end{aligned}
\tag{8}
\]

The arguments \(R\) in this notation denote actual relations in the
semantic definitions. The effective input consists only of finite arrays
\(\mathcal O_b(R)\), with bounds stated in Section 5.

## 4. The finite recurrences and their exactness

### 4.1 Initialization

Both \(Q_0\) and \(C_{n,0}\) are closed generations of explicit literal
records. At a literal, each \(P_j\) comparison with \(j\ge2\) has that
same literal as its only upper word. Thus all incoming literal profiles
are read from the occupied target tables and prescribed source images.

The maximal literal record in \(C_{n,0}\) is

\[
\bigl(\mu(\ell),\downarrow d_{\mu(\ell)}\bigr),
\qquad d_s=(s,\{s\})\in N_5.
\]

Soundness and diagonal inclusion show that this is independent of \(n\).
Finite multiplication of decorated literal records gives (2), and Lemma
1 computes both initial tables in (8).

### 4.2 The auxiliary fourth-level step

Assume \(E_n\) is already computable from finite arrays. Compute
\(F_{n,m}\) by induction on \(m\).

For the next \(P_4\) insertion, let
\(\lambda=(t,H,D)\) be an occupied idempotent full record in
\(F_{n,m}(R,\mathbf T)\). Here \(t\) is the plain \(C\)-record, \(H\)
the incoming \(P_3\) downset, and \(D\) the incoming \(P_2\) tuple.
The reverse query is

\[
z\in(Q_n)_s,
\qquad z\le_{P_3}h,
\qquad h\in(C_{n,m})_t,
\qquad H\subseteq D_{3,R}(h),
\qquad D\subseteq D_{2,\mathbf T}(h).
\tag{9}
\]

Since \(P_3\) contains \(\operatorname{Bool}(P_2)\), the last condition
can move exactly from \(h\) to \(z\). The third-level condition stays
on \(h\). Define the actual returning target

\[
S=A_{3,R}(C_{n,m}).
\tag{10}
\]

Then (9) is precisely the finite lookup

\[
\bigl(s,\downarrow(t,H),D\bigr)
\in E_n(S,\mathbf T).
\tag{11}
\]

Crucially, \(S\) does not include the incoming second-level tuple.
Its record monoid has size at most

\[
s(r)=c2^r,
\qquad r=|R|.
\tag{12}
\]

Every entry needed for a finite array of \(S\) is an earlier auxiliary
table:

\[
\operatorname{pr}A_{2,\mathbf J}(S)
=F_{n,m}(R,\mathbf J).
\tag{13}
\]

Thus one first constructs a sufficiently large but finite array for
\(S\), using the induction hypothesis at the strictly smaller inner
round \(m\), and then performs (11).

The common-source normalization applies to all incoming coordinates. For
completeness, from successful witnesses in (9) use
\(x=h^\omega\), \(p=h^{\omega-1}\), and \(y=pzx\). Idempotence retains
the full record \(\lambda\), and the dual insertion calculation gives
\(x\le_{P_4}y\). Sandwiching the middle by the old top-target upper
witnesses and multiplying the resulting genuine Boolean-lower insertions
at the same \(x\) realizes the proposed enlarged record while retaining
both incoming coordinate types. Conversely an actual insertion passes
the reverse query with its full idempotent incoming profile. Padding and
cut transfer treat products of generators. Consequently the old table and
the successful labels give exactly the table (2) for the next padded
generator relation.

Apply Lemma 1, with source-record monoid \(N_C\), to pass from those
generators to their closed generation. This computes
\(F_{n,m+1}(R,\mathbf T)\).

### 4.3 The outer fifth-level step

To compute \(E_{n+1}(R,\mathbf T)\), use the already computed
\(E_n(R,\mathbf T)\) and the bounded final auxiliary table
\(F_{n,c}(R,\mathbf T)\).

The reverse query for a \(P_5\) insertion is

\[
\mu(z)=s,
\qquad z\le_{P_4}h,
\qquad h\in(Q_n)_t,
\qquad H\subseteq D_{3,R}(h),
\qquad D\subseteq D_{2,\mathbf T}(h).
\tag{14}
\]

Because \(P_4\) contains \(\operatorname{Bool}(P_3)\), both incoming
requirements move exactly from \(h\) to \(z\). Relative \(P_4\)
completeness preserves \(\operatorname{Bool}(P_3)\)-theory and the finite
source image. Hence (14) is exactly the lookup

\[
\bigl((s,\downarrow t),H,D\bigr)
\in F_{n,c}(R,\mathbf T).
\tag{15}
\]

The common-source insertion calculation gives the decorated generator
table (2), now with source-record monoid \(N_5\). Apply Lemma 1 once more
to obtain \(E_{n+1}(R,\mathbf T)\).

This uses the semantic source-replacement statement, not an assertion
that the final auxiliary stage carries its maximal profile at the
original source.

## 5. Explicit bounds on the finite arrays

The preceding proof could be expressed as a procedure accepting arbitrary
second-level questions. That is unnecessary: the following numerical
recurrences give the entire finite input in advance.

Set

\[
g_x(r,q)=x2^{r+q},
\qquad s(r)=c2^r.
\]

Define monotone integer functions \(B_E\) and \(B_F\) recursively:

\[
\begin{aligned}
B_E(0,r,q)&=g_a(r,q),\\
B_F(n,0,r,q)&=g_c(r,q),\\
u(n,r,q)&=\max\{q,B_E(n,s(r),q)\},\\
B_F(n,m+1,r,q)
&=\max\{g_c(r,q),B_F(n,m,r,u(n,r,q))\},\\
B_E(n+1,r,q)
&=\max\{g_a(r,q),B_E(n,r,q),B_F(n,c,r,q)\}.
\end{aligned}
\tag{16}
\]

Define \(B_E\) at outer round \(n\) before defining the associated
\(B_F(n,m,\cdot,\cdot)\) by induction on \(m\). Then define
\(B_E(n+1,\cdot,\cdot)\). Thus (16) is a genuinely well-founded
numerical recursion even when record sizes grow. Its monotonicity in
\(r,q\) follows by induction.

**Theorem 2 — Fifth-level finite-array computation.** For every admissible
target \(R\) with at most \(r\) occupied records and every incoming
second-level tuple \(\mathbf T\) of total size at most \(q\):

* \(E_n(R,\mathbf T)\) is computable from
  \(\mathcal O_{B_E(n,r,q)}(R)\) and the finite tables \(\mathbf T\);
* \(F_{n,m}(R,\mathbf T)\) is computable from
  \(\mathcal O_{B_F(n,m,r,q)}(R)\) and those finite tables.

The computation accepts finite arrays and returns finite tables.

**Proof of the bound.** Initialization and every invocation of Lemma 1
require respectively \(g_a(r,q)\) or \(g_c(r,q)\), as included in (16).
At the auxiliary step, the returning target (10) has at most \(s(r)\)
records. Its use by \(E_n\) requires its second-level array only through
\(B_E(n,s(r),q)\). To build that array by (13), enumerate the finite list
of tuples \(\mathbf J\) with total size at most \(u(n,r,q)\), and apply
the earlier auxiliary computation at round \(m\) to every one of them.
The original target \(R\) is therefore observed only through
\(B_F(n,m,r,u(n,r,q))\). This gives exactly the fourth line of (16).
The outer step uses the tables listed in its final line. The exactness
proof is Section 4. \(\square\)

### Extracting ordinary fifth-level records

Take \(R=U\), the full \(\mu\)-preimage relation, and take the empty
second-level tuple. The one finite array

\[
\mathcal O_{B_E(a,|M|,0)}(U)
\tag{17}
\]

is filled by the second-level content saturation from literal source
generators. Its entries are exact at every realizable index, as required;
values at unrealizable indices have no semantic obligation. Run Theorem 2.
Forget the incoming third-level coordinate in
\(E_a(U,())\), or read it at its empty demand. This gives
\(\operatorname{pr}Q_a\), and semantic completeness identifies it with
all true simultaneous \(P_5\)-records for \(\mu\).

This is an explicit finite-data fifth-level computation. Its target
description is larger than a plain occupied table, but it is a finite
array with an a priori numeric bound. No construction history of a
returning target is supplied to its consumer: the earlier auxiliary
stage is used only to construct that finite array, which is then passed
as data.

## 6. What this proves, and its cost for the proof structure

The new mathematical input is Lemma 1: third-level closed generation can
consume a fixed finite second-level array. The additional work at level
five is the same-source transport in (9) and the bounded production of a
returning target array through (13). The hypotheses contain finite observation tables, and (16) bounds the input before the calculation begins. The semantic completion theorem remains a dependency.

There is nevertheless a real presentation cost. An incoming third-level
target needs a finite collection of source observations, rather than one
occupied table. The fifth-level proof still has the outer and auxiliary
plain stages, and the numerical bounds are very large. The result should
not be described as recovering the old single-expansion proof or as
settling the all-level clean encapsulation problem.

At level six the analogous incoming fourth-level target would need a
finite description of its third-level source observations against
returning third-level targets. Such targets are not classified by their
occupied tables. The present theorem describes their behavior against
the particular generated source families \(Q_n\) and \(C_{n,m}\), with
source-dependent bounds. That may support a further bounded-array
construction, but a sixth-level invariant and closure proof are still
needed. Simply replacing all occurrences of “2” by “3” in (1) would be
unjustified.

## 7. Two rigorous obstructions to overly strong formulations

### 7.1 No finite source-observation catalogue determines actual P3 cones

Fix any finite family of actual admissible observation targets
\(V_1,\ldots,V_k\), at levels \(j_i\ge2\), and any finite source
morphism \(\mu\). Put

\[
H_n=(ab^n)^\omega\qquad(n\ge1).
\]

The tuple

\[
\left(\mu(H_n),D_{j_1,V_1}(H_n),\ldots,
                 D_{j_k,V_k}(H_n)\right)
\]

has finitely many values. Choose distinct \(n,m\) giving the same tuple.
For \(E=H_n,H_m\), use the principal-ideal target

\[
R^E_{(s,0)}=\mu^{-1}(s),
\qquad
R^E_{(s,1)}=\mu^{-1}(s)\cap KEK.
\tag{18}
\]

As in the appendix of the fourth-level note, these are admissible targets
with identical occupied tables. Every observation of a marker-one word
\(uH_nv\) is reproduced by \(uH_mv\): its finite source image agrees,
and multiplicativity gives

\[
D_{j_i,V_i}(uH_nv)
=D_{j_i,V_i}(u)D_{j_i,V_i}(H_n)D_{j_i,V_i}(v)
=D_{j_i,V_i}(uH_mv).
\]

The converse replacement is identical. Thus all the corresponding
individual **and simultaneous** source-observation tables agree.

Their actual third-level lower cones still differ. The finite factor
\(ab^na\) occurs in \(H_n\) and every word of \(KH_nK\), while \(H_m\)
avoids it. Avoidance is a \(\operatorname{co}P_2\subseteq P_3\) test.
Consequently \(H_m\) lies in the cone of its own marker-one row and not
in the corresponding cone for \(R^{H_n}\).

In particular, even a finite catalogue of *all* second-level observation
tables with a prescribed size bound cannot determine actual third-level
cones on the universal class of admissible targets. This does not
contradict Lemma 1 or Theorem 2: they retain a fixed source construction
and compute its finite projection, rather than asserting equality of
cones as subsets of \(K\).

### 7.2 A size-bounded catalogue cannot be unrankedly closed under decoration

Already on the empty alphabet, let every row of a finite target table
\(T\) contain \(\varepsilon\). All target axioms hold. Decorate the
one-record relation \(\{\varepsilon\}\) by second-level requirements into
\(T\). Every downset is supported at \(\varepsilon\), so its entire
occupied table is \(\mathcal D(T)\).

Starting at the one-element table and repeating gives

\[
T,\quad\mathcal D(T),\quad\mathcal D^2(T),\quad\ldots.
\]

Starting with a chain, the next table is a chain with one more element.
Thus all these tables are generated admissible targets, but their sizes
are unbounded. A finite monoid-size catalogue cannot be literally closed
under arbitrary returning decorations without a decreasing rank.

The positive construction above supplies such a rank: each enlargement
is paid for by an earlier outer or auxiliary round. Formula (16) states
the resulting finite bound rather than assuming an impossible fixed
size bound closed under all decorations.


## Assessment for the main write-up

The bound in (16) is a substantive finite-observation result. It does not,
however, give the single finite-expansion narrative sought for the general
proof. The construction retains four completion levels: the outer fifth
level, an auxiliary fourth level, relative third-level closed generation,
and the second-level content saturation. The finite array tabulates a
family of comparisons rather than eliminating those comparisons.

I would retain this as a technical companion and use Lemma 1 when its
finite bound is independently useful. I would not introduce the arrays
and numerical bounds into the main proof merely to replace procedure-valued
notation. Taking the old manuscript as 10/10, this specialized argument is
about 7/10 in cleanliness. It extends the finite-data computation further
than the fourth-level note, but is less clean than that note. The overall
assessment of the all-level proposal remains 7/10.


### Audit of the added concepts

| Concept | Why it is retained in this technical proof |
|---|---|
| A finite tuple of second-level targets | Records the simultaneous extra demands generated when computing a returning target. Each tuple is finite, and its total size controls the number of records. |
| The bounded observation array | Is the finite input promised by the theorem. Its entries describe actual source behavior; an occupied source table alone is insufficient for the present recurrence. |
| The two plain stage families | Separate fifth-level completion from the fourth-level comparison it calls. Their meanings are independent of incoming observations. |
| The two observed table families | Keep the third-level and second-level requirements at one actual source throughout those two constructions. |
| The numerical bounds | Establish that the required finite array can be supplied in advance. Without them, the statement would revert to accepting a procedure for future questions. |
| The returning decorated target | Retains the third-level requirement on the upper word where it belongs. Lower second-level demands move to the source and are excluded from this target. |

These objects are needed for this particular finite-data theorem. That does not make them desirable organizing concepts for the general proof. No new expression language or abstract class of calculi is introduced.

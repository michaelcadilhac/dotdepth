# Why stability needs the lifted comparison

This research companion records the positive regular-boundary lemma and the obstructions encountered while trying to extend it. It uses the all-record, source-containing product flow defined in the fourth-level expansion note, and the canonical blowup defined in the finite-expansion continuation. Those construction definitions are background for this companion. The explicit counterexamples below concern the actual terminal fourth-level tables.

The central distinction is between a lower pair in the record or expansion monoid and a lower pair between its source images. The former suffices for the proved transport lemma. The latter can lose information that the sandwich needs.

Let \(R\) be the terminal source-containing record monoid, with
its own Green relations and canonical blowup \(\beta_R\). Its
fixed idempotents satisfy full-middle terminal stability:
\[
a^2=a=\beta_R(a),\quad (a,b)\text{ a }\mathbf V\text{-pair}
\quad\Longrightarrow\quad
\rho(a)\rho(b)\rho(a)\subseteq\rho(a).
\tag{1}
\]
The finite flow supplies a cover \(N\to M\) with exact union
supports, satisfying (C1). General (C2) remains open.

## 1. A proved Green-relation lemma

**Lemma 1.** Suppose \(r\in R\) is regular and fixed by
\(\beta_R\). If \(h\in R\) satisfies
\[
(r,rhr)\text{ is an ordinary }\mathbf V\text{-pair of }R,
\tag{2}
\]
then
\[
\rho(r)\rho(h)\rho(r)\subseteq\rho(r).
\tag{3}
\]

**Proof.** Choose a reflexive inverse \(r'\in R\), and put
\[
a=rr',\qquad F=\rho(r),\quad G=\rho(r'),\quad H=\rho(h).
\]
Then \(a\) is an idempotent in the same regular
\(\mathcal J\)-class as \(r\), hence is fixed by \(\beta_R\).
The inverse identities give
\[
FGF=F,\qquad GFG=G.
\tag{4}
\]
Right multiplication of (2) by \(r'\) gives the ordinary lower
pair
\[
(a,rhrr').
\]
Apply (1). Its support conclusion reduces to
\[
(FG)(FHF G)(FG)=FHF G\subseteq FG.
\]
Multiplying this inclusion on the right by \(F\), and using
(4), gives \(FHF\subseteq F\). Both copies of the original
boundary support have been retained. ∎

The proof does not require \(r\) to be idempotent, or its inverse
to lie in the same transition fiber. It does require the particular
ordinary lower pair (2); support inclusion does not establish that
pair.

## 2. A case where the comparison follows from the source monoid

For \(s\in M\), write \(D_s=(s,\{s\})\). The diagonal map
\(D:M\to R\) is a monoid morphism.

**Corollary 2.** Let \(r=(e,F)\in R\) be regular and fixed by
\(\beta_R\), and suppose
\[
e^2=e,
\qquad FeF=F.
\tag{5}
\]
For every ordinary \(\mathbf V\)-pair \((e,m)\) in \(M\),
\[
F\{m\}F\subseteq F.
\tag{6}
\]

**Proof.** Apply the diagonal morphism to obtain the pair
\((D_e,D_m)\) in \(R\), then multiply both witnesses on the
left and right by the constant record \(r\). Condition (5) says
exactly that \(rD_er=r\). Hence
\[
(r,rD_mr)
\]
is an ordinary lower pair of \(R\). Lemma 1 with \(h=D_m\)
proves (6). ∎

For an idempotent transition \(n\), put
\[
e=\eta_N(n),\qquad F=\rho_N(n).
\]
Conditions (C1) already imply \(e\in F\) and \(F^2\subseteq F\).
Consequently, if \(FeF=F\), then \(F^2=F\). Thus in this case
the record \((e,F)\) is automatically idempotent. If it is also
fixed by \(\beta_R\), Corollary 2 proves (C2): the morphism
\(\eta_N\) sends every lower pair \((n,m)\) to the corresponding
lower pair in \(M\).

This establishes a genuine source-local case without transporting
comparisons through any component output alphabet. It does not
cover supports for which \(FeF\ne F\).

## 3. Why an idempotent boundary record cannot be assumed

The proof in Appendix A gives
an actual fourth-level example in the symmetric inverse monoid
\(I_2\). For a specified permitted product-flow ordering and a
four-letter word over the terminal source-containing records, its
transition \(n\) is idempotent and
\[
\rho_N(n)=\{0,e_{21}\}.
\tag{7}
\]
The nominal root record is the same record
\[
r=(0,\{0,e_{21}\}).
\]
It is regular and fixed by \(\beta_R\), but
\[
r^2=(0,\{0\})\ne r.
\]
Its reflexive inverse \((0,\{0,e_{12}\})\) cannot lie in the
same transition fiber, because every evaluation in that fiber has
support contained in (7). Nor can an idempotent record in that
fiber contain \(e_{21}\). The transition identity follows on the full Cartesian component state space from the six-state image argument in Appendix A; it was also independently checked symbolically.

Thus the following proposed shortcuts fail even for the revised
flow and an actual terminal fourth-level table:

* an idempotent transition need not have an idempotent nominal
  record;
* its full support need not be realizable by an idempotent record
  in that transition fiber;
* a regular boundary record need not have an inverse in that
  same fiber.

This is not a failure of (C2). Here
\[
\{0,e_{21}\}\,M\,\{0,e_{21}\}\subseteq\{0,e_{21}\},
\]
so the support is stable for every middle value. It is, however,
nonlocal with respect to its source:
\[
\{0,e_{21}\}\{0\}\{0,e_{21}\}=\{0\}.
\]
The hypothesis (5) therefore cannot be imposed on all idempotent
transition fibers.

### The nominal-record sandwich also fails

The same actual example disproves the proposed recovery identity
\[
n\,\tau\bigl(v(I_0n)\bigr)\,n=n.
\tag{8}
\]
Write
\[
z_{ij}=(0,\{0,e_{ij}\}),\qquad z_0=(0,\{0\}),
\]
and take the certified four-letter word
\[
\begin{aligned}
p&=(e_{21},\{e_{11},e_{21},e_{22}\}),\\
d&=(e_{21},\{e_{12},e_{21}\}),\\
w&=p\,z_{21}\,z_{12}\,d,
\qquad n=\tau(w).
\]
Use the permitted core ordering in which the null class of \(d\)
precedes the null class of \(p\); those two classes are
incomparable. Appendix A proves \(\tau(w^2)=\tau(w)\).
More explicitly, every image state has upper tail \(d\), a
source-zero rectangle with a nonempty row set and column set
\(\{2\}\), and an optional occupied bottom-zero coordinate.
On repetition, \(dp\) blows up to the full rank-one ideal,
preserving the rectangle's row class; the next two letters restore
column set \(\{2\}\), and the last letter restores \(d\).
Thus every image state is fixed.

Starting from the empty state, \(p\) is first stored in its null
coordinate. The next input emits
\(pz_{21}=z_{21}\), which is stored in the lower regular
rectangle coordinate. Then \(z_{21}z_{12}=z_{22}\), and the last
letter stores \(d\) in the upper coordinate without lower output.
The state \(I_0w\) has upper tail \(d\), lower rectangle
coordinate \(z_{22}\), and no occupied bottom-zero coordinate.
Its nominal value is \(r=z_{21}\).

Now feed the nominal record \(r\) as a single input letter. It
is fixed by \(\beta_R\). The upper coordinate empties and emits
\[
dr=z_{11},
\]
which is also fixed. In the lower regular rectangle coordinate,
\[
z_{22}z_{11}=z_0.
\]
The reset retains \(z_{11}\) and emits
\(z_{22}E_{z_{11}}=z_0\). This last equality is independent of
the activator choice: every permitted \(E_{z_{11}}\) is
\(\mathcal R\)-equivalent to \(z_{11}\), so its matrix-unit
support has row set \(\{1\}\), annihilated on the left by
\(e_{22}\). Thus the bottom-zero coordinate becomes occupied
and remains so through the trailing \(w\).

Consequently
\[
v(I_0wrw)=z_0\ne z_{21}=v(I_0w),
\qquad n\tau(r)n\ne n.
\tag{9}
\]
Since \(n\) is idempotent, the same failure holds with
\(w^k\) on both sides, for every \(k\ge1\). Notably, the
nominal record was already realized in its exact fiber by \(w\).
Thus failure of (8) does not itself refute equality between the
fiber union and the nominal support; it rules out this particular
proof of that equality.

## 4. The source-local hypothesis cannot simply be removed

The eleven-element binary-grade case of the minimal graded expansion note rules out extending Corollary 2 to all fixed regular records. Its complete table and the relevant source pair are proved there. It is the grade-zero
\(I_2\), augmented by a second grade of its four matrix units,
with the two zero values identified. Write \(z\) for that shared
zero and \(f_0,f_1\) for the two grades of \(e_{11}\).

Its terminal fourth-level table is complete after one round. It
contains
\[
r=(z,\{z,f_0\}),
\qquad r^2=r=\beta_R(r).
\]
There is even an ordinary first-order-equivalent source pair
\((z,f_1)\), witnessed by inserting an odd or even power of the
grade-zero swap between two \(f_1\)'s. Nevertheless
\[
\{z,f_0\}\{f_1\}\{z,f_0\}
=\{z,f_1\}\not\subseteq\{z,f_0\}.
\tag{10}
\]
For completeness, its fixedness follows directly. If \(H\supseteq F=\{z,f_0\}\) and \(FH=HF=H\), left and right multiplication by \(f_0\) must fix every nonzero member of \(H\). Thus \(H\subseteq\{z,f_0,f_1\}\). The grade tests forbid a true support containing both \(f_0\) and \(f_1\), so \(H=F\). The record is already its greatest absorbing extension, although the source pair admits the escaping middle. Regularity, fixedness and even idempotence of the boundary
record therefore cannot replace its missing lower comparison.

This example also shows explicitly why the revised flow may still
work. The records supported entirely in the grade-one ideal form
a two-sided ideal of \(R\), and every two-sided ideal is preserved
by \(\beta_R\), since \(\beta_R(q)\le_{\mathcal J}q\).
Ideal persistence forces any word containing such an input to have
its final nominal support in that ideal. A transition carrying
\(\{z,f_0\}\) consequently has no such representative. Every
word with nonzero source \(f_1\), in contrast, must use a
grade-one-source input, whose whole support lies in that ideal.
The language avoiding these input letters belongs to
\(\operatorname{co}P_1\) and separates the transition fibers.
Thus the bad source pair cannot lift to the required lower pair
of the revised transition monoid.

## 5. What remains to be transported

Suppose an idempotent transition has its full support represented
by a \(\beta_R\)-fixed regular record \(r\). This regularity and
fixedness have not been proved for the general flow. If a lower
pair \((n,m)\) could be transported to
\[
(r,rhr)\quad\text{in }R,
\qquad \eta_N(m)\in\rho(h),
\tag{11}
\]
Lemma 1 would immediately prove the desired inclusion (C2).

The requirement in (11) is an ordinary finite-monoid comparison,
not support inclusion. Exact quotient naturality does not provide
a lift with a prescribed boundary record. The raw component output
transducers also need not preserve the lower comparison, as the
swap-and-constants example already shows. The new result is the
algebraic reduction in Lemma 1 and its completed source-local case.
The two counterexamples show why neither idempotent amalgamation
nor source-only comparison can remove the remaining task. The
comparison transport in (11) for nonlocal boundaries is still
unproved.

## Appendix A. The complete idempotent-transition certificate

### A.1. The monoid and its complete fourth-level table

Use left-to-right composition. Let
\[
M=I_2=\{1,c,e_{11},e_{12},e_{21},e_{22},0\},
\]
where \(c\) swaps 1 and 2 and \(e_{ij}\) is the partial map \(i\mapsto j\). Thus
\[
e_{ij}e_{kl}=\begin{cases}e_{il}&j=k,\\0&j\ne k.\end{cases}
\]
Put \(U=\{1,c\}\) and \(I=\{0,e_{11},e_{12},e_{21},e_{22}\}\).

The terminal source-containing record monoid is exactly
\[
R=\{(s,F):s\in F\subseteq U\}\;\cup\;
  \{(s,F):s\in F\subseteq I\}.
\tag{A1}
\]
It has 84 elements.

Here is a direct proof, rather than an assumption about an aperiodic-pointlike oracle. The group comparison \(c^\omega\equiv_{\rm FO}c^{\omega+1}\) gives the first-round record \((1,U)\), and multiplication gives \((c,U)\). The record
\[
(1,U)(e_{11},\{e_{11}\})(1,U)
\]
has source \(e_{11}\) and support all four matrix units. Squaring it gives \((e_{11},I)\). Diagonal unit multipliers give \((e_{ij},I)\) for all four matrix units; multiplying the \(e_{11}\)- and \(e_{22}\)-source full records gives \((0,I)\). Source-containing weakening proves that every record in (A1) occurs after the first insertion round and multiplication.

Conversely, over the canonical alphabet \(M\), a word evaluates to a unit exactly when all its letters belong to \(U\). Both this absence test and its complementary occurrence test belong to the first-order hierarchy well below \(P_4\). Every true simultaneous \(P_4\)-record therefore stays inside \(U\) or inside \(I\). Soundness bounds the terminal table by (A1), proving equality and first-round termination. The same argument bounds all true records, so (A1) is also the full true table.

### A.2. The needed core classes and the legal order

For nonempty \(A,B\subseteq\{1,2\}\), write
\[
Z_{A,B}=\{0\}\cup\{e_{ij}:i\in A,\ j\in B\},
\qquad z_{A,B}=(0,Z_{A,B}).
\]
These nine records form one regular core class \(J_0\), with multiplication
\[
z_{A,B}z_{C,D}=
\begin{cases}
z_{A,D},&B\cap C\ne\varnothing,\\
z_0,&B\cap C=\varnothing,
\end{cases}
\qquad z_0=(0,\{0\}).
\tag{A2}
\]
Their \(\mathcal R\)-classes are determined by \(A\), and their \(\mathcal L\)-classes by \(B\). They are fixed by the canonical blowup. For example, the idempotent \(z_{A,A}\) admits no strict absorbing enlargement: the equations \(z_{A,A}q=q=qz_{A,A}\) force every nonzero entry of \(q\) to lie in \(A\times A\).

The class \(J_0\) is below every record other than \(z_0\): if a support contains any nonzero element, multiplying it on both sides by \((0,I)\) gives \((0,I)\). Thus \(J_0\) is the penultimate core coordinate and the singleton class of \(z_0\) is last.

Set
\[
\begin{aligned}
a&=(e_{21},\{e_{11},e_{21},e_{22}\}),\\
b&=(0,\{0,e_{21}\})=z_{\{2\},\{1\}},\\
c_0&=(0,\{0,e_{12}\})=z_{\{1\},\{2\}},\\
d&=(e_{21},\{e_{12},e_{21}\}).
\end{aligned}
\tag{A3}
\]
The symbol \(c_0\) denotes a record and is distinct from the unit \(c\).

Both \(a\) and \(d\) are nonregular records and hence fixed by the blowup. Indeed, a reflexive inverse would have source \(e_{12}\), so its support would contain \(e_{12}\); the product of either displayed support with this middle element and itself contains zero, which the original support does not.

Choose an allowed core order in which the class of \(d\) precedes that of \(a\). This is possible: these classes are incomparable. To see this, a product of nonempty supports containing both input rows and both output columns can avoid zero only if both outside supports consist of units. Unit multiplication permutes the matrix units. A union of images of the three-element support of \(a\) cannot be the two-element support of \(d\); a union of images of the two-element permutation support of \(d\) has size two or four, never three. Neither record lies below the other in the \(\mathcal J\)-preorder.

No special activator choice is needed in the proof below.

The one nontrivial internal blowup used below is
\[
\beta(da)=(0,I).
\tag{A4}
\]
For an explicit check, \(da=(0,P)\), where
\[
P=\{0,e_{11},e_{12},e_{21}\}.
\]
A reflexive inverse is \((0,P')\), with
\(P'=\{0,e_{12},e_{21},e_{22}\}\). Their product has support
\(E=\{0,e_{11},e_{12},e_{22}\}\). Since \(EI=IE=I\), its greatest absorbing extension is \((0,I)\). Finally \(IP=I\), proving (A4).

### A.3. A four-letter idempotent transition

Let
\[
w=a\,b\,c_0\,d,
\qquad n=\tau(w).
\tag{A5}
\]
Then \(n^2=n\), as transformations of the **entire Cartesian product of component states**, not merely on the orbit of the initial state.

To prove this, first describe the image of an arbitrary state under \(w\). When the input \(b\) is processed, every coordinate above \(J_0\) is emptied. Every successive nonidentity input has source zero and support either \(\{0\}\) or \(Z_{A,\{1\}}\) for some nonempty \(A\): multiplying an arbitrary support on the left of \(\{0,e_{21}\}\) can only produce zero and matrix units in column 1. Such records are already fixed by the blowup.

At the regular \(J_0\)-coordinate, the output state is either empty or some \(z_{A,\{1\}}\). If a same-class reset occurs, its raw output is \(z_0\): the reset means the old column set is disjoint from the incoming row set, and a left activator has that same incoming row set. The bottom coordinate may therefore be occupied by \(z_0\).

The next input \(c_0\) leaves the \(J_0\)-coordinate occupied by \(z_{A,\{2\}}\) for some nonempty \(A\). It causes no further reset; if that coordinate was empty, take \(A=\{1\}\). The last input \(d\) is stored by itself at its now-empty nonregular coordinate. Hence the image of \(w\) consists of at most the following six states:

- the \(d\)-coordinate stores the one-letter string \((d)\);
- the \(J_0\)-coordinate stores \(z_{A,\{2\}}\), with \(A=\{1\},\{2\},\{1,2\}\);
- the bottom coordinate is empty or stores \(z_0\);
- all other coordinates are empty.

Every one of these six states is fixed by \(w\). On processing \(a\), its later core class empties the \(d\)-coordinate and emits \(da\). By (A4), the next incoming record is \((0,I)=z_{\{1,2\},\{1,2\}}\). At \(J_0\), multiplication changes
\[
z_{A,\{2\}}\longmapsto z_{A,\{1,2\}}
\]
without changing the \(\mathcal R\)-class or emitting an output. The inputs \(b,c_0\) then change the column set successively to \(\{1\}\) and \(\{2\}\). The bottom occupancy remains unchanged. The input \(d\) restores its own coordinate. This proves \(\tau(w)^2=\tau(w)\).

Starting from the empty initial state gives specifically \(A=\{2\}\) and an empty bottom coordinate. Its nominal root record is
\[
v(I\cdot n)=z_{\{2\},\{2\}}d
=(0,\{0,e_{21}\})=b.
\tag{A6}
\]
Ordinary record evaluation gives the same answer, since
\[
ab=b,\qquad bc_0=z_{\{2\},\{2\}},\qquad bc_0d=b.
\tag{A7}
\]
The word \(w\) thus realizes the entire nominal support in the exact transition fiber. The structural flow bound supplies the opposite inclusion, proving
\[
\boxed{\rho_N(n)=\{0,e_{21}\}.}
\tag{A8}
\]


## Scope and proof placement

The regular-boundary lemma is a valid local tool. The examples show that idempotent support replacement, a same-fiber inverse, source-only lower comparison, and nominal-record sandwich absorption cannot supply the missing general argument in the proposed ways. They do not refute C2 for the revised flow. In the seven-element example the exact support is stable for every middle element.

These results belong in the research record, not among the definitions of the complete proof. The cleaner positive result for the graded family is the direct minimal expansion, whose proof requires none of this component-state machinery. General fourth-level stability of the all-record product flow remains open.

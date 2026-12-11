# A minimal expansion that restores the grade of zero

## What this result contributes

A finite expansion can have a precise mathematical purpose: it can retain information that multiplication in the original monoid has erased. For the family below, that information is the product of the matrix entries' grades. A mismatched matrix product becomes zero and loses its grade; the expansion restores that grade at zero.

The construction is optimal and uniquely determined at the minimum size. It has exactly one zero state for each possible grade, and every stable expansion supported in the true simultaneous table must have at least that many. The result therefore identifies both sufficient and necessary information. The parameter is an arbitrary finite recognition monoid in the fourth positive level, so the proof uses its fourth-level polynomial insertion property.

This is a complete theorem for the stated family. The construction of such finite information for an arbitrary source monoid remains open in the present search. Its role here is to test what a meaningful expansion theorem should say.

## Conventions

We use the profinite comparisons and polynomial insertion principle of `main.tex`. A true simultaneous \(\mathbf W\)-record \((s,F)\) for a finite monoid \(M\) means that, on its canonical alphabet, there is one profinite word \(h\) such that
\[
\operatorname{ev}(h)=s,
\qquad
\forall f\in F\;\exists v_f\quad
h\le_{\mathbf W}v_f,
\qquad \operatorname{ev}(v_f)=f.
\]
We keep source-containing records, so \(s\in F\). Products and weakening that retains the source preserve true records.

A finite stable expansion consists of a surjective monoid morphism \(\eta:N\to M\) and supports \(\rho(n)\subseteq M\) satisfying
\[
\eta(n)\in\rho(n),\qquad
(\eta(n),\rho(n))\text{ belongs to the specified sound table},
\qquad
\rho(n)\rho(m)\subseteq\rho(nm).
\tag{C1}
\]
Its stability condition is
\[
n^2=n,\quad(n,m)\text{ an ordinary }\mathbf V\text{-pair in }N
\quad\Longrightarrow\quad
\rho(n)\{\eta(m)\}\rho(n)\subseteq\rho(n).
\tag{C2}
\]
These are finite relational expansions with the support conditions made explicit. In particular, C1 requires the identity to belong to its support.

The full-middle saturation starts with the diagonal records, closes under products and source-containing weakening, and repeats the rule
\[
a=(e,F),\quad a^2=a,\quad b=(t,G),\quad
(a,b)\text{ a }\mathbf V\text{-pair in the current record monoid}
\quad\Longrightarrow\quad
(e,F\cup FGF).
\tag{S}
\]
This rule is sound. To see the common-source issue explicitly, choose an actual witness for each current record letter and substitute these into profinite witnesses of the lower pair. Obtain \(h\le_{\mathbf V}z\), with \(h\) supporting \(F\) and \(z\) supporting \(G\). Normalize to
\[
H=h^\omega\le_{\mathbf V}h^{\omega-1}zh^\omega=Z.
\]
The idempotence of \((e,F)\) preserves \(F\) at \(H\) and at \(h^{\omega-1}\). Polynomial insertion gives \(H\le_{\mathbf W}HZH=Z\); products of the upper witnesses at the three factors of \(Z\) supply every member of \(FGF\). Thus \(H\) realizes the enlarged record. Products, limits and weakening complete the soundness induction.

## The theorem

Put \(\mathbf V=\operatorname{co}P_3\) and
\(\mathbf W=P_4=\operatorname{Pol}(\mathbf V)\). Let \(Q\) be
any finite monoid whose equality-ordered monoid belongs to
\(\mathbf W\), so every language recognized by \(Q\) belongs to
\(P_4\).

Let \(I_2\) be the symmetric inverse monoid on two points, with
unit group \(U=\{1,g\}\) and nonunit ideal
\[
B=\{0,e_{11},e_{12},e_{21},e_{22}\}.
\]
Define the submonoid
\[
N_Q=(U\times\{1_Q\})\;\cup\;(B\times Q)
\subseteq I_2\times Q.
\tag{1}
\]
Let \(M_Q\) be its quotient obtained by identifying all pairs
\((0,q)\) to one absorbing zero \(z\). Thus
\[
M_Q=\{1,g,z\}\sqcup
\{e_{ij}^q:i,j\in\{1,2\},\ q\in Q\},
\]
with multiplication
\[
e_{ij}^q e_{kl}^p=
\begin{cases}e_{il}^{qp},&j=k,\\z,&j\ne k,\end{cases}
\]
and units acting on the matrix indices without changing grade.
Write \(\eta:N_Q\twoheadrightarrow M_Q\) for the quotient map and
\[
I_q=\{z\}\cup\{e_{ij}^q:i,j\in\{1,2\}\}.
\]

The actual terminal source-containing table on \(M_Q\) is
\[
R=\{(s,F):s\in F\subseteq U\}
\;\cup\;
\bigcup_{q\in Q}\{(s,F):s\in F\subseteq I_q\}.
\tag{2}
\]
It is complete after one full-middle insertion round and its
multiplicative/weakening closure.

The following support assignment on the explicit finite cover
\(N_Q\) satisfies all of C1 and C2:
\[
\rho((u,1_Q))=U\quad(u\in U),
\qquad
\rho((x,q))=I_q\quad(x\in B).
\tag{3}
\]
In fact its supports multiply with equality:
\[
\rho(n)\rho(m)=\rho(nm).
\tag{4}
\]
The construction uses \(2+5|Q|\) cover elements over a source monoid
of size \(3+4|Q|\), and is cardinality-minimal among all stable
covers satisfying C1 and C2 with supports in the true table. Every
such cover needs at least \(|Q|\) distinct lifts of the source zero.
At this minimum size the expansion and its support map are unique up to isomorphism over \(M_Q\). Its only new information is the grade attached to a zero product.

## 1. Proof of the exact terminal table

First prove the upper bound on true records. On the canonical
alphabet \(M_Q\), define a morphism
\(\theta:M_Q^*\to Q\) by giving a matrix-unit letter
\(e_{ij}^q\) its grade \(q\), and giving unit letters and the
zero letter grade \(1_Q\). Every nonzero matrix-unit word has grade
exactly its \(\theta\)-value.

Suppose a true simultaneous \(P_4\)-record has common lower witness
\(h\). Every upper witness has the same \(\theta\)-value as
\(h\): the \(\theta\)-fiber containing \(h\) is a \(P_4\)-test.
Thus all nonzero matrix targets of the record have one grade, even
if its source is \(z\). The assigned value of the zero letter is
only part of this word test; zero is not being given an intrinsic
grade in \(M_Q\).

The occurrence and absence tests for nonunit letters distinguish
unit targets from nonunit targets. Therefore source containment
bounds every true record by one of the blocks in (2).

Write \(D_s=(s,\{s\})\) for a diagonal record. For the opposite inclusion, the group-power comparison in the
initial diagonal monoid is a \(\mathbf V\)-comparison. Insertion
at its unit yields \((1,U)\), and multiplication yields \((g,U)\).
For \(f_q=e_{11}^q\), the record
\[
(1,U)D_{f_q}(1,U)D_{f_{1_Q}}(1,U)
\tag{5}
\]
has source \(f_q\) and support \(I_q\). Indeed, the first three
factors produce all four grade-\(q\) matrix units; the next factor
introduces zero and retains a full column, and the final unit-group
support supplies both columns again. The grade remains \(q\).

Diagonal unit multipliers give full \(I_q\)-supports at each
nonzero grade-\(q\) source. Multiplying the full records at
\(e_{11}^q\) and \(e_{22}^{1_Q}\) gives \((z,I_q)\), since
\(I_qI_{1_Q}=I_q\). Weakening supplies every record in (2).
Soundness and the true-record upper bound prove exactness and
first-round termination.

## 2. Structural correctness of the direct cover

The set in (1) is a submonoid of the direct product: a product with
a nonunit first coordinate remains nonunit, so it retains whatever
grade the direct-product multiplication gives it. Its unit is
\((1,1_Q)\). The set \(\{0\}\times Q\) is an ideal, and
collapsing it gives exactly the stated quotient \(M_Q\). Hence
\(\eta\) is a surjective monoid morphism.

Each support in (3) contains its source image. Formula (2) shows
that its record belongs to the actual computed table. Finally
\[
UU=U,\qquad UI_q=I_qU=I_q,\qquad I_qI_p=I_{qp},
\]
which proves (4) in every product case, including zero coordinates.
These are all the requirements of C1.

The support of the identity is \(U\), which is permitted by C1:
it contains the identity and is a computed support. No singleton
identity requirement is part of the stated stable-cover theorem.

## 3. Lower-pair stability

Let \(n^2=n\), and suppose \((n,m)\) is an ordinary
\(\mathbf V\)-pair of \(N_Q\).

### Nonunit boundary

Write \(n=(x,q)\) with \(x\in B\). Idempotence gives
\(q^2=q\). The direct-product grade projection
\[
\pi:N_Q\to Q,
\qquad \pi(u,1_Q)=1_Q,\quad\pi(x,q)=q,
\]
is an ordinary monoid morphism. Thus \((q,p)\), with
\(p=\pi(m)\), is an ordinary \(\mathbf V\)-pair in \(Q\).
Since the equality-ordered \(Q\) belongs to
\(\operatorname{Pol}(\mathbf V)\), polynomial insertion gives
\[
qpq=q.
\tag{6}
\]
Here is a direct justification of (6). Choose profinite witnesses \(u\le_{\mathbf V}v\) of \((q,p)\), and put
\[
H=u^\omega,\qquad Z=u^{\omega-1}vu^\omega.
\]
Then \(H\le_{\mathbf V}Z\), \(H^2=H\), and \(HZH=Z\), so polynomial insertion gives \(H\le_{\mathbf W}Z\). Since every fiber recognized by the equality-ordered \(Q\) is a \(\mathbf W\)-language, this comparison forces their images to be equal. Those images are \(q\) and \(qpq\).

Now \(\rho(n)=I_q\). If the middle source is \(z\), then
\(I_q\{z\}I_q=\{z\}\subseteq I_q\). If it is a grade-\(p\)
matrix unit, multiplying it between two full grade-\(q\) blocks
produces zero and matrix units of grade \(qpq=q\). If the middle
source is a unit, then \(p=1_Q\), and units only change the inner
matrix indices; the same conclusion follows from \(q^2=q\).
Thus in all cases
\[
\rho(n)\{\eta(m)\}\rho(n)\subseteq\rho(n).
\tag{7}
\]

### Unit boundary

The only unit idempotent is \((1,1_Q)\). Its lower mate \(m\)
must also be a unit. Over the canonical alphabet \(N_Q\), the
language containing exactly the words with no nonunit letters lies
in \(\operatorname{co}P_1\subseteq\mathbf V\). Every word of unit
image belongs to it, and no word of nonunit image does. It therefore
separates every unit fiber from every nonunit fiber.

Consequently \(\eta(m)\in U\), and
\[
\rho(n)\{\eta(m)\}\rho(n)=U\eta(m)U=U.
\]
This proves C2 throughout \(N_Q\). ∎

## 4. The restored information is necessary: a sharp lower bound

Let \(\widetilde N\) be any finite stable cover of \(M_Q\) satisfying
C1 and C2, with support map \(\widetilde\rho\) taking its records
in the actual true table (2). Then
\[
\boxed{|\widetilde N|\ge 2+5|Q|.}
\tag{8}
\]
More specifically, the fiber over the source zero has at least one
element with support exactly \(I_q\), for each \(q\in Q\).

Choose \(t\in\widetilde N\) over the unit \(g\), and set
\(a=t^\omega\). Its source is \(1\). The canonical one-letter
power comparison gives the ordinary lower pair
\[
(a,t^{\omega+1}),
\]
because the two powers agree on all first-order tests. Their source
images are \(1,g\). Since \(1\in\widetilde\rho(a)\), C2 forces
\(g\in\widetilde\rho(a)\). The true-table bound at source \(1\)
therefore gives
\[
\widetilde\rho(a)=U.
\]
Set \(b=ata\). Its source is \(g\), and multiplicativity of
supports gives \(U\{g\}U\subseteq\widetilde\rho(b)\). The same
table bound gives \(\widetilde\rho(b)=U\).

Choose \(x\) over \(e_{11}^{1_Q}\) and, for every \(q\), choose
\(y_q\) over \(e_{11}^q\). Form
\[
h_q=a x b y_q a.
\tag{9}
\]
Its source is zero, because
\[
e_{11}^{1_Q}g e_{11}^q=z.
\]
Source containment and multiplication of supports give
\[
\widetilde\rho(h_q)
\supseteq U\{e_{11}^{1_Q}\}U\{e_{11}^q\}U
=I_q.
\tag{10}
\]
A true record cannot mix nonzero grades. Hence
\(\widetilde\rho(h_q)=I_q\), and all the elements \(h_q\) are
distinct. The zero fiber thus contains at least \(|Q|\) elements.
Every one of the \(2+4|Q|\) nonzero source elements needs a lift
as well, proving (8).

The direct cover \(N_Q\) has exactly this size. It introduces no
unnecessary split of a nonzero source and makes exactly the number
of zero lifts required by stability and the true table. This lower
bound uses only C1, C2, the group power comparison, and the explicit
table; it does not appeal to a general completeness theorem. ∎

### Uniqueness at the minimum size

Suppose equality holds in (8). Then each nonzero source has exactly one lift, while the zero lifts are exactly the elements \(h_q\) with support \(I_q\). The unique lift of \(1\) is the identity of \(\widetilde N\), so the preceding \(a\) equals that identity and its support is \(U\). The unique lift of \(g\) also has support \(U\).

Let \(x\) be the unique lift of \(e_{ij}^q\), and let \(y\) lift \(e_{jj}^{1_Q}\). The product \(a x a y a\) has the same source as \(x\), hence equals \(x\). Therefore
\[
\widetilde\rho(x)\supseteq
U\{e_{ij}^q\}U\{e_{jj}^{1_Q}\}U=I_q,
\]
and the true-table bound forces equality. Every nonunit lift thus has its full grade support.

Send each nonzero lift to its corresponding pair in \(N_Q\), and send \(h_q\) to \((0,q)\). This is a bijection over \(M_Q\). For nonunit factors, support multiplication gives
\(I_qI_p=I_{qp}\subseteq\widetilde\rho(xy)\), which forces the product's grade to be \(qp\), including when its source is zero. Unit factors preserve grades. Thus the bijection preserves multiplication and supports. It is the unique such isomorphism: nonzero lifts are unique, and each zero lift is identified by its support \(I_q\). ∎

## 5. Relation to the source-only counterexample

For \(Q=\{0,1\}_{\max}\), whose identity is \(0\), the source monoid has eleven elements. This grade monoid qualifies: it recognizes occurrence and absence tests, which belong to \(P_4\). Its zero admits the two incompatible supports \(I_0\) and \(I_1\).

The lost distinction can also be seen in a single sandwich. Put \(f_0=e_{11}^0\), \(f_1=e_{11}^1\), and \(F=\{z,f_0\}\). The record \((z,F)\) is true and idempotent. The profinite words
\[
f_1g^{\omega+1}f_1,
\qquad f_1g^\omega f_1
\]
agree on every first-order test and evaluate to \(z,f_1\), respectively. Hence \((z,f_1)\) is an ordinary \(\mathbf V\)-pair in the source monoid. Nevertheless
\[
F\{f_1\}F=\{z,f_1\}\not\subseteq F.
\]
The source zero alone cannot identify which grade belongs to the boundary support.

The direct cover has twelve elements. It splits that zero into the
two elements \((0,0)\) and \((0,1)\). Their supports are
\(I_0\) and \(I_1\), and the ordinary grade projection prevents
the mismatched lower comparison. Nothing else about the source
monoid is changed.

For general \(Q\), the same argument does more than retain a
binary flag. It retains arbitrary finite \(P_4\)-recognizable
grade information, and the lower comparison is used through the
precise consequence \(qpq=q\). This proves a stable relational-expansion theorem for an infinite family, with an explicit minimum-size construction.

It does not provide a corresponding finite profile monoid for an
arbitrary source monoid \(M\). Extending the theorem to all \(M\)
would require proving the existence and suitability of such finite
information; that remains a separate problem.


## 6. Concept audit and implications for the main proof

| Concept | Why it is present | Decision |
|---|---|---|
| The matrix monoid \(I_2\) | It supplies a concrete multiplication that can erase grade information at a zero product, together with the group ambiguity that generates full supports. | Keep as the family under study. |
| The grade monoid \(Q\) | Its fourth-level recognition property makes grades distinguishable by upper tests and gives \(qpq=q\) for lower pairs. | Keep; both the table and stability depend on it. |
| The blocks \(I_q\) | They are precisely the maximal nonunit supports in the true table. | Keep as notation for actual mathematical data. |
| The expanded monoid \(N_Q\) | It retains the erased grade, and its ordinary projection to \(Q\) transports lower pairs. | Keep; the lower bound proves that every grade must be retained over zero. |
| The support map \(\rho\) | It connects the expanded monoid to the computed simultaneous records. | Keep; exact multiplicativity and stability are the proof's two obligations. |
| Canonical blowups, transition fibers and component states | They do no work in this theorem. | Omit. |

The proof has three substantive parts: compute the support blocks, prove stability by the grade projection, and prove that those grades cannot be merged. Each part has a concrete mathematical conclusion. The last part is particularly useful for the larger project: it distinguishes necessary information from a convenient implementation choice.

For the general proof, the result suggests looking for finite quotients that retain a specified comparison invariant through products that erase it in the source monoid. It supplies no general procedure for finding such a quotient from an arbitrary computed table. Making that procedure part of the definition of an expansion would leave the hard problem unresolved.

The grade of the complete all-level write-up remains **7/10** against the old manuscript's stipulated 10/10. The direct construction here is much cleaner than the product-flow treatment of this family, but a special-family theorem does not improve the grade of a missing general stability proof. Separately, the complete write-up now uses a direct insertion graph in its effective step, removing the intermediate padded-generator row estimates while preserving its existing mathematical invariant.

### Sources and verification

The background is the comparison, polynomial insertion and relational-morphism material of `main.tex`. The record convention and full-middle update are stated above, including their soundness argument. The family, its exact table, its direct expansion, and the sharp lower bound are proved in this note. The direct construction, the lower bound, and uniqueness at the minimum size were independently audited, including the case of nonidempotent grades: the first-round generator (5) uses grade \(q\) only once.

# Independent audit of the finite cover and binary operation

Version 1, 2026-12-10. I first worked from [§1](direct-proof.md),
[Exact projections](exact-burst.md) and [the group argument](direct-groups.md).
I then checked the proposed proofs against the independent constructions
below. I use polynomial insertion, the finite factorization forest theorem
and the stated profinite and regular language facts. No completeness
theorem for a saturation algorithm enters this check.

**Verdict.** Both simplifications work under the stated hypotheses. I
would present the finite cover once and use the same-level tuple interface
in the main proof. The reduction to a single target is valid, but needs
extra machinery to recover exactly the same simultaneous requests.

## Height and precision

In [the finite cover lemma](one-forest.md), take height zero at a supplied
atom and count a gap constructor as one level. Put
$h=3|T||\operatorname{im}\eta_b|$. Including **both** the current record
and the fine image ensures that an ordinary idempotent block supplies
all the gap hypotheses, including the unchanged base label.

* If $G=t[\gamma(U_p)]>t=t^2$, then $tG=Gt=G$. Equality of the two
  principal ideals would make $G$ a unit in $tTt$ by equality of the
  finite one-sided ideals. Its powers stay above $G>t$, a contradiction.
  In particular the depth increases for $G$ itself. One may weaken the
  product of updates to $G$ **before** using this conclusion. No
  monotonicity of ideal depth under arbitrary weakening is needed.
* Write $i=b-d(t)$. At a strict gap the first witness can be powered
  because its $\eta_i$ value is the projection of $p=p^2$. Each proposed
  middle lies above this value. A negative test at stage $i-1$ would
  hold at the powered witness and hence at the very middle it excludes.
  All positive updates
  occur in the **same exact** $\eta_{i-1}$ cell, whose value is idempotent.
  Their product stays in the cell. Its projection gives the equality
  required at $b-d(G)\le i-1$.
* Marking intervals by ordinary products avoids a false induction on an
  unchanged forest after a strict update. In the earliest-ending,
  shortest marked interval the preceding prefix and first block are
  unmarked by earliest end. A marked subinterval of the last block would
  end earlier or tie and be shorter. Each outside block thus has an
  unchanged certificate of additional height at most $h$. The middle
  needs no certificate. The gap and optional prefix cost two more levels.
  Each new piece has depth at least $r+1$ if the old minimum was $r$.
  The unmarked tail is appended once, outside the recursive call.
  Consequently $H(b)\le h$ and $H(r)\le H(r+1)+h+3$, giving
  $H(0)\le h+b(h+3)$. The advertised bound follows.

As an independent check, take any forest on the current labels and
select the inclusion-minimal strict nodes of arity at least three.
Below each, ordinary products still work. In each complementary interval
a restricted subtree has at most two partial boundary children and a run
of whole children. The whole children have unchanged certificates.
Compress a run of three or more by one gap, allowing a changed label,
then join the boundary pieces by binary products. This costs at most four
levels per original tree level. Absorb each complementary interval into
an adjacent selected node, assigning one side consistently and attaching
the final tail to the last node. Every resulting piece has greater
minimum depth. Restart, or finish directly if there was no selected node.
This gives the same order of growth with a larger constant. The greedy
proof is shorter. Both use one forest bound with possible restarts.

Internally, a neighbourhood chosen at an atom centre works for every
covered atom in its fixed base label and fine cell. The centre supplies
the witness, even when full supports at the covered points vary.
Compactness gives the finite atom list. At limits, pass to a subsequence
with constant language, record and fine cell. Varying $\eta_0$
uses the **same** compact $Q_b$ for the fixed observer. The finite
intersection property gives one source matching every $V_i$ test.
Externally the gap at the unit and $U_1aU_1$ supply the atom list even
when singleton letters are unavailable as positive tests.

## Repeated requests and exact additions

In [the binary argument](binary-operation.md), the crucial closure is
keeping a fixed decoration at the original depth. For $k<n$ commute
it past the next level-$n$ call and use induction at $n-1$. For $k=n$
concatenate the two tuples at that level. Thus in the level-three test,
$G\uparrow_2 Q_3$ uses $Q_3$ restricted to depth one. The decorated
$Q_{3,\mathrm{old}}\uparrow_1 Q_2$ can itself be kept at depth one
and supplied to $G\uparrow_2$. Its next call with $Q'_2$ uses
$Q_{3,\mathrm{old}}\uparrow_1(Q_2,Q'_2)$ with both targets at depth
zero. There is no requirement that those targets coincide.

The tagged merge also passes this test. Multiplying labels from
different tags gives the new absorbing zero, and each comparison within
a tag is preserved by multiplication. The zero cuts into two zeros
everywhere. The global unit cuts only at the empty word. Keeping each
local unit as a private label preserves its old occurrences. With
incomparable tags the union of any tuple of demands is a downset, and
restriction to the tags recovers that tuple at the same source.
Splitting need only be a finite relabeling. The total zero row is
available by generation of the trivial graph at smaller depth. Restriction
can use the unit-only target and the empty demand. These operations
introduce no call to generation at the depth being proved.

Intersecting the projected results of separate requests fails already
in the observer cell $A^+$ over $A=\{a,b\}$. Upper contents
$\{a\}$ and $\{b\}$ occur separately at $a^\omega,b^\omega$, both group
neutral. By the positive letter tests a common source would have empty
content, impossible in the cell.

For the addition identity $C_S(Q)\uparrow_k T=C_S(Q\uparrow_k T)$,
choose the **full** idempotent $D_k^T(H)$ on the right and weaken after
the update. A requested subdownset need not be idempotent. In the other
direction forget that coordinate in the old record. Strictness is in
the $S$ coordinates alone. This lets the proof decrease the requested
output depth while retaining $Q$ at depth $i-1$.

At zero depth the reverse call for $i>1$ uses the joint trace of the
middle label, its $\delta$ value and the demand containing the old
record and both observations. Its identity test gives $\pi z=1$,
and $z\le_{P_{i-1}}h$ forces $\pi h=1$. The extra test
$\delta h\preceq\delta z$ supplies $h\le_C z$. At $i=1$ these two
identity tests can be made separately since (I) suffices there.
For the converse realization, multiplying the old witnesses and powering
retains the common idempotent record and cell. Both flanks at every
occurrence carry the old record, even at the ends. This gives
$FJ^*F\subseteq J(H)$, which suffices by $F^2=F$. The proof does not
require every raw middle to survive. The trace of an emitted addition
can be the singleton empty word because all its sources are idempotent.

## Termination and scope

The local replacement lemma compares triples for **each** observer.
A further demand is constant on the specified $P_k$ class, which
refines the next class down, ending in equality under $\pi$. Thus the
triple equality descends to the exact trace contract. The generation
proof includes $\beta$ in the label before computing $b$. Its $Q_0$
is precisely the weakened hull of the fully decorated atoms, and the
padded recurrence has the same hull as adjoining the updates directly
because the old row contains the unit. Padding also supplies cuts. This verifies
both applications of the finite cover lemma.

Generation uses finitely many older rows and generation one depth
lower. The reversal uses an already presented target. At depth zero
regular path languages give the closure of the union of the path
projections by compactness. The effective output requires old rows
only at depths $d(t)<b$. On failure of the restricted slot query,
compact separation and the joint observer with the candidate recognizer
give a terminating search. An idempotent witness lies in the identity
fibre, so this restricted test suffices. No terminal higher table or
effective internal atom cover is needed.

For this specific output, $u\le_{P_j}v$ directly gives
$q(u)\le q(v)$ and hence $\mu v\in S_{\lambda u}$. Insertion proves the
triangle for directed $V_j$ pairs of $\lambda$. Canonical evaluation
requires the stated inverse morphism closure. The height bound concerns
expressions over a fixed fine observation. It gives no small bound on
the size of that observation, the decorated monoids or the full list.

## The first mixed step

I checked [the mixed example](mixed-first-step.md) by closing the two
transformations under right composition. The image is
$\{000,001,002,011,012,022\}$. Only $001$ is nonidempotent. With
$a=022,b=001$, the profinite $a^\omega$ retains $022$ and is neutral
in every group. Thus $\varepsilon\le_C a^\omega$, and insertion at the
unit gives $\varepsilon\le_{P_1}a^\omega$. Compatibility and closedness
give $z=b^\omega\le_{P_1}H=(a^\omega b)^\omega$. Both group values
are the identity. Yet $\mu H=011=e$ and $\mu z=\mu(HzH)=000$.
The upset of $e$ excludes $000$, so the $C$ comparison fails. Insertion
for $\mathrm{co}P_1$ forces $H\le_Q HzH$. On any refinement the
$\mathrm{co}P_1$ triangle at $\lambda H$ with anchor $e$ forces
the same impossible arm. This tests the
one-sided enrichment even with arbitrary additional Boolean group tests.

The general equivalence also passes. Write $D=\mathrm{co}P_1$.
Equality $Q=P_2$ is equivalent to $C\subseteq Q$ by polynomial and
lattice closure. Necessity of
$$
 h\le_D z\ \Longrightarrow\ h^{\omega+1}\le_C h^\omega z h^\omega
$$
follows by insertion. For sufficiency the stated fixed-alphabet criterion
applies to the ordered syntactic morphism of each $L\in C$. Compact
separation supplies comparable representatives of each directed pair.
Applying the implication to all two-sided quotients of $L$ yields
precisely the syntactic inequality in the cited criterion.

Here is an independent sufficiency check using only finite forests and
separation. For that syntactic morphism $\alpha$ and each $e^2=e$, take
a $D$-test $U_e$ covering the $e$ fibre and missing all fibres $m$
with $e\not\le eme$. Such a comparison would contradict the displayed
implication applied to all quotients, so compact separation suffices.
On a forest for $\alpha$ construct a finite list of $Q$-tests such that
for every $w$ some test contains $w$ and has image above $\alpha w$.
Take $U_1$ at the unit and $U_1aU_1$ at a letter. Concatenate at a
binary node. At a higher node place $U_e$ between the first and last
child tests. Every resulting image dominates $eme\ge e$ for some
$m\in\alpha(U_e)$. The height bound makes this list finite. Union its
members whose images lie in the accepting upset to get $L\in Q$.

## Versions reviewed

SHA-256 of the proposed arguments and the local source of the syntactic
criterion, with only its insertion section used for the latter.

| File | SHA-256 |
| --- | --- |
| [one-forest.md](one-forest.md) | 47339056650654bbc0e910df5c4ed444d6a0fc16ea3a38e2a44141979513623f |
| [binary-operation.md](binary-operation.md) | 50e3e0ad59669f7f959fe2c76a66f1c1e88ea2404b16c15baf992a9c1d2532df |
| [mixed-first-step.md](mixed-first-step.md) | b9e607ac524e12bee3f40a16af3491a1471fc109dbe6f803e8e2e9a04d5aa52b |
| [main-fix.tex](../src/main-fix.tex) | 2304e8e6aa06e383c9fb769534020419cf0d415809a46271dcaa4c714ab60adf |

# A simpler proof of the stable expansion theorem

The [original draft](../src/main-flawed.tex), §§III–VIII, gives the reader one
finite object, a reason it is hard to build, and a local law that explains
the algorithm. Its proposed iteration is unreliable. The
[audited construction](exact-audit.md) already proves the theorem at
the stated positive half-levels. What remains is to explain why the
lower computation has exactly the shape needed by the expansion. The
proof currently asks the reader to learn another induction on families,
procedures and lists and to follow the cover argument twice.

Start with the old question. If two arms and a lower comparison have
three different first words, why may we multiply their images? Keep
the set of first words at which each support has been witnessed. A
strict enlargement spends a step in the two-sided ideal order. Use that
step to forget one layer of lower tests. At the end the expansion is the
quotient by the resulting polynomial tests joined with the input morphism.
Its supports come from states above it in the test coordinate. Prove
correctness and stability, then use the original forest implication to
read off all simultaneous supports.

## 1. Test whether one binary operation suffices

For a closed relation $R$ and a product-closed target $S$ admitting cuts,
write
$$
(r,F)\in (R\uparrow_i S)(x)
\quad\Longleftrightarrow\quad
r\in R(x),\qquad F\subseteq\bigcup_{x\le_i y} S(y)
$$
with $F$ a downset. This is the same common-source support as in the
output problem, with a relation in place of the input morphism.

**Candidate lemma.** Start with finite observations and exact regular
group traces at depth zero. At depth $i$ allow a single supplied target
of depth $i-1$ and return a depth $i-1$ presentation of
$R\uparrow_i S$. Can one prove closure under closed generation in this
language alone? Use [simultaneous additions](exact-burst.md). At a
level-$i$ addition let $Q'$ keep the old record, the finite observation
and the further support requirements. Reversal should ask for
$S\uparrow_{i-1}Q'$. Check that $Q'$ still has depth $i-2$ even when
some of its fixed requirements have this or smaller depth.

**Decisive test.** Write $G$ for the input graph and $Q_i$ for an old
row at level $i$. At level three with a group base, trace the possible
calls
$$
G\uparrow_2 Q_3,\quad Q_3\uparrow_1 Q_2,\quad
G\uparrow_2 (Q_{3,\mathrm{old}}\uparrow_1 Q_2),\quad
(Q_{3,\mathrm{old}}\uparrow_1 Q_2)\uparrow_1 Q'_2 .
$$
The last two level-one targets may differ. In pure order with the
content shortcut, increase all indices by one. As a check on any
attempt to split the last call, take the nonempty cell over $\{a,b\}$
and two content morphisms. The demands for upper contents $\{a\}$
and $\{b\}$ hold separately at $a^\omega,b^\omega$, both neutral in
every group. No nonempty word supports both, by the letter tests.

One repair to test is to merge equal-level targets by disjoint tagged
copies of their monoids, with a new global unit at $\varepsilon$ and
an absorbing zero everywhere for mixed products. Check cuts, traces,
the availability of the total zero relation and the recovery of
separate supports at one word. Count the auxiliary lemmas. If this
only encodes a list and requires a second induction to recover it,
keep a finite tuple of supports at one word. Prefer the binary version
only if it removes a proof obligation or an independent parameter.

## 2. Prove one finite cover lemma

Independently of the representation above, unify
[the output construction](direct-proof.md) §1 and the generation proof
in [the group argument](direct-groups.md). For $W=\mathrm{Pol}(V)$,
start with compact labelled atoms, one or several targets and sound
initial rows. Assume finite positive covers at the atoms whose entire
target ratings fit the witness records at the prescribed precision.
Prove that the same holds on the closed product hull, starting with
any finite lower observation. State the invariant with the exact coarse
cell $\eta_{b-d(t)}$, including at a gap filled by the principal upset
of the fine cell. Use one proof of the bounded block argument.

Internally obtain the atom covers by compactness and full upper supports.
Vary the initial observation in the same bounded row to retain all lower
tests and group values. Externally use diagonal literals, the unit gap
and $U_1 a U_1$. Only this instance needs an effective list. Reject a
proof that computes the terminal higher table to find the covers,
assumes singleton letters positive at level one, or retains only an
inequality in the coarse cell.

## 3. Acceptance criteria

Give the strict lower call and its stopping argument before the readout.
Keep the group identity test on the entire entry and both directions
required by $V_i=\mathrm{Lat}(\mathrm{co}P_{i-1}\cup C)$ for $i>1$.
Test a one-sided finite enrichment as well as a Boolean base. Keep
stability relative to the recognizing morphism unless inverse morphism
closure justifies canonical evaluation. No arbitrary-base transfer or
complexity bound is required. If the binary proposal fails, the common
cover lemma and the original support vocabulary are still useful.

## Outcome

Keep [one finite cover](one-forest.md). Choosing the earliest strict
gap lets the ordinary forest handle precisely those stretches where
no record changes. This removes the second block argument and explains
why the same ideal depth bounds both applications.

Keep $R\uparrow_i S$ and the commutation of additions with this operation
from [the binary argument](binary-operation.md). Define depth $k$ by
exact traces after any finite string of such operations through $k$,
each target supplied at depth $i-1$. Appending preserves depth, and
permuting coordinates groups the highest requests together. Agreement
on $V_i$ retains the rest. This gives the tuple proof directly. Omit the
tag construction and separate local replacement lemma from the main
argument. The binary encoding recovers the same simultaneous demands.

Begin with the expansion and its triangle, then explain the three-witness
difficulty. Use strict enlargements and the cover to give the literal
construction conditional on strict comparisons. Introduce the support
operation and its lower computation, then give the algorithm and forest
readout. State the mixed
exception at $V_2$ and keep the [six-map example](mixed-first-step.md)
as a sharpness remark. From $i=3$ onward $V_i=\mathrm{co}P_{i-1}$
suffices. I see no remaining mathematical gap at the stated scope.
The final improvement is to present that single argument with the
observer fixed before the depth bound and to mark which covers must
actually be computed.

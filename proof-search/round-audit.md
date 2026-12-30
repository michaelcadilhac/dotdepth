# Independent audit of the two round identities and their evaluator

**Pass · 2026-12-10.** I found no unresolved gap in the
[integrated proof](round-expansion-proof.md) or the
[boundary examples](round-boundary.md). The scope is the stated
hierarchies under the group oracle and base hypotheses. Propagation
from ordinary separation for arbitrary positive varieties remains open
in this argument.

I derived the two identities and the induction
from the [pointwise definitions](pointwise-expansion-proof.md) before
reading the [identity proof](round-identities.md) and the
[evaluator](round-evaluation.md). I found no gap in the identities or
circular call in the evaluator. This uses the finite cover and recovery
argument and the exact addition calculation. It does not require the
older presentation theorem or a saturation completeness assumption.

## What makes the identities work

* **Cuts.** Fix the output hull $R$. At each label the bad pairs of
  factors form an open set because the good pairs form a finite union
  of closed rectangles. Multiplication is open by clopen concatenation.
  Thus the entries that split in $R$ at all cuts are relatively closed.
  Equidivisibility makes them multiplicative. At $H=ab=HH$, an update
  $u$ of $t$ satisfies $u=tu=ut$. Keep $u$ on the intact copy of $H$
  and split $t$ on the other. The adjacent product belongs to $R$,
  which suffices. The extra padding in the evaluator's preliminary
  derivation is dispensable.
* **One more request.** The full new support at $H$ is idempotent by
  the target cut and product laws. Adjoin it to the old trigger, then
  weaken. In reverse, projecting the trigger preserves strictness in
  the old coordinate. Thus decoration commutes with the addition
  before taking the hull. The compact union of old entries and additions
  has exactly this decorated seed after one copied round. Apply the
  fully decorated cover to that union. No cut of the union is needed.
  The argument works even for repeated indices or identical side terms.
* **Literals.** The unit record $(1,\downarrow 1)$ is idempotent and
  available. Its enlargement at fine value $1$ covers the entire rating
  of $U_1$. Multiplication by $(l,\downarrow 1)$ handles every extra
  label at the empty word. Two copies of the enlarged unit witness around $(l,T(a))$
  cover $U_1aU_1$ by the target laws. Product depth permits all these
  witnesses at the required precision. Raw letter values are recovered
  from nonempty traces with singleton observers. The uniform round
  bound follows at the full demand, before any weakening.

## Checking the recursive calls

A rewrite traverses the old main list once. Its only evaluation is on
its supplied side term for literal values. It writes the copied rounds
and their trailing blocks without evaluating them. Observer wrappers
pass through rewrites and join the observer at evaluation, so preserve
every $E_k$ directly.

At $k=0$ the only difficult call in a round of index $i>1$ is the
reversal on $S$. Its target is the observed prefix, available at
$E_{i-2}$ by restriction. The hypothesis $E_{i-1}(S)$ therefore
already guarantees compilation and correct evaluation of this call.
The test is on one whole entry. The compiled term can grow and still
contain rounds above the reversed request's level. Its termination is
part of the hypothesis. At index one the two trace tests use the identity
fibre separately. The regular path calculation takes closure after
the union over all finite paths.

For $k>0$ the entire list can be compiled because each supplied target
has $E_0$. Its effect on the prefix preserves $E_{\max(k,i-1)}$ by
prepending to any allowed continuation. The original round retains
its own side term. Every round after it has index $r\le k$ and its
original supplied side term at $E_{r-1}$. Induction at $k-1$ applies
first to the original round, then successively to the trailing rounds,
since $r-1\le k-1$. The same argument starts from the new literal
table for a literal input. Structural induction on the original finite
terms now supplies every predicate required of the two proper operands.
This separates the induction on $k$ from the execution of the algorithm.

## Integrated construction

I checked the pointwise argument and the effective construction in
the integrated proof. In the cover, powering the witness first keeps
the idempotent cell for all retained tests. Negative tests then transfer
using only the test coordinate. The positive witnesses can be multiplied
in one coarser cell, even when separate labels passed at separate
sources. The earliest ending and shortest marked interval leaves both
flanks unmarked. The recursion therefore pays for each strict growth
with greater ideal depth. Limit weakening affects only the base
coordinate. The union of closed fibres used in recovery is fixed
before varying the observer.

In (7), $h$ need not be idempotent. Powering the product of the
passing sources gives a single $H$ carrying the record. Factoring
around each occurrence gives $FJ^*F\subseteq J(H)$, enough by $F^2=F$.
On failure the enlarged identity fibre can be tested against each
candidate separator using (6). The output construction only needs
these tests on already specified finite terms. The proof of (5) uses
existence of the internal cover, so it never calls that construction.
The test quotient gives stability directly. One certificate supplies a
common source for all the labels of each output state. The separate forest
readout, separation reduction and mixed first-jump example check out.

## When the trailing rounds matter

* **Level one in pure order.** I checked the
  [regular-test argument](trace-boundary.md#level-one-gives-regular-tests).
  For each label, the finite words embeddable into a point carrying it
  form a regular downward-closed language by target cuts and products.
  Deleting loops on accepting paths of the complement gives finitely
  many scattered-subword tests for that complement. This identifies
  the support fibre with the clopen extension of the downward-closed
  language. Continuity now passes full demands through limits of
  products. Having the unit among the generators covers the empty
  product even if the full support there exceeds $\downarrow 1$.
* **All $i\ge1$, $k\ge2$.** In the binary example, the equality of
  $v^\omega$ and $v^{\omega+1}$ on the levels also follows by applying
  insertion in both directions inductively. Both have $\omega$-power
  $v^\omega$, and each equals its own $(\omega+1)$-power. The old
  addition at $a^\omega$ can therefore change each gap to odd parity.
  Inside the clopen even-gap, even-count restriction, a generator
  containing two $b$'s forces rejection in every old product using it,
  including a sandwich with its old prefix. Each remaining factor
  has its exact count preserved by $P_k$, excluding an odd new count
  throughout the inner hull. The outer decoration realizes it.
* **Aperiodic variant.** At $h=(ad)^\omega$, the word $hah$ has $aa$
  at the second seam. Putting $b$ on either side distinguishes its
  old value from that of $h$. At $x=(hb)^\omega$ insertion gives the upper
  $xbx$ carrying $bb$. For an accepted old product in the restricted
  clopen set, every generator has at most one $b$. Preservation of
  emptiness and both end letters by $P_2$ rules out $bb$ at every
  seam of the new witnesses, including across empty factors.

These examples prove the trailing block cannot in general be deleted.
They give no optimality claim for its length.

## Articulation

**10/10** on the scale of [the original](../src/main-flawed.tex) at 10
and the [pointwise proof](pointwise-expansion-proof.md) at 9.8.
The worked reversal now connects (7) directly to (5). I checked its
second rewrite independently. The first request leaves $2r+1$ rounds
$X^r C X^r$. The second adds $2r+2$ blocks $Y^s$, one after the table
and one after each of those rounds. The example also explains why the
first demand stays in place. A trace for $(m,F',G)$ gives one $z$ in
the identity fibre for both sets of witnesses. This connects the order
of the operations to the original common-source problem before the
termination argument begins.

## Audited revisions

SHA-256 values are for the named files in this directory.

| File | SHA-256 |
| --- | --- |
| `pointwise-expansion-proof.md` | `0e7829249fd9588078e2e57bf8f74f3e17b25f99cbb92f03fd07798015ca6cfd` |
| `round-identities.md` | `b2b9ff7c27ebee36f7211f2f8dc63502249f9abbec5ca2ad7256087b27ab2f5d` |
| `round-evaluation.md` | `c6649bc202ba029d1ea71278cb0cea12eda70351ef5dd0a336583e01343936f5` |
| `round-expansion-proof.md` | `d9275f319566ecfbb76eedf82e11b1b37d5f6e3b0fbb3dc61417b7e059e43c7c` |
| `round-boundary.md` | `7ad1af73e8440e04e0b2746fe7855685092b173edaaa8a7f37551f58de3c8c06` |
| `trace-boundary.md` (level-one argument) | `56907890ee784de6d72f26940314d4deaa3517411bd1dca0b8b67cd5f083a6ac` |

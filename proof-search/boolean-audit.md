# Review of the all-level Boolean argument

The result under review is [Boolean levels by simultaneous witnesses and
smaller trees](boolean-all-levels.md). It depends on the positive
common-witness theorem and the proofs of splitting, attainment and the
power calculation in [Paperman VI](../clean-13/paperman-vi.tex). The
[earlier two-level argument](boolean-levels.md) explains the use of
attainment for an edge with an arbitrary set of possible entries
satisfying the indicated identities.

## What changed

The [earlier iteration attempt](boolean-iteration.md) did not justify
restoring an intermediate multiplicity. The specialized [three-level
proof](boolean-preservation.md) with its [domination argument](boolean-domination.md)
retains whole labels. The all-level argument uses the ordinary capped
multiplicities. It permits a greater remaining allowance only when a
strictly smaller type pays for it. The finite family in §2 exists for
each fixed input. It does not require a uniform bound on descriptions
inside every externally prescribed class. The [example with unbounded
height](boolean-local-classes.md) still applies to that stronger demand.

## Checks

* Independent work on the finiteness lemma recovered the maximal bad
  point argument. Only the classes in one specified preimage are used as
  targets, although the source roots may lie outside it.
* For the numerical measure the check at the first new comparison uses
  two strictly smaller powers of three. At every lower comparison the
  extra root must be skipped. Otherwise one could add a further cost
  to an old branch. The word at the new comparison restores the old
  requests because comparable words agree at every strictly lower level.
* A fresh referee read the full argument, including the version with
  SHA-256 prefix 056aed92be9d, against both source proofs and found no
  unsupported implication. The student recovered the induction and the
  termination of the two searches. The final clarifications specify
  the domain of the numerical encoding, the order along tree branches
  and the difference between changing tuple values and changing type.
* A separate scientific auditor challenged the reset criterion before
  reading the all-level proof, then checked the proof through SHA-256
  prefix 77760b4d. No unsupported inference or outstanding mathematical
  correction was identified relative to Paperman VI.

These checks are internal proof reviews. They rely on the underlying
positive result. They do not establish an efficient bound on certificate
size or provide an implementation of the algorithm.

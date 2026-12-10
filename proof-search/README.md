# Proof search

Start with [A stable quotient for polynomial closure](insertion-quotient-proof.md)
([PDF](insertion-quotient-proof.pdf)). The pointwise theorem (3) gives
completeness for any stable expansion. The number of rounds is bounded
by the number of strict insertions along a branch.

## Reading the proof

- [Rounds and cuts](insertion-quotient-proof.md#two-ways-to-build-a-target).
  A round can be formed without cuts in its first argument. Cuts are
  used to show that the output is again a target.
- [The finite cover](insertion-quotient-proof.md#a-finite-cover-that-preserves-an-arbitrary-observation).
  Witnesses may have different sources. Multiplication keeps their
  product in the prescribed idempotent cell.
- [Applying the pointwise theorem](insertion-quotient-proof.md#two-applications-of-the-same-cover).
  The triangle proves containment of each successive row in the proposed
  relation. The [rewrite identities](insertion-quotient-proof.md#the-two-identities)
  show which initial row receives the next block of rounds.
- [Effective comparisons](insertion-quotient-proof.md#what-we-need-to-decide)
  use the graph of the input morphism to recognize the failed fibres.
  [Termination](insertion-quotient-proof.md#why-the-calls-terminate)
  explains the two roles of the prefix in the induction.

## Verification

The [independent audit](insertion-quotient-audit.md) compares the
[previous proof](simplified-quotient-proof.md) with the version in
commit `a07d708`. The subsequent revision makes the hypotheses and
applications above explicit. The audit also proves the general
improvement in the round bound. To reproduce the finite comparison
on all 45 monoids of size at most four with equality order, run
`python3 -B proof-search/check_insertion_depth.py` from the repository root.

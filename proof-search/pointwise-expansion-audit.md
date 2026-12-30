# Independent audit of stable expansions by keeping the source

**Pass · 2026-12-10.** I found no unresolved gap in the
[integrated proof](pointwise-expansion-proof.md) at SHA-256
`0e7829249fd9588078e2e57bf8f74f3e17b25f99cbb92f03fd07798015ca6cfd`.
I checked the two changes independently, then reviewed the complete
manuscript, including the revised enlargement step.

* **Pointwise equality.** Strict absorption forces strict descent in
  the demand monoid. The enlarged record need not be idempotent.
  Every cell retains the arbitrary observer, while only the positive
  tests constrain the gap language. Earliest end and shortest length
  make both flanks and the prefix unmarked. Restarting on deeper pieces
  gives the stated height bound. Weakening the base at a limit leaves
  depth unchanged. The finite union of closed fibres in the recovery
  argument is independent of the observer. Soundness at the recovered
  point forces the full support, giving its individual round bound.
  The unary example correctly rules out using the depth of a subdemand.
* **Computation and termination.** The padded generators admit cuts
  by retaining one enlarged copy of the idempotent source. At depth
  zero, taking closure after the union over paths gives exact group
  traces. In (6) each reverse call tests a whole entry. Powering the
  product of passing sources gives $FJ^*F\subseteq J(H)$, sufficient
  by $F^2=F$. In (7) the extra full support is idempotent even for a
  repeated top level. Fixing the remaining requests leaves arbitrary
  lower requests available. Each new hull uses a smaller budget.
* **Expansion and readout.** The direct insertion proof works on a
  fixed alphabet. Failed comparisons admit effectively checkable
  separators on the identity fibre. The bounded list certifies one
  source per output state. Insertion proves its triangle, and the
  forest proof yields completeness independently. No higher table or
  saturation-completeness theorem is assumed.

The effective result covers the stated positive half-levels under the
group oracle and effective base hypotheses. The mixed example verifies
why the first jump retains $C$. Ordinary separation alone for an
arbitrary positive variety remains open here.

**Articulation · 9.8/10.** On the scale of [the original](../src/main-flawed.tex)
at 10 and [the preceding proof](stable-expansion-proof.md) at 9.5,
the pointwise identity explains why one target suffices. The remaining
expository cost is tracing the call from the output construction back
through (6), (7) and the budget induction.

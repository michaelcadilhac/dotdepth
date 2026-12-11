# Independent audit of stable expansions

**Verdict · 2026-12-10 · Pass.** I found no unresolved gap in the
[proof and separation corollary](stable-expansion-proof.md) at SHA-256
`4e7e25e0ab0e56fc7f537cc299b294c2a2b4b61df138bfdf9ab56f29875f2d5e`.
This is a mathematical review of the algorithm. It uses no saturation
completeness theorem.

## Checks

* **Finite cover.** Strict absorption forces a strict ideal descent by
  invertibility in the finite local monoid. In an earliest-ending,
  shortest marked interval, the prefix and both outer blocks contain
  no marked interval. The ordinary forest certifies them within height
  $h$. The gap and prefix cost at most two more levels. Recursing on
  deeper pieces and attaching the tail gives the stated bound. The
  unit bootstrap needs only the witness and precision in (4). The
  finite list and fixed cells justify passage to the closed hull.
* **Shared sources.** Reordering operations permutes coordinates, even
  for repeated levels. In (7) the full extra demands at the actual
  idempotent source are idempotent, so weakening recovers every demand.
  In (8) the reversed comparison uses one trace for the whole entry.
  Independent passing slots can be combined because both flanks of
  each occurrence carry the old record. The resulting inclusion
  $FJ^*F\subseteq J(H)$ suffices by $F^2=F$. The mixed first jump
  needs the extra $C$ comparison. The example gives $011$ and $000$
  as claimed.
* **Generation.** Padding permits cuts using an intact enlarged copy
  and an old copy. At depth zero take the closure of the union of
  projected path products. At positive depth the observer enters the record before
  fixing $b$. For that call, $Q_b$ is independent of the auxiliary
  observations. Compactness gives one replacement preserving the
  group value and all lower tests, hence every remaining demand.
* **Effectiveness.** Generation descends in depth. Each finite round
  uses already supplied presentations. The internal covers require no
  search. The output search tests identity on every rejecting cell of
  a joint recognizer and terminates by compact separation. No effective
  representation of the inverse limit is required. The output order
  gives pointwise completeness directly, and the separate forest
  proof also works. Singleton demands detect failure of separation.
  Separation from the complement decides membership.

## Conventions and scope

Finite observers are supplied finite monoid morphisms. Downsets use
inclusion and unit $\downarrow 1$. The general base requires the
enumeration, identity oracle and effective data in (I). The proof uses
standard polynomial closure and insertion facts and Simon's forest
theorem. The pure-order identification additionally uses the standard
alternation characterization. The result concerns positive half-levels.

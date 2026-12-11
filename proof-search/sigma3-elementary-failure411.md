# The elementary Π₂ sandwiches miss (333,365) on M411

The elementary computation seeds the diagonal and every pair

    (x^ω, x^ω r x^ω) for each Π₂-pair (x,r),

then closes under coordinatewise multiplication. It uses premises at nonidempotent x as well as idempotent x. The aperiodic 411-element capped-counter input already refutes completeness of this computation for Σ₃. The full iterative algorithm subsequently repairs the exhibited pair.

The independent checker reads the concrete input multiplication table and its generator list, verifies all powers stabilize, and checks both directions of the base Π₂ premise set. The positive DAG and separate upper-closure checker agree on all 23,215 oriented lower pairs. Applying the formula to all premises and closing gives exactly 1,411 pairs. The graph excludes (333,365).

To establish that this omitted pair is genuinely Σ₃, the checker independently reconstructs the first ratings expansion, its 1,539-element multiplication table, and the compact positive lower-level proof of an ordinary update. The full idempotent q=(333,{23,239,291,333}) has a Π₂ partner projecting to 147. Since 333·147·239=365, ordinary expansion soundness supplies a genuine Σ₃ witness. This verifies incompleteness of the elementary computation without using a Σ₃ saturation-completeness theorem. On this input the elementary graph happens to coincide with the first ordinary graph; equality is checked on the actual sets.

    python experiments/verify_sigma3_elementary_failure411.py

The detailed checks are in sigma3-elementary-failure411-verification.json. The input and compact positive witness are in research-cache/211-capped-counter/cap4-411/. This result also shows that the Boolean target type substitution in the profinite normal form of sigma3-first-graph-boolean-target-types.md cannot generally be dropped. On an aperiodic input the projection of the closed submonoid with unrestricted power-before-pair generators is exactly the elementary graph: all its generator images have the displayed form and every true finite premise has profinite witnesses. The actual-profinite-idempotent submonoid used in the sharper normal form is contained in it.

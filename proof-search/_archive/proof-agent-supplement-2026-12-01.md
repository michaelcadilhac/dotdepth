# Proof-agent developments after the unified handoff cutoff

The independent general completeness proof and a genuine missed-pair
counterexample remain open.

* The M378 first graph passes the joint-base forest criterion without
  any secondary upper filter. Reconstructing the 378-element monoid
  from its partial transformations, the verifier checks 1,952 positive
  lower-level nodes, 1,437,601 upper products, 168 upper powers and
  all 1,767 joint tests. The result is 1,639 graph pairs already on
  E2905. See experiments/verify_sigma3_joint_forest378.py and
  proof-search/_archive/sigma3-378-joint-forest-verification.json. The independent
  criterion and its proof are in proof-search/_archive/sigma3-joint-base-forest-proof.md.
* A universal lower-profile obstruction is proved in
  proof-search/_archive/sigma3-347-profile-obstruction.md. Although M347 has a six-state
  Σ₃ separator for (151,160), no Σ₃ separator for it is recognized by
  the product of its input morphism with any finite BΣ₂ original-alphabet
  morphism. In fact every separator splits a single zero-fiber BΣ₂ type.
  Also, the graph-only profile criterion C=G(e)∩α(η⁻¹(p)) retains this
  false pair for every profile, even after unlimited power pruning.
* The same note gives a separated-block counterexample to absorbing an
  arbitrary word between two different loops merely because all three
  have the same idempotent BΣ₂ type. This is a counterexample to a
  possible logical lemma, not to the expansion algorithm.
* The M347 obstruction uses only the independently verified M347 base,
  a fresh 26-node positive lower-level premise on E1355, the sound
  rating (28,{28,151,160,225,250,263,305}), and the direct six-state
  separator. A standalone check is in
  experiments/verify_sigma3_profile_obstruction347.py; its two input
  certificates and result are in proof-search/_archive/sigma3-347-target-base-positive.json.gz,
  proof-search/_archive/sigma3-347-profile-obstruction-premise.json and
  proof-search/_archive/sigma3-347-profile-obstruction-verification.json.

The last negative result concerns syntactic recognizers and an untyped
graph filter; it leaves open a genuinely relational stable refinement
in which the available ratings of anchor e depend on its profile.

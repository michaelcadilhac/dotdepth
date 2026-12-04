# Mutual lower pairs still force a false pair on the fixed M157 expansion

Let E be the 677-element first expansion of M157. Suppose a relational
assignment R on E contains the first projection π and satisfies
R(x)R(y)⊆R(xy). Impose sandwich closure only when x is idempotent
and both (x,y) and (y,x) are Σ₂-pairs of E:

    R(x) π(y) R(x) ⊆ R(x).

Even with this weaker stability condition the projected graph must
contain (87,91). The explicit seven-state separator in
`sigma3-157-target-separator.md` separates this pair.

A 15-step derivation starts with singleton first projections. It uses
three mutual premises, at expansion indices (258,378), (345,457),
and (435,415). All six oriented Σ₂ premises have a positive
certificate with 33 nodes. The verifier reconstructs M157 and its
actual first expansion from the independently certified base relation,
checks the six premises and every derivation step, and checks both
original fibers against the separator. Thus changing the fixed-E
stability hypothesis from Π₂-pairs to mutual Σ₂-pairs does not give a
pair-complete relational assignment on this E.

The two orientations used in a mutual premise may have different
profinite witnesses. The certificate leaves open the stronger premise
of a single pair of BΣ₂-equivalent witnesses on E. It also leaves open
proofs using linked comparisons or a different recognizing monoid.

    python experiments/verify_sigma3_symmetric_stability157.py

The three accompanying JSON files use the common prefix
`sigma3-157-symmetric-stability-` and suffixes `premises.json`,
`derivation.json`, and `verification.json`.

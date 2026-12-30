# Statement checks before integration

These checks used a [statement extract](statements.txt) with the proposed section order. It deliberately omits proofs, most examples, the explanation of the two algorithms and final applications. Labels from the baseline were retained while assembling the extract. The [brief](../PROJECT-BRIEF.md) records the authorized changes. The [scientific record](../science.md) preserves the prerequisites and proof.

## Architecture

The independent argument reviewer traced tree realizability back through the decision procedures to completeness and the deferred attachment theorem. Ordinary trees admit an identity map as source. The general case needs ordinary traversals for soundness and a single passing family for the positive search. The statement extract alone did not give the reduction of covering. The reviewer then checked the existing closing proof, where the common witness and two kinds of stars already supply it. No duplication of that proof is needed.

The reviewer identified two scopes for the finite morphism. Normalization and removal of repeated labelled copies work for any fixed morphism. The finite tests enumerate candidates in the augmented image and use its own multiplicities. The algorithm restores copies and projects at the end. This order also keeps the cut variables and powers independent of the later augmentation. The supplied new failure dichotomy has the hypotheses used by the numerical argument.

## Independent proof attempt

Before receiving any proposed proof the auditor reconstructed both Repeated ends and Failure of attachment. The auditor independently chose one finite projection to enlarge the second map while preserving failure at the specified source. The auditor used a least-depth failing divisor for each finer forest. The proposed proof instead uses direct induction on the depth of every failing divisor, applying Equal ends to the whole ternary product. Both methods have the same fixed precision for the enlarged second map.

For the application the auditor independently obtained the two maps on the graph, verified the unit, letter and old-merge cases and derived the joint obstruction by extracting simultaneous limits of flank and middle labels. The approved version chooses a single late index before choosing the missing list. The audit of that actual derivation is recorded separately in the [review record](../README.md).

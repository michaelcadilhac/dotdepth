# A terminal obstruction for independent mixed binders and unabsorbed release

A finite number of registers can store a tuple with one lower predecessor, one shared subject, and several upper arms. The following exact contract allows arbitrarily many such registers, arms, and rounds. On a fixed aperiodic input even the union of these runs misses a genuine scalar pair. The proof uses the [one-bit decoder terminal theorem](../sigma4-terminal-counterexample-lift.md) and its [finite check](../check_sigma4_terminal_lift.py). The new points are that *every* binary raw mixed binder collapses on this input and that a seemingly unabsorbed release is already simulated whenever its **premises** come from the projected tables.

## The frozen operations

Write C for Σ₃ and W for Σ₄. A register has type S or U.

* An S register holds a subject u and any finite list of vᵢ with u ≤W vᵢ. It can repeat or omit arms and insert the subject as an arm.
* A U register holds z with its S arms and any finite family of S registers (uⱼ; vⱼᵢ) satisfying z ≤C uⱼ. In particular the four ports (z,u,v₁,v₂) use one child and reflexive outer arms. Multiple children have the same lower witness. Register identities are available for copying a child or arm. No comparison between different children is implicit.

Allow the following operations even with arbitrary finite width, proof size, arity of stars and number of uses.

1. Introduce arbitrary diagonal points, genuine C stars with only reflexive W arms, and exact mixed U tuples from any *literal* subalphabet of size at most two. The latter may have arbitrary regular constraints on its witnesses. A single designated mixed binder on each independent binary zone, with any number of literal separating letters, is included by products. The same delimiter can recur arbitrarily often.
2. Copy whole registers, project an S register from U, insert it as its own U child with the same S arms, discard children or arms, duplicate them, and add reflexive arms. Multiply registers componentwise, selecting any alignment of their child and arm lists after copying and projecting. Take simultaneous ω powers. In particular one register may be copied many times before updates. Apply the [heterogeneous C macro operation](../sigma4-joint-macro-lower-fixed-point.md) on arbitrary finite collections of U registers if desired. Its downward-closed scalar summaries are sufficient here.
3. From any U register and one child u, release an S register at u^ω. Its arms can include vᵢ^ω, and vᵢ^ω z' vⱼ^ω for any choices from that child and any W arm z' of z, including z itself. The arms can be used together. All older registers may remain available. A released S register can again be used as a reflexive U premise, in products or back in the macro operation. Allow arbitrary positive rounds and all finite products of terminal pairs. Read any S arm as the ordered output, including arms of U registers.

Soundness of release follows from u^ω ≤W u^ω z u^ω by the polynomial inequality, then the two powered comparisons and z ≤W z' by product and transitivity **at that identical intermediate term**. This is the actual unabsorbed update. These port operations do not authorize assembling two branches from separate registers by an equality of scalar values. They do not supply a generic operation for composing two W edges whose common coordinate is tracked through an arbitrary tuple DAG, retyping an arbitrary W edge as a lower edge while retaining further incident comparisons, or attaching the released arms back to the same nonreflexive lower parent. Such extensions need a separate argument. Ordinary restriction to the output arm, reflexive reuse, and the transitivity internal to the listed operations are allowed.

## All binary raw binders collapse

Use the raw one-bit decoder alphabet Γ consisting of # and cᵢ for i in the old nine-letter alphabet or the silent index 0. Each # sets the bit. A cᵢ after # emits i unless i=0, and every cᵢ clears the bit. The observer β stores the bit action and the two old M777 output actions, for initial bits 0 and 1. The old monoid is aperiodic.

For every B⊆Γ of size at most two, the entire β action on B* has BΣ₂ fibers relative to B*. Indeed, if # is absent, at most the first symbol produces an output, and only from initial bit 1. If only # occurs, the action depends just on emptiness. On {#,cᵢ} the output from bit 0 is the i-action to the power equal to the number of adjacent occurrences of #cᵢ. From bit 1 add one to that count exactly when the first symbol is cᵢ. For the silent index use the identity. Aperiodicity truncates both counts at a fixed finite threshold. Each lower bound on the count is Σ₂ by marking that many ordered pairs of adjacent positions and universally excluding intervening positions. First and last symbols and emptiness are BΣ₂ tests, and the last symbol determines the final bit of a nonempty input. All these finite tests extend to profinite points by clopenness.

Both C and W comparisons imply equality on every BΣ₂ test. Consequently the full tuple of a binary mixed binder evaluates to one diagonal action, even on profinite points with completely different spellings. This also covers a binder whose actual common support has size at most two. The surrounding controls, zone counts, and regular constraints cannot change that conclusion. A binary **macro** substitution by two arbitrary nonliteral raw blocks is a distinct operation.

## Simulation of every run by the projected two-table fixed point

Use the [projected heterogeneous tables](../sigma4-joint-macro-lower-fixed-point.md) with just their diagonal initialization. An S register is represented by its scalar s and the set F of all arm scalars, including s. A U register is represented by its outer item (r,G) and its family of child items, closed downwards at each child anchor. Domination means the same anchors with at least the requested ratings and children. More than one register may be represented by the same table entry. The following inductive invariant needs only an individual dominating entry for every live register.

Every diagonal binder is present. The preceding calculation deals with all literal binary binders. To introduce an arbitrary lower C star, use the original letters as diagonal self-U macroletters and the given genuine C star as the macro comparison. The scalar images agree, with all W arms reflexive. Identical macroletters may be merged by an ordinary letter map. All copy, deletion, projection, self-insertion, product and heterogeneous macro operations are among the table operations or are covered by their downsets. Taking simultaneous ω powers in finite summaries requires only a sufficiently large ordinary common factorial power. List alignments with independent choices give subsets of the table's setwise products. None of these arguments equates witnesses of independent runs.

It remains to simulate release. Suppose a U register has outer item (r,G) and a selected child (s,F), including their anchors. Write

    (e,H) = (s,F)^ω

in the finite scalar/setwise-rating monoid. Both e and H are idempotent and e belongs to H. Every arm scalar a∈F has a^ω∈H. Project (s,F) to S and insert it as its own reflexive U entry. Multiply its k-th power on the left and its (k−1)-st power on the right of the original U entry, where k is a sufficiently large factorial. The asymmetric padding handles possible nontrivial cycles in the setwise-rating monoid. The selected child is now exactly (e,H), since

    (s,F)^k (s,F) (s,F)^(k−1) = (s,F)^(2k) = (e,H).

On the β input all *individual scalar* powers stabilize, so F^(k−1) contains b^ω for every b∈F. The new outer rating G' = F^k G F^(k−1) thus contains every requested a^ω g b^ω, with g∈G. The stated table feedback at the now idempotent inner item produces (e,H ∪ H G' H), where G' is the new outer rating. Multiplying the selected member a^ω g b^ω of G' on the left by a^ω and on the right by b^ω leaves that member unchanged. Both multipliers belong to H. Thus one S item dominates *all* released arms at once, even though e need not absorb either chosen flank. This proof uses the outer rating of the projected table, not just its outer anchor.

## The ordered pair and the all-run conclusion

The [decoder theorem](../sigma4-terminal-counterexample-lift.md) excludes from that fixed point the pair of full β values

    (constant 0,72,72)  →  (constant 0,385,385).

For reproducibility the old generator actions and the old pair are specified in the [777-element construction](../sigma3-uncoded-rated-partner-counterexample777.md). With T the ω-power of a listing of the non-# raw symbols, put ν(i)=# cᵢ T, and μ(i)=ν(0)^ω ν(i) ν(0)^ω on old letters. Let

    z=(caab)^ω,      l=(ab)^ω,   r=l a l,   d=c r,   g=c l,
    A=z d^ω z,       B=z d^ω g d^ω z,
    L=(uv)^ω,        R=L u L,
    D(t)=p R o h t o q R o,      Z=p L o h z o q L o,
    X=D(A)^ω D(A),               Y=D(A)^ω Z D(B)^ω.

The old polynomial inequalities give l ≤₂ r, L ≤₂ R, z ≤₂ A, and A ≤₃ B. In particular Z ≤₂ D(A) and D(A) ≤₃ D(B). The polynomial sandwich and products give X ≤₃ Y, using FO power shift at X. The decoder substitution μ raises these comparisons by one level, as proved by the two marked-product translations in the decoder theorem. Thus μ(X) ≤₄ μ(Y), and the [finite evaluator](../check_sigma4_terminal_lift.py) computes the two endpoints above on the 8,953-element aperiodic image. The repeated # occurrences are unbounded in both witnesses.

The stage exclusion in the decoder theorem uses the independent [finite path geometry and induction](../sigma3-m777-terminal-audit.md), including heterogeneous lower macro comparisons at every round. By the register simulation it applies to every finite run, for every finite number of ports and registers, so a dovetail increasing the width still misses the displayed genuine pair. The invariant concerns whole scalar images. Changing any of the four representatives, adding arbitrary new literal binary binders, or taking a longer synchronized schedule cannot certify these endpoints under the stated operations.

# Finite upper certificates on path relations for ordinary iteration

This sufficient condition bounds *every* ordinary update, including internal Π₂ witnesses which hide a gate interval inside one expansion letter. Whether it excludes the strict M3201 selector remains open. The abstract fixed point is an upper bound on the ordinary procedure, with no claim that its entries are genuine Σ₃ pairs.

Let M be a finite input monoid. Choose finite monoid morphisms c:M→C and b:M→K, where K has finite joins and multiplication distributes over joins on both sides. For a state x=(s,F) of any ordinary stage define

    h(x)=(c(s),b(s), ⋁_{f∈F} b(f)).

This is multiplicative, since the two setwise choices in a product of ratings are independent. If x is fully idempotent its whole image h(x) is idempotent. For an abstract state z write σ(z) for its second component, which records the exact scalar b-image, and ρ(z) for its last component. The first coordinate can retain a separate source test. For an abstract monoid H take *all* its elements as a generating alphabet for its own Π₂ premises.

Suppose H is a finite submonoid of C×K×K satisfying the following conditions.

* H contains all diagonal images (c(s),b(s),b(s)).
* With a fixed scalar coordinate pair, H is closed under decreasing its rating component between the scalar b-image and the admitted rating.
* For every idempotent z=(c₀,b₀,R) in H and its projected internal Π₂ partners, H contains

      (c₀,b₀, R ∨ ⋁{R σ(z′) R : (z,z′) is a Π₂ pair over H}).

Then every stage state has its h-image in H. Induct on stages. A genuine internal Π₂ pair over an actual stage is sent to one over H by mapping every expansion letter to its admitted h-image. This is a fixed letter substitution, independent of any factorization of the source or target word. The last component of the actual update is at most the displayed join. It contains b₀ since all states are pointed. Generator replacement is therefore admitted by the downset condition; products and identity are admitted by the submonoid condition. This proof includes nonidempotent actual states retained unchanged. It puts no requirement on whether an abstract idempotent has a fully idempotent preimage.

There is a finite least such H. Start with the generated diagonal monoid and repeatedly close under products, allowed decreases and the displayed updates until no abstract tuple is added. Every intermediate monoid embeds by inclusion into every later monoid. A Π₂ pair on an earlier full alphabet remains a pair under the inclusion substitution. The construction is thus monotone, including the union over all earlier projected partners. A verified upper on each local Π₂ row suffices for checking a proposed H. All steps are effective given an oracle for the lower class. A further sound relaxation omits σ(z) from the representation and replaces σ(z′) by ρ(z′) on the right, since each rating contains its scalar.

For a finite deterministic partial action, take K to be the Boolean relations on a set Q of physical states, with join as union and product as relational composition. A corridor consisting of all states occurring on paths from i to j is a valid restriction: with both endpoints in the corridor, every intermediate point lies in it. The same holds for any strongly connected component. Thus both cropped actions define monoid morphisms. If c records the crop to C₀ and b the crop to the 1→2 corridor, a certificate eliminating every H-state whose c-component contains 0→0 and whose rating contains 1→2 proves the ordinary algorithm can never produce that pair. The scalar projection to both crops has size 2,482 on M3201 (C₀ size 8, corridor size 54) and 3,387 on M3965 (8 and 74). Recording additional old-core types that are true morphic scalar observations is also valid.

Correlations among effects of *one* target member may be retained by replacing Q with Qᵏ, and tracking the union of the k-fold actions for f∈F. This remains multiplicative. Treat an undefined transition as a move to an explicit absorbing sink when an exact non-transition is an observation. At k=|Q| the entire tuple of distinct states identifies a transformation, and its possible outputs identify the actual member set. At k=1 only individual transitions matter. Every certified H ruling out the requested transition is sufficient at its own chosen k. The open task is to exhibit such a closed H or discover an ordinary repair. The preceding theorem alone entails neither outcome.

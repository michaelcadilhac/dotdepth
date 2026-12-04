# Cyclic certificates need more than one Green J-class

The [cyclic rank rule](sigma4-cyclic-rank-certificates.md) produces, for a certificate `P→Q` at level `ℓ`, finite comparisons between `σhᵏ(P)` and `σhᵏ(Q)` at ranks tending to infinity. Assume the finite evaluating monoid `M` is aperiodic and that all stable generator values `ασ(i)` belong to one Green J-class `J`. If `ℓ≥3`, then the certified pair is diagonal. This restriction does not assume that the expansion `h` is primitive.

If a seed is empty then the common class is the class of the identity, which consists of just the identity in an aperiodic monoid. The conclusion is immediate. Otherwise choose `B≥1` bounding all literal seed lengths and put `L=4B`. Every raw factor of length `L` contains a full seed block, so its value is J-below or J-equivalent to a seed. Call such a factor bad when its value is strictly J-below `J`.

Each expanded letter `σhᵏ(i)` has value `ασ(i)∈J`. A length-`L` factor inside it has value at least `J`, because it is a factor of a word of value in `J`. It is therefore never bad. In `σhᵏ(P)` each bad window must cross a boundary between two top-level expanded letters of `P`. There are at most `(L−1)|P|` bad windows, with an analogous bound for `Q`. These bounds do not depend on rank.

## What the bounded bad windows determine

Record the ordered list of bad length-`L` windows with their literal contents, including whether successive windows overlap and the amount of overlap. Between their covered regions, record every uncovered gap literally if it has length less than `L`. For a longer gap keep its length-`L` prefix and suffix. Include the two exterior gaps in the same way. These data describe the full covered regions and the short gaps. They determine the values of the long gaps as follows.

Consider a clean gap `v` of length at least `L`. Partition it into full seed blocks, attaching any initial partial block to the first full block and any terminal partial block to the last. Its length guarantees at least two full seed blocks. Every piece contains a full seed and every adjacent pair of pieces has length at most `4B=L`. Each such piece or pair fits in a length-`L` window of the gap. A strictly lower value there would make that window bad. Therefore all piece values and adjacent pair values lie in `J`.

The whole product remains in `J`. Induct on the pieces. The current prefix product in `J` is L-equivalent to its last piece by finite Green stability. After right multiplication by the next piece, it is L-equivalent to the product of those two adjacent pieces and hence stays in `J`. The value of the gap is consequently R-equivalent to the value of its length-`L` prefix and L-equivalent to that of its length-`L` suffix, again by stability. Their H-class intersection is a singleton in an aperiodic monoid, so the recorded prefix and suffix determine it. Multiplying the values of the covered regions and the gaps now determines the value of the entire word.

Each possible record is defined, on the bounded-bad-window cases in question, by a Boolean `Σ₂` test of finite rank. Mark the prescribed starts of the finitely many bad windows and their literal bounded contents. Bounded overlaps, truncated gap lengths, and the specified bounded gap prefixes and suffixes use existential marks with universal adjacency constraints. The requirement of no extra bad windows is the complement of the `Σ₂` test for one more ordered bad start. There are finitely many records under the common bound for `P,Q`, and the finite family of tests separates them.

Since `Σ₃` includes the Boolean class `BΣ₂`, a sufficiently large rank of the cyclic comparison forces the two expanded words to have the same record. Their scalar values were stable with rank, so `ασ(P)=ασ(Q)`.

In particular a primitive growing expansion cannot certify an off-diagonal aperiodic pair at level three or above. Every stable letter value is a product containing every other stable letter value, after a common expansion power, so all are J-equivalent. The explicit [rank lift](sigma4-cyclic-rank-lift.md) uses several strata. The theorem leaves cyclic proofs with several classes open.

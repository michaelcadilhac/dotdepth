# A direct proof of the complete pair graph on M347

The four initial layers of the twelve-state partial transformations have
indices h=0,1,2,3. Write a state as 3h+i with i in {0,1,2}. Layers 0,1
are in the lower half and layers 2,3 in the upper. The row is h modulo 2.
On a surviving original path, e and f respectively set the half to upper
and lower, preserving the row. In the lower half c and d set the row to
1 and 0, respectively. In the upper half both have no effect. All other
letters preserve the layer. These instructions also define a total
four-state layer tracker on arbitrary words, including malformed ones.

For each choice of starting layer define a language L_h. A lift is an a
read while in the upper half. A drop is a b read while in row 1 in the
lower half. Accept if there is no lift, or if a drop occurs before the
first lift. A six-state total DFA tracks the layer until the first lift
or drop, and subsequently stays in a rejecting or accepting sink,
respectively. Every transient layer state also accepts.

Each L_h is Σ₃ on *all* words. With one free position x, being in the
upper half before x means that an earlier e has no intervening f, or
that the initial half is upper and there is no earlier f. This is Σ₂;
the symmetric lower description shows that both half predicates are
also Π₂. Consequently the existence of an upper a in a designated
interval is Σ₂. Likewise the existence of a lower d in an interval
is Σ₂. Both absence tests are Π₂, uniformly with interval endpoints
free. The no-lift branch is therefore Π₂. In the other branch guess
a lower b at y and require no earlier lift. To ensure row 1, guess an
earlier lower c at z and require no lower d strictly between z and y.
Alternatively start in row 1 and require no earlier lower d. The
half tests at selected markers may be taken in Π₂. All remaining
conditions are Π₂ after the existential guesses, giving Σ₃.

On any path from i=0 or 1 to 2 there must be a lift: before the first
lift, all letters send 0 and 1 into {0,1} or are undefined there.
A prior drop, if encountered, would already have killed this path,
since it is defined only at 2. Hence all such words are rejected by L_h.
Conversely a path starting at 2 which survives a lift must have had
a drop earlier. Prior to both events every letter either keeps 2 or
kills it, and every lift is undefined at 2. Thus L_h contains all words
having a surviving path starting at 2. These two statements concern
different source fibers and need no claim about arbitrary joint ratings.

From the exact input Π₂ relation, the first modified expansion has
1,355 elements and graph G of 1,131 pairs. The graph is reflexive and
multiplicative. Its sole direct idempotent defect pairs, grouped by the
starting layer, are

| h | Source e | Targets t |
|---|---:|---|
| 0 | 151 | 160, 225 |
| 1 | 315 | 218, 319 |
| 2 | 195 | 36, 240 |
| 3 | 331 | 233, 329 |

In every case e fixes only 3h+2, and each target has only a path from
3h or 3h+1 to 3h+2. The preceding argument separates all eight from
their respective source. The primitive-defect reduction now proves
that every genuine Σ₃ pair belongs to G. The opposite inclusion is
expansion soundness. This proves pair completeness already at the first
graph despite the genuine joint-rating enlargements in subsequent rounds.

The verifier reconstructs all twelve-state transformations, verifies
both directions of the lower-level Σ₂ relation using the same direct
finite cover argument as for M157, constructs the first expansion and
its eight defects, and checks every fiber against its complete six-state
DFA by direct reachability.

    python experiments/verify_sigma3_target_separator347.py proof-search/_archive/sigma3-347-target-base-positive.json.gz

The output is in sigma3-347-target-verification.json. For rank-guarded
lifts of M347, a defect between old fibers inherits this separator by
intersecting with gate avoidance. Thus if the only defects in a lifted
graph are the eight old ones, its upper conclusion too uses no Σ₃
saturation-completeness theorem.

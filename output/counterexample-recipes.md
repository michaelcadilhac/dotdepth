# Recipes for the early counterexamples

The linked JSON files encode partial transformations with `-1` for undefined. Generate from the identity by multiplying the listed maps on the right, in order, and number new values by breadth-first search. All compositions are left to right. The [database](counter-example-database.html) gives the complete pair lists where the finite certificate determines them.

## M31

Use states `0,1,2,q`, with `q=3` in [the JSON](counterexamples/m31.json). Let `a` decrement `1,2` and fix `q`, and `b` increment `0,1` and fix `q`. Let `c` send only `0` to `q`, and `d` send only `q` to `2`. The false scalar-insertion output is `aaa → cd`. With `B={a,b}`, the language `B* ∪ B*dA*` separates the source fiber from the target. For the infinite family replace `0,1,2` by `0,…,n`, let `d` send `q` to `n`, and use `a^(n+1) → cd`. [Witness derivation](pdf/trivial-pairs-counterexample.pdf)

## M43

Use six states and the four increasing partial maps in [the JSON](counterexamples/m43.json). The monoid can also be constructed as the transition monoid of the [minimal automaton](monoid-43-automaton.json). The elementary `SL`-sandwich graph has 159 pairs versus 167 genuine `Pol(SL)` pairs. The named witness in the proof is `bb → cbd`. [Finite certificate](trivial-pairs-incompleteness-certificate.json) · [Proof and larger-monoid construction](pdf/trivial-pairs-incompleteness.pdf)

## M60

Use six states and the five partial maps `a,b,c,d,e` in [the JSON](counterexamples/m60.json). They are increasing on their domains. The printed rule has 146 pairs after the first update and 154 after the second. Its eight false pairs are `bd → acd`, `aba → ac`, `abb → acb`, `abc → ce`, `abe → acb`, `bcb → ac`, `abbc → ce`, and `bcbd → acd`. [Saved graph comparison](full-expansion-search-status.json) · [Independent construction discussion](unified-research-handoff-2026-12-01.md#52-m60-first-coordinate-idempotence-is-insufficient-for-soundness)

## M138

Use the four increasing partial maps on states `0,…,9` in [the JSON](counterexamples/m138.json). The first two nontrivial formal expansions have sizes 1,566 and 588 with equal maximal-rating sets. The exact `Σ₂` graph has 1,050 pairs and the formal maximal-only graph has 986. The PDF gives a profinite witness for `bb → bbdbc`. [Proof](pdf/full-expansion-counterexample.pdf) · [Original finite verification](full-expansion-counterexample-verification.json)

## M211

Use the twelve-state action on `a,b,c,d,h,k` in [the JSON](counterexamples/m211.json). Its first four generators are the M43 action on the first six states and the identity on the second six. The generators `h,k` transfer between the layers as specified by their arrays. The pair `bbhk → cbdhk` is genuine at level `Σ₃` and absent from the elementary graph. The JSON lists the entire 32-pair difference between the certified first and exact final graphs. [Witness DAG](sigma2-incompleteness-certificate.json) · [Proof](pdf/sigma2-incompleteness.pdf)

## M9 and M10

The [M9 quotient](counterexamples/m9.json) uses three partial transformations on `0,1,2`. Let `r=α(c)` and `z=α(cc)`, the empty transformation. For the [M10 cover](counterexamples/m10.json), append the disjoint capped counter on states `3,4,5`. The generators `a,b` fix those states and `c` acts by `3→4→5→5`. Projection forgets the counter. The genuine quotient pair `r → z` lifts to a pair with counter values `1 → 1`, whose target is nonidempotent. The only candidate with an idempotent target has counter values `1 → 2`. The language of words with exactly one `c` separates that candidate. [Finite verification](idempotent-pair-lifting-verification.json) · [Proof](pdf/modified-expansion-sigma3.pdf)

## M157 and M347

For [M157](counterexamples/m157.json), use the four partial transformations on the ten states `0,…,9` in the listed order. Apply the mutual lower-pair premises to the fixed 677-state expansion described in the [obstruction note](sigma3-157-symmetric-stability-obstruction.md). This forces `87 → 91`, and the [direct separator](sigma3-157-target-separator.md) separates it.

For [M347](counterexamples/m347.json), use the six maps on the twelve states `0,…,11`, with state `3h+i` at layer `h` and local index `i`. The twelve-state action is also the old work action in the [strict selector reconstruction](strict-guarded-selector-rebuild.md#work-monitors). The joint rating and the original-alphabet profile test forcing `151 → 160` are in the [profile obstruction](sigma3-347-profile-obstruction.md). The [separators](sigma3-347-target-separators.md) give the exact first graph.

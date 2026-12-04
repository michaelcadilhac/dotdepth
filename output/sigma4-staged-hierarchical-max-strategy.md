# Bounded memory for maximizing hierarchical checks

Consider any finite acyclic perfect-information arena with h simple hierarchical S counters, numbered from highest to lowest. Values start at zero. On a step the chosen counter is incremented, reset, or checked and reset, and all lower counters are reset. Idle steps are also allowed. The payoff is the minimum checked value, with empty minimum ∞. Rejecting terminals lose. The arena and choice of moves do not test the counters. Terminal exits may additionally have priorities from 0 through r−1, smaller being better. Allow multiple starting requests, each with a prescribed worst priority. Each request starts with zero counters.

**Theorem.** Suppose each starting request admits a strategy satisfying its priority constraint and all checks at threshold

    K = r (k+1)^h.

Then all requests admit one strategy with at most 2^h (h+2) memory states, with initialization per request, preserving every priority constraint and guaranteeing all checks at k. The bound holds on arbitrary finite acyclic arenas without a width restriction. The tables may depend on the full arena. With no priority constraint take r=1. The dependence of K on r is necessary in general by the [ranked exit obstruction](sigma4-staged-ranked-exit-obstruction.md).

## Virtual credit

At a vertex use a label

    t = (p,x₁,…,x_h),   0 ≤ p < r,   0 ≤ x_i ≤ k.

It promises priority at most p. Each actual counter is at least its stored x_i. For a feasibility calculation, give counter i the following *virtual* initial credit

    B_i(t) = K                                      if x_i = k,
             p (k+1)^i + Σ_{j=1}^i x_j (k+1)^{i−j}  otherwise.

Call t feasible when from those virtual credits some unrestricted strategy ensures priority at most p, acceptance, and all checks at K. The virtual credits of unsaturated coordinates are strictly below K. Feasibility is monotone under componentwise increases in virtual credits together with a weakly larger priority bound, by replaying the old strategy with its old counters simulated privately. Each original request with its given priority and all x_i zero is feasible at its start.

From a feasible label choose the first move of a witnessing strategy, retaining all possible opponent moves. Any immediate check must be on a saturated coordinate, so its actual check succeeds. Update the stored x by the actual actions capped at k. The resulting label is feasible at the successor. Indeed on an increment the virtual value increases by at least one until it reaches K. Values above K are immaterial, so work with virtual counters capped at K. Higher counters have unchanged virtual values and all lower ones have just been reset to zero in the witnessing play. Their recomputed virtual values are nonnegative. A reset of the chosen counter also needs only a nonnegative new virtual value. On an idle move nothing changes. Thus the continuation of the witness suffices. This is exactly where the hierarchy is used.

## Compressing arrivals

Process vertices in topological order. At each vertex collect all arriving labels, including fresh requests. Partition by the subset of saturated counters. In one such class let u be the lexicographically least arriving tuple, priority first and highest counter next. Keep u for its identical arrivals. Partition the other arrivals by the first coordinate where they differ from u. In each part keep the common preceding coordinates, take the minimum at that differing coordinate, and replace all later coordinates by zero except for saturated counters, which remain k. Call this new tuple v.

The coordinates of v are componentwise at most those of every arrival in its part. Thus a new promise made at v respects each old priority and uses only actual credit available to every such history. Moreover v is feasible. Compare it to **u**, not to a member of its part. The differing coordinate strictly increases, and all earlier coordinates agree. At every unsaturated coordinate the corresponding mixed-radix prefix is unchanged or strictly larger. At saturated coordinates the virtual value remains K. Also the priority bound cannot get stricter than that of u. Monotonicity of feasibility proves the claim. Distinguishing the saturation sets before this argument is essential.

There are at most h+2 groups per saturation set. Store just a group index at the vertex. Its tuple and witness move are offline table data. On each edge the incoming group fixes an updated label and hence a unique group at the successor. Initialization uses the same grouping for starts. Induction guarantees the real lower bounds and original priority constraints on all plays. There is no dependence of memory size on the number of vertices, ranks or thresholds.

For a bounded-width chronological arena on a tape, these tables occupy only a fixed finite alphabet per column. This supplies the maximizing side of the [chronological reduction](sigma4-staged-positive-menu-synthesis.md#ranked-exits-in-the-chronological-strategy-problem) whenever the payoff already uses explicit hierarchical S actions. Applying it to arbitrary regular play costs additionally requires online resolution of those actions.

## General regular play costs

The additional resolution is available. [Vanden Boom, Theorem 2.8 and the preceding definition](https://www.cs.ox.ac.uk/files/5311/thesis%20final%202012.12.17.pdf#page=33) give an effective history-deterministic simple hierarchical S-automaton for any regular cost of finite plays. The exact quantifiers are in [§2.2.4, PDF pp. 36–37](https://www.cs.ox.ac.uk/files/5311/thesis%20final%202012.12.17.pdf#page=36). At a desired automaton threshold K, a single online resolver accepts at that threshold on every word whose S value exceeds a uniform sufficient bound.

Let Max resolve the monitor after each completed play letter. An original strategy forcing sufficiently high cost can use the same resolver on all its branches, by the preceding quantifiers and equivalence of costs. Apply the theorem on the monitored arena, with r=1, obtaining threshold k and bounded memory. Project away the monitor decisions, keeping the current monitor state as additional private memory. On each resulting play its chosen run certifies high S value and thus high original cost, uniformly as k grows. No strategy for the opponent was fixed, and the unbounded memory of the original resolver is absent from the final policy.

In particular an arena of constant width and bounded moves per tape column needs only one fixed finite advice alphabet for all the resulting Max decisions and memory updates. The tables may be filled separately for each tape and desired threshold. Correctness for arbitrary guesses is obtained by evaluating the actual resulting plays. This proves a uniform choice theorem for maximizing any regular finite-play cost on such arenas.

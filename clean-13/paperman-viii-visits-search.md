# Paperman VIII — what visits decide

The [indexed note](indexed/paperman-viii.pdf) decides whether **every finite visit of a given tuple has a realization**. It does so by replacing each list of positions by their disjoint union, including in attachments. This changes neither the possible choices nor the comparisons. It can change generation. The [examples with repeated positions](paperman-viii-downstream.md) distinguish those questions.

## One set of labellings per edge

[An alternative proof with one set per edge](paperman-viii-sets.md) dispenses with indexed copies. A tuple records one nonempty set \(F\) of labellings of the forest on each edge. A visit selects a labelling when it enters the forest and keeps it on all continuations at that level. At an idempotent premise and source \(h\), a middle \(m\in R(h)\) can give the strict enlargement
\[
                       F\longmapsto F\cup FmF .
\]
In the product over all \(m\in R(h)\) we get exactly \(FR(h)F\). Thus a single permitted middle per test still suffices.

In the alternative to §3, **the entire permission set** on a new edge is generated at the prescribed source, with the old tuple unchanged. The size of a largest factor of \(F\), already used in VIII, bounds the induction, the recursion on spelling languages and the rank in §6. There is no extra position to find. The list bound, the extension to arbitrary premises and the multiplication of rectangles disappear.

The cost is in §6. Even if \(F^2=F\), a value used by a branch need not be idempotent. We must ask for several readings of that branch to ensure that premise realizations can be multiplied. There is also a cost in the size of the finite monoids. Nested attachments lead to iterated power monoids. A reduction in the number of positions by itself gives no complexity improvement.

## Exact generation with the original multiplicities

[A separate extension](paperman-viii-exact.md) keeps the original \(D_B\). It asks for a tuple in \(D_B(x)\) as a condition on a vertex of the visit. Only a finite family of such conditions is needed for a fixed input. The extra work is to implement a merge inside the condition. A whole forest can then be traversed arbitrarily often, since its attachments are strictly below the old tree in height. More precisely, for any finite morphism \(\alpha\) and any original tuple \(b\), the algorithm computes
\[
                   \{\alpha(x)\mid b\in D_B(x)\}.
\]
Section 6 of the extension also decides whether a specified formal merge has an actual witness. Even the middle must match in this test.

This second direction addresses a stronger computational question. It adds distinguished constraints on the vertices and another induction parameter. Neither is needed to decide separation.

## Where the direct argument stops

A tempting shortcut is to visit only the root of a component of the middle forest and retain the entire component there. This would work given a simultaneous realization of that component. For an ordinary merge with just one forest root the resulting request can still contain the entire original forest. The ranking argument no longer gives the decrease it gets from following a particular finite visit. The extension with fixed generation conditions supplies a decrease specifically for merges inside those conditions.


## Checks and comparison

Each proposal was checked by a separate auditor who first attempted the central claims from the definitions, then reviewed the proposed proof.

- For the set formulation the key issue was multiplication of premise realizations. On each branch keep all readings with the same attachment occurrences and no greater costs at nonroot vertices. Factoring one of these readings gives two readings still on the list. Their realizations can be taken at the two prescribed premise roots. The labellings themselves need not be idempotent.
- For exact generation the key issue was recovering a genuine merge from a comparison. If the comparison gives \(v,z\), then at \(h=v^\omega\) the flanks \(e,f\) make \(emf\) a permitted middle. Idempotence gives \(e(emf)f=emf\). This recovers the output. Testing a specified middle itself requires the separate argument in §6 of the extension.

The auditor of the set formulation preferred it for the simpler attainment proof and the single measure. The student preferred the indexed proof because it makes multiplication in §6 pointwise. Both proofs still use the induction on finite visits. A useful next question is whether the set formulation admits a direct way to multiply the required realizations without first enlarging the visit.

Neither argument is assumed by the seven-page note.

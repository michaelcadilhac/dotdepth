# Directed extraction with overlapping token profiles

The [phase obstruction](sigma4-overlapping-gap-phase-obstruction.md) prevents reconstruction by one common FO theory from overlapping local action sets. A directed reconstruction can still work. The following sufficient test uses a single Green class in an observer of the **visible** colors. Hidden colors need neither a consistent labeling of the entire source nor recurrence. In particular it works when a target's visible skeleton is uniformly recurrent.

## Finite data and the conclusion

Fix r≥2, a finite observer α into M and a finite list of comparisons from one source to p≥1 targets. Use a finite source alphabet D and finite target alphabets C₁,…,Cₚ. Each letter denotes a specified ground word. Supply relations Rₕ⊆D×Cₕ of valid directed Σᵣ comparisons between the corresponding words. Write a(w) for the α-product of the denoted words. Let Γ be the connected components of the undirected union of these relations, starting with disjoint alphabets. Write λ for the projection to Γ. All denotations in a component agree on Boolean Σᵣ₋₁, by switching and inclusion.

Assume finite words xₙ over D and yₕ,ₙ over Cₕ of diverging lengths and fixed respective actions s,tₕ. Impose the following placement property for every fixed bound b and all sufficiently large n. Pick any at most b positions of xₙ. They have strictly ordered matches in each yₕ,ₙ along Rₕ, preserving adjacency of selected consecutive positions and any selected first and last positions. Extra adjacency is permitted across skipped positions. The matching may depend on the whole selection.

Form the following finite morphism β on Γ. Use three kinds of coordinates, each a finite powerset monoid with setwise multiplication.

* One coordinate for each h records all actions of Cₕ-letters projecting to the given color.
* One records the set of tuples (a(d),a(c₁),…,a(cₚ)) with λ(d) the given color and d Rₕ cₕ for all h.
* The last records the tuples (a(d),a(c₁),a(c′₁),…,a(cₚ),a(c′ₚ)) with two such matches for every h.

Use Green relations inside the image N=β(Γ*). Assume that for some L≥1 the images of **all** factors of lengths L through 4L of all λ(yₕ,ₙ) belong eventually to one J-class J of N. This is a finite list of tests for a given L. It holds if these factors at every fixed length eventually come from one uniformly recurrent infinite word. Indeed choose a factor of J-minimal image among its factors. Every sufficiently long factor contains it, hence has the same J-class.

**Theorem.** There are simultaneous ground terms of actions s,t₁,…,tₚ with the common term of action s below all the others at level r.

## Padding visible chunks

Use a vertex for every Γ-word of length L through 2L with image in J, and add a word representing each element of J. Put an edge u→v if β(uv) belongs to J. The class J is regular since two successive length-L factors and their product lie in it. Explicitly if a,b,ab are in one J-class, finite stability gives abc=a and dab=b for some c,d, hence abcdab=ab. Every element of that class is regular. The graph is strongly connected. Given a=β(u), b=β(v), write a=s′bt′ and choose a mutual inverse a′ of a. For c=a′s′ we have acbt′=a, so c, ac and cb belong to J.

At u put an initial idempotent pad Dᵤ=(u w)^ω where β(w) is a mutual inverse of β(u). Write eᵤ=β(Dᵤ), so eᵤβ(u)=β(u) and eᵤ is R-equivalent to β(u). Label the edge u→v by the departing word u. At every step replace each pad by the ω-power of a closed walk from that vertex visiting all edges, with the preceding pads at every vertex. All new pad images remain eᵤ. Indeed eᵤβ(u)eᵥ belongs to J by the edge check and R-equivalence. Successive products stay in J by finite stability, and a closed padded walk lies in the group of eᵤ. Its ω-power gives eᵤ.

Use r−1 steps. The [path padding lemma](sigma4-history-tour-transfer.md#a-padding-lemma-for-paths) gives Boolean Σᵣ₋₁ agreement of all parallel padded walks. Write Fᵤ for the final pad. Thus a chunk u can be replaced by Fᵤ u without changing its β-value. Any two sequences of adjacent chunks with the same initial and final vertices now agree on Boolean Σᵣ₋₁ after replacement. They are parallel padded walks followed by their common final chunk. This agreement passes to raw words by substituting one denotation per visible color, since each fixed test pulls back under substitution. A profinite substitution can equivalently be replaced, test by test, by finite representatives in its syntactic monoid.

For any one coordinate, any member of β(Fᵤ u) in that coordinate can be realized by a ground term over its tuple alphabet whose visible projection is FO-equivalent to Fᵤ u. At products choose contributing members. At H^ω a chosen member is available at arbitrarily long factorial lengths as a product of members from β(H). Pick a long such product, find two equal prefix actions and power the intervening nonempty loop to ω. The tuple action stays unchanged. By induction every factor has the visible FO theory of H, so the loop and the remaining flanks give the visible FO theory of H^ω in every aperiodic quotient. Each tuple gives literal componentwise Σᵣ comparisons, preserved by multiplication and ω-power. In raw Boolean Σᵣ₋₁ tests all component denotations may be replaced by the chosen representative per color. This proves simultaneous lifting even when different positions have different sets of allowed matches.

## Bounded selection with duplicate seams

Choose a fixed unit length K, a sufficiently large multiple of L. Inside a unit leave L letters at each end and allow cuts at multiples of L. Choose K large enough that for any sequence of action tuples in the last β coordinate, a nonempty interval S between allowable cuts has idempotent simultaneous product. This is the finite Ramsey argument coloring a pair of cutpoints by the product between them in M^(1+2p). Three equally colored pairs give an idempotent.

Partition a long xₙ into K-letter units and one final unit of length between K and 2K−1. Keep the final unit separately. Scan the remaining units from the left. The key of a unit is its literal D-word and the incoming prefix action in M in the original word. At the first unprocessed unit keep it and also the last later occurrence of its key if one exists. In that case skip everything between the two and treat their boundary as a seam. Resume after the last kept occurrence. Each key is processed at most once. Hence the number of selected letters is at most 2K·|D|^K·|M|+2K, independent of n. They include both ends, and only at a seam can there be an omitted interval.

Use the placement hypothesis once for this entire list. At a seam the two selected units have the same D-word U and the same incoming source action. Their matches in each target need not be equal. Apply Ramsey to the simultaneous products of U and its two matches in every target to write U=A S B, with S as above. Denote the two matched copies of S in target h by Sₕ and S′ₕ. These 1+2p words have identical visible spelling. Every displayed S-action is idempotent.

In the source replace the two units and the intervening omitted portion by A S^ω B. The action up to the end of the second unit is unchanged because its original incoming action equals that of the first, and the action of S is idempotent. This works at every seam in order. In each target retain the entire spelling, powering the two displayed S factors separately. Between them is a word Wₕ of length at least 2L, containing the tail of the first match, all skipped target letters and the head of the second match. Thus the seam comparison required is

    S^ω   ≤ᵣ   Sₕ^ω Wₕ (S′ₕ)^ω.

All portions outside the seams are matched letter by letter. Their positive lengths are at least L by the protected margins. Split them synchronously into chunks of length L through 2L, and similarly split S synchronously across all its copies. Split each Wₕ independently into chunks of those lengths. All target chunks and adjacent chunk pairs are in J before powering, by the hypothesis at lengths through 4L. Use the padding and simultaneous lifting above on each chunk, with the single-match coordinate outside seams, the double-match coordinate on S, and the individual target coordinate on Wₕ. All indicated actions are retained. In what follows letters standing for intervals mean their lifted ground versions.

## The directed comparison at a seam

We have S≤ᵣSₕ and S≤ᵣS′ₕ. The visible chunk sequences of Sₕ Wₕ S′ₕ and S have the same first and last vertices. Both follow graph paths since the former was a literal consecutive target interval and the latter is its initial copy. Thus

    S Wₕ S ≡_{BΣᵣ₋₁} Sₕ Wₕ S′ₕ ≡_{BΣᵣ₋₁} S.

No adjacency test between two consecutive copies of S is needed. Multiplying on both sides by S^ω and using aperiodic absorption gives S^ω Wₕ S^ω ≡_{BΣᵣ₋₁} S^ω. Polynomial insertion at S^ω now gives S^ω≤ᵣS^ω Wₕ S^ω. Replace the powered flanks upwards by Sₕ^ω and (S′ₕ)^ω. This proves the seam comparison, and multiplication proves the theorem. The source is identical for every target. All witness constructions are finite once suitable words and placements are given.

## Application to literal delimiters

Suppose the target points consist of streams of tokens #u$ with u ranging over fixed finite libraries of ground payloads. Formally each target is the image of an infinite profinite color word by its token substitution. Suppose a common source is below them at level r. Give the observer on payloads all actions needed for the framed product. For every source action s and subset of the disjoint union of the target libraries that has an actual common level-r predecessor of action s, assume one such **joint ground** predecessor is available. These are only finitely many hypotheses. They may also be taken as explicit smaller extraction problems.

The source has the stream syntax. Each violation has a Σ₂ test, by alphabet, two-letter marker order with a data-only gap, or incorrect endpoints. A bounded number of tokens is excluded by a universal upper bound on the marker count. For each infeasible pair of an action and a subset of targets, compactness gives finitely many Σᵣ tests such that every payload of that action satisfies one of the tests that fails at one member of the subset. Indeed these neighborhoods cover the compact action fiber. Take the union of the finite test lists for all infeasible pairs. Label each finite source payload by its action and the set of target colors satisfying every listed test true on it. That set has a joint predecessor of the given action, hence a supplied joint ground representative. Use these representatives as D, with eligibility given by the recorded set.

Any bounded selection of such source positions can be requested by naming token boundaries, imposing the positive payload tests true at each selected site and requiring any indicated adjacency and end conditions. This belongs to Σᵣ by marked products, empty gaps and restriction to data. For each fixed bound there are only finitely many requests. All requests seen on sufficiently late source approximants are true at the source limit and transfer to every target. On the target substitution each request means exactly an ordered placement in its profinite color word. This follows first for a finite sequence of profinite payloads by finite approximation and clopenness, then on all profinite color words by continuity. Thus sufficiently late simultaneous approximants satisfy the placement property. Discard any source labels with no match in a target, since the corresponding one-site request eventually excludes them.

In the visible J test use the stated ground representatives and eligible pairs. The theorem gives joint directed ground extraction, conditional on the finite payload problems. The construction allows the lower source to have no globally consistent decoration by the target colors. It does not preserve an arbitrary additional requirement on a target shared with a different source. It gives no unrestricted extraction theorem when visible J stability fails.

## Bounded exceptions to the Green condition

Here is a version allowing finitely many changes of recurrent regions. Call a position bad if it starts a factor of some fixed length d whose literal visible word belongs to a prescribed finite list. Assume the number of bad positions in the source is bounded and equals the number in each target. Delete the bad positions only for the purpose of identifying the stretches between them. Require the Green condition for each uninterrupted target stretch separately. The class may depend on the stretch but must be common across its p images, and bounded stretches need no condition. Initial and terminal stretches are included. This hypothesis refers to the original words, before selection or padding.

Include every bad source position and its complete identifying window in the bounded selection. Apply the duplicate-unit selection inside each source stretch, retaining short stretches literally, both neighboring positions at its ends whenever present, and the identifying windows already specified. Concretely one may reserve the first d letters of each stretch before running the selection on its remainder. If a bad position has no following stretch, the next bad position and its own window are already reserved. Thus a bounded total number of extra positions is used. Since all matched letters have identical visible colors, every marked bad position has a bad match. Equality of their total counts exhausts the target list in order. Adjacency of the selected boundary positions pins every intervening stretch. Empty stretches remain empty, and stretches shorter than the fixed cutoff are matched entirely.

Use the preceding proof separately inside each of the matched stretches, with the incoming action in the key computed from the start of that stretch. On any stretch too short to use the graph, retain every letter literally. The individual bad positions are compared along their supplied R edges. Multiplication gives the conclusion. In particular full uniform recurrence can be replaced by a finite ordered succession of regions when a bounded list of visible defects distinguishes their cuts.

## A lower-level alternative at one seam

The Green condition supplies a convenient sufficient interpolation at each duplicate seam. Here is another exact sufficient test for performing that step. Before padding, let e be the idempotent simultaneous tuple from S, and let wₕ be the action of the unmodified intervening word Wₕ. For each h independently suppose there are ground words Pₕ and Zₕ over Γ such that

    e belongs to the double-match coordinate of β(Pₕ),
    wₕ belongs to the individual h coordinate of β(Zₕ),
    Zₕ ≤ᵣ₋₁ Pₕ.

Then use P=P₁⋯Pₚ. Lift every Pᵢ at e simultaneously. Their concatenation is a common source of the desired seam action, with a left and right comparison for each target. For target h, form the middle by taking the left lifts for i<h, a lift of Zₕ at wₕ for i=h, and the right lifts for i>h. This word is below the common source at level r−1. Indeed the flanks agree on Boolean Σᵣ₋₁ with the corresponding source parts, and the middle comparison follows by visible substitution. Insert it between ω-powers of the common source and replace the exterior powers by the two respective target lifts. The additional left and right factors in the middle have the same idempotent actions as their adjacent powered flanks, so the target action is unchanged. This shows why the lower queries need no common chosen upper word.

At r=4 these tests on Γ are ordinary binary Σ₃ comparisons between regular fibers, with ground extraction by the [lower finite forest](sigma3-nested-variant-audit.md). The precondition can fail for a chosen seam. A separator for a failed lower test distinguishes the intervening visible word from every word realizing the simultaneous tuple. To rule out such a failure by selecting additional source positions would require control of the entire omitted visible interval. The bounded placement assumption alone provides no such control.

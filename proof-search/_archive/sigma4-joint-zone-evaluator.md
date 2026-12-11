# Four regular domains with visible binary zones

The [joint-zone evaluator](../../experiments/sigma4_joint_zones.py) takes four complete DFAs, in order `w,u,v1,v2`, for the relation `w ≤₃ u`, `u ≤₄ v1`, `u ≤₄ v2`. A single accepted tuple must have all three comparisons. Each domain must be contained in the supplied carrier `B₀* #₁ B₁* … #ₘ Bₘ*`. The literal markers are fresh and distinct and each zone alphabet has at most two letters. The evaluator verifies this promise by reachability on each DFA and the marker sequence.

## Running and replaying

From `dotdepth/experiments` run `python -m unittest -v test_sigma4_joint_zones`. For a query with two binary zones and a single marker use the following interface. Each DFA gives a tuple of alphabet symbols, a row of destination state numbers per state in that alphabet order, an initial state number and a set of final states.

```python
from sigma4_joint_zones import Answer, Domains, marked, verify_marked_path
from sigma4_zone_cover import binary_binder

roles = Domains(w, u, v1, v2)
zones, markers = ["ab", "ab"], ["#"]
answer = marked(roles, zones, markers, binary_binder())
if answer.answer is Answer.YES:
    assert verify_marked_path(roles, zones, markers, answer.path, binary_binder()) is Answer.YES
```

The result is three-valued. A definite positive gives a replayable path of simultaneous zone choices. A definite negative excludes every accepting path even if every unresolved local query were positive. An unknown path identifies an unresolved possible acceptance. Its individual zone verdicts indicate which lower calculations need more resources. `binary_binder(None)` removes the finite resource guards from the mathematical reference calculation. Its finite tables can grow very large. A path certificate is relative to independently recomputing the regular binders. It does not purport to supply explicit profinite terms.

## Exactness of the marked evaluation

At each stage a single boundary state records the four actual DFA states. From a given entry vector, choose all four exit states at once. Restrict each DFA to the current zone alphabet and to the specified entry and exit. Invoke one mixed binder on the resulting four languages. Only after this decision may the four literal marker transitions advance the vector. Definite and possible reachability are separate flags, so an unknown path cannot suppress a definite one. An unreachable or nonproductive component cannot occur on a successful path.

A genuine tuple factors at the unique literal markers. To transfer a zone test to the whole carrier, put it between the corresponding marked positions with the other zone alphabet guards. This remains at the given positive level by marked products, and all four domains obey the carrier. Clopenness of regular state tests fixes the actual boundary paths under the profinite limit. Conversely any accepting path of genuine mixed tuples combines by componentwise multiplication with the literal markers. Each binder supplies the same `u` for all three incident comparisons in that zone, hence their product has one global `u`. Reusing a boundary vector permits choosing a fresh suffix tuple because the prefix and suffix variables are disjoint and the regular constraints depend only on that vector.

## Compiling each binary binder

The [covering compiler](../../experiments/sigma4_zone_cover.py) handles a common finite word directly. If any domain is finite, a comparison with one of its points forces all four words to equal that point. Four infinite unary domains can use eventual residues with the same FO limit. For binary inputs choose a positive cap at least the length of every transient chain of every letter action in each DFA. For each common pair of capped exterior runs, the four new DFAs read the same alphabet of run pairs. A saturated run acts by the union of all possible long-run residues. Each DFA state after a prefix is the set of possible actual states. This yields the exact four regular skeletons, including when the recognizers have groups. [Binary cap and simultaneous replay](../sigma4-binary-arbitrary-monoid.md)

Upper comparisons become enriched Σ₃, and the lower comparison becomes enriched Σ₂. On these skeletons the token compilation asks one enriched Σ₃ noncoverability question. Write `T(X)=<X>` with two fresh symbols. The source is `T(U)⁺` and its three targets are `T(V1)⁺`, `T(V2)⁺` and `T(U)* T(W) T(U)*`. The token automata share the same transition construction. They track all-source tokens, the two all-upper conditions and the possibility of one distinguished lower token followed only by source tokens. The [mixed-to-covering proof](sigma4-sandwich-mixed-covering.md) uses the same polynomial inequality and quotient and product closure at these two enriched levels. Restriction of a gap test to the original alphabet can use a nonerasing relabeling of the two fresh markers followed by the alphabet guard.

The lower compiler builds the common action monoid of these four automata. The well-formed-word transfer takes its internal border idempotents **only** from images of nonempty words. A letter with borders `l,r` and center image `s` is represented by `(l,lsr,r)`, treating an exterior blank as the identity for evaluation. Adjacent nonblank borders must agree. The recognized output is determined by the outer borders and product. Merging duplicate letters with identical triples preserves the pure-order problem by letter relabeling in both directions, choosing one representative on the return map. This uses the separate [Place–Zeitoun successor transfer, Theorem 4.12 and Proposition 6.2](https://www.labri.fr/perso/tplace/Files/succjournal.pdf#page=15).

If a triple occurs in a well-formed word of one of the four domains, the corresponding accepting product has the form `x(lsr)y`, where an exterior blank forces the adjacent context to be empty. The compiler drops a triple if even this necessary condition fails for at least one domain. A single common-source Σ₃ star has the same letter support on all four arms, so every removed letter is absent on all its witnesses. The restriction preserves the joint query. The remaining letter-content quotient is formed over reachable states.

The [local Σ₃ implementation](../../experiments/sigma3_saturation.py) supplies one joint rating at one accepted anchor. To certify the query, one such rating must meet **all three** target acceptance sets. A completed negative requires both a stable table and exhaustive subset processing. The diagonal-seed correctness argument is the [independent two-forest proof](sigma3-nested-variant-profinite-proof.md) and [its audit](sigma3-nested-variant-audit.md). A table overflow or incomplete negative is unresolved in bounded mode. In unbounded mode the compiler doubles table and round guards and increases the subset allowance up to the entire finite image. These successive finite stages eventually suffice for any fixed finite table. This is an exact algorithm on the stated carrier, with no useful general complexity estimate.

## What the recurrence test rules out

`synchronized_tokens` accepts only the calculus starting with one simultaneous binder over a binary payload and one shared literal `#`. Take the empty tuple and close under componentwise products and powers. The finite boundary graph computes exactly this calculus given complete binders. A positive simultaneous power on any actual tuple has the same finite actions as a suitable finite repetition, so allowing a joint ω-power adds no new acceptance. An unrestricted profinite comparison need not respect this synchronization.

On the four codewords `#aa,#ab,#ba,#bb`, a single legal token is finite and therefore forced equal at all ports. Invalid complete tokens cannot be repaired by concatenating further complete tokens. Thus the synchronized calculus can only read the same valid stream on every port, even after unbounded iteration. The [aperiodic counterexample](sigma4-recurrent-mixed-registers.md) gives an actual comparison of distinct accepted and rejected code streams. The [executable test](../../experiments/test_sigma4_joint_zones.py) computes the seven-state gate's distinct endpoint actions, obtains a negative answer for that synchronized calculus and a positive answer for its diagonal control. The same suite checks the crossing example, all 1,296 choices from six finite languages, binary cycle residues, path validation, lower covering and an incomplete infinite query.

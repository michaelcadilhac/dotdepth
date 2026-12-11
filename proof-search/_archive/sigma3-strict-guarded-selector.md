# A guarded selector that forces old value 160 at its connector

The 3,201-element twelve-letter monoid has a genuine pair (154,2129) absent from its entire second graph. At every update the old-work cut that provides M3965's third-round repair is impossible, even with arbitrary work factorizations or surrounding context. The companion [all-stage argument](sigma3-strict-selector-terminal-induction.md) treats the remaining cross-boundary presentations and excludes this pair from the terminal graph.

## Construction and positivity

Use the [M3965 selector](../sigma3-three-round-selector.md), changing only the 3→4 connector of the h interval. It now requires B, defined on old M347 by w(0)=2. Its unique old value is 160. The [literal generator and checker](../../experiments/sigma3_strict_guarded_selector347.py) build the [12-generator input](research-cache/347-strict-guarded-selector/input.pkl) and [design report](research-cache/347-strict-guarded-selector/design-verification.json). The generated partial transformations act on 66 states, all 3,201 elements are aperiodic and the multiplication table has 10,246,401 entries. The old 347-element copy and the 352-element work submonoid both have two-sided-ideal complements. Only the embedded old 160, with full scalar index 248, can open the connector.

From old E₂ element 98 take original-alphabet Σ₃ witnesses w₀≤w₁,w₂ with scalar values 28,151,160. Write L=(uv)^ω and R=L u L, so L≤Σ₂R. Define Vᵢ=(p R o)(h wᵢ o)(q R o) and U=(p L o)(h w₂ o)(q L o). Since w₂≤Σ₂w₀, we have U≤Σ₂V₀. Also V₀≤Σ₃V₁,V₂. The polynomial-closure inequality and multiplication give

    V₀^(ω+1) ≤Σ₃ V₀^ω U V₀^ω ≤Σ₃ V₁^ω U V₂^ω.

The source is 154, the partial identity on {0}. The target is 2129, the arrow 1→2. The outside idempotents 59 and 1820 fix {0,1} and {0,2} respectively. The old 166 middle used by M3965 produces an empty path here. The [second-graph certificate](research-cache/347-strict-guarded-selector/second-gap-verification.json) verifies the hypotheses of the complete [second-graph exclusion](../sigma3-three-round-selector.md). It checks 507,162 relaxed scalar sandwiches and 184,771 first-rating sandwiches. The two-path reachability test has 370 reached states and zero post-crossing states, and no marked edge lies on a cycle.

## All rounds exclude a visible old-work connector

Let Eᵢ be any formal stage on this input. Every word at the work scalar 248 uses old letters only. For the full Eᵢ alphabet this means every one of its letters has old scalar, since the non-old part is a two-sided ideal. Internal Π₂ comparisons preserve alphabet content, so every Π₂ source paired to 248 lies in the same old part. The exact face restriction identifies that part with Eᵢ(M347), including its ratings and internal comparisons.

At stage zero no scalar opens both outer work loops. At old stage one no rating has both an A value fixing old state 2 and a B value. From old stage two onward the actual 1,611-element expansion is fixed as a set. Exactly six of its ratings have both properties, at indices 98, 192, 277, 444, 493 and 495. All six Π₂ rows omit old 160, as certified by the [old rows](sigma3-rigid-package347-verification.json). Consequently for every i, no actual work rating k whose members sustain the 1 and 2 loops has 248 in its own projected Π₂ row. This applies to every factorization within the work interval.

There is also a context-independent consequence over the expansion alphabet. For every joint work rating k, the absence of the pair gives a Σ₂ language containing *all* words projecting to 248 and avoiding every word evaluating to k. Indeed this is the complement of a Π₂ separator between the k fiber and the inverse image of 248. Intersect these finitely many languages and the condition that all letters have work scalar, obtaining Kᵢ. If no joint rating exists, take just the work-alphabet condition. In either case Kᵢ contains every word projecting to 248 and excludes every joint work-rating fiber.

All stages retain the singleton diagonal letters h and o because their individual scalars are nonidempotent. On the full Eᵢ alphabet let

    Jᵢ = Eᵢ* h Kᵢ o Eᵢ*.

This language is in Σ₂. A profinite Eᵢ word V whose rate contains one action staying in C₁ and another staying in C₂ cannot lie in the closure of Jᵢ. For a finite word at that rate with the indicated factorization, use each of its two rating members along the full factorization. The paths stay in their respective strongly connected components throughout. The literal h entry and o exit then require the central work rating to support both outer loops, contradicting Kᵢ. Finite recognition and closure give the profinite case.

Thus for any internal comparison Z≤Σ₂V at such a joint state, Z avoids Jᵢ, irrespective of context on either side. If a target witness displays even one successful old-160 bridge as singleton h, followed by any sequence of work letters projecting to 248, followed by singleton o, that comparison is impossible. The same test applies after any simultaneous substitution of the Eᵢ letters by words of identical Eᵢ value, because it preserves the comparison and its evaluations. A surviving bridge presentation would have to hide a boundary of its successful h…o interval.

The [full induction](sigma3-strict-selector-terminal-induction.md) supplies a dominating substitution and rules out the hidden-boundary possibility. Its [finite geometric checks](research-cache/347-strict-guarded-selector/terminal-geometry-verification.json) cover every idempotent and all relevant context/profile combinations.

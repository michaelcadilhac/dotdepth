# A compulsory old joint rating at a single gate occurrence

The ten-letter input M2684 has a true Σ₃ pair (594,870). The only possible genuinely comparable idempotents that stabilize its target are 366 on the left and 1717 on the right. **No first-expansion rating over 594 contains both.** The obstruction concerns a single central gate occurrence that has to run simultaneously on the two exterior circuits. The target moves through a separate sequence of states 1→3→4→2. Its surviving path never visits the source state 0.

The [generator and finite checks](../../experiments/sigma3_late_selector347.py) build the [literal input](research-cache/347-late-selector/input.pkl) and [design verification](research-cache/347-late-selector/design-verification.json). The [first-pair certificate](sigma3-selector-first-pair-gap.md) additionally excludes the individual target from the entire first graph, including product repairs. Later stages and the stopping graph are open.

## Three operations on five outer states

The six working letters are the original M347 letters a…f. They are undefined on the outer states. The three entries p,q,h move outer states to typed deterministic workspaces. The common exit o returns to an outer state. Thus a successful outer-to-outer word is a string of complete entry–work–exit intervals. Let W be the gate-free work word within one interval.

* A p interval acts as the arrow 1→3 if W belongs to (ab)*. Otherwise it acts as the identity on {0,1,2}.
* A q interval acts as the arrow 4→2 if W belongs to (ab)*. Otherwise it acts as the identity on {0,1,2}.
* An h interval always fixes 0 and sends 3 to 4. It also fixes 1 precisely if the M347 value of W sends old state 2 to 2 (predicate A). It fixes 2 precisely if that value sends old state 0 to 2 (predicate B). The predicates are disjoint.

All unlisted transitions of these macro actions are undefined. The generator script uses minimal deterministic monitors for the two old predicates. It certifies the exact external actions for **all** gate-free inputs. Every complete macro preserves the isolated outer state 0 or is undefined there. On the other states, it can only stay put or advance along 1→3→4→2. A closed run containing a gate can be rotated into a run of complete macros on the outer states, where there are no cycles of length greater than one. The gate-free actions are aperiodic as well. Finite stabilization was also checked for every input element.

## A true target

The sound old E₂(M347) rating at index 98 is (28,{28,151,160}). Choose its simultaneous original-alphabet Σ₃ witnesses w₀≤w₁,w₂ with the three scalar evaluations 28,151,160. Old 28 is empty, 151 fixes only old state 2, and 160 sends old state 0 to 2. Thus h w₀ o, h w₁ o, h w₂ o have values 147,53,876, with the three h outcomes described above.

Put L=(ab)^ω and R=L a L. Alphabetic insertion gives L ≤Σ₂ R. The alternating-word monitor accepts L and rejects R. Write

    Kᵢ = h wᵢ o
    V = (p R o) K₀ (q R o)         U = (p L o) K₀ (q L o)
    V₁ = (p R o) K₁ (q R o)        V₂ = (p R o) K₂ (q R o).

The comparisons U ≤Σ₂ V and V ≤Σ₃ V₁,V₂ hold on the ten-letter alphabet. The polynomial-closure inequality gives V^ω ≤Σ₃ V^ω U V^ω ≤Σ₃ V₁^ω U V₂^ω. Its source is 594, the partial identity at 0. Its target is 870, the arrow 1→2. V₁^ω is 366, the identity on {0,1}, and V₂^ω is 1717, the identity on {0,2}.

The only scalar idempotents left-fixing 870 are 0,142,366; those right-fixing it are 0,142,1717. Here scalar 0 is the global identity. Every word at 594 contains h and all words at 0 or 142 avoid h. Alphabet tests therefore exclude 0 and 142 as Σ₃ targets of 594. This proves uniqueness of both outside stabilizers without a new oracle.

## Why a common first rating cannot exist

Suppose a first rating over 594 had a member fixing outer 1 and another member fixing outer 2. Write it as a product of the actual first-stage generators. At a nonidempotent scalar the generator is a singleton. At an idempotent scalar e its targets are of the form e r e, allowing r=e for the original target. Choose a literal word Wᵢ at each scalar factor. The product W₁…Wₖ has scalar 594 and therefore contains h.

Each successful path fixing outer 1 must be at outer 1 at every complete macro boundary. Leaving it irreversibly advances along the outer chain. Each path fixing outer 2 likewise stays at 2 at all complete macro boundaries. In particular no single literal complete h w o interval can occur in two successful total words at corresponding factorizations with one path on each circuit: w would have to satisfy both A and B.

No idempotent scalar factor admitting an h-containing representative can occur in the alleged common rating. In both of its chosen target factors, realize the initial e of e r e by repetitions of this same representative. The two total target words still admit their respective closed paths. A sufficiently long repetition of the representative has a complete h w o interval inside it. Indeed the word repeated on a live closed path must return from its h entry before the next h. This contradicts the preceding observation.

Choose an occurrence of h in W₁…Wₖ. It belongs to a nonidempotent singleton factor; both target words can use this same literal factor. Follow the marked h to the first exit o in the concatenation of the Wᵢ. If the exit is in the same factor we immediately obtain a common literal interval, which is impossible. Otherwise, use the fixed suffix after h in its singleton factor. At the factor containing the exit use its fixed prefix before o. This is possible even for an idempotent factor, by realizing its initial e by Wᵢ on both target paths. All intervening complete scalar factors have gate-free representatives.

Every gate-free scalar has rank at least 11. Any scalar with a gate has rank at most 5. Thus the intervening factors have exclusively gate-free fibers. Their Π₂ partners can be chosen gate-free since the gate-free alphabet condition is in BΣ₁. The gate-free input submonoid, of size 355, maps onto M347 under the six original letters. On each intervening first-stage generator its projected rating is dominated by the corresponding M347 first generator. For an idempotent factor, project the Π₂ comparison over the restricted alphabet, and use the sandwich at the projected idempotent. A singleton factor is dominated by the first generator above its projection. The common literal suffix and prefix are also dominated by old first-stage products. Multiplication therefore gives a **single old M347 first rating** containing both the projected work-word outcomes at the marked h. The two closed paths require an A outcome and a B outcome. The finite old first-stage table has no rating meeting both. This contradiction proves the assertion.

## After the first stage

Among the 1,611 actual old terminal M347 ratings there are exactly six meeting both predicates, at indices 98,192,277,444,493,495, all rooted at 28. Their only A and B members are respectively 151 and 160. For **every** one of the six, the certified internal projected Π₂ row contains 151 and omits 160, the sole B element. Thus changing the old joint core rating does not restore its missing B self-pair. Outer gate ratings, products or other projected middles may still give a repair, so this finite fact does not prove a stopped omission.

The input table has 7,203,856 entries and 68,126 reachable element/content pairs. A targeted screen should test the individual target and the two individual stabilizers first, then common ratings after the first expansion. Run a whole-input saturation only if the resulting candidate justifies its higher cost.

## Conditional connector and first-graph outcomes

A stronger version, M3078, makes the h-interval connector 3→4 available only when its work word satisfies B (the unique old M347 scalar 160). The other transitions are unchanged. In its true comparison take U=(p L o) K₂ (q L o) in place of the old U with K₀. This still gives U ≤Σ₂ V: from w₀ ≤Σ₃ w₂ one has w₂ ≤Σ₂ w₀ since Π₂⊆Σ₃, and the other factors use L ≤Σ₂ R. The resulting true pair is (147,2122). The unique left and right genuinely comparable idempotent stabilizers are 53 and 1857. This version requires a B work word at the one central crossing interval and at every subsequent h interval on any successful 1→2 run. The same marked-cut proof excludes a common first rating.

The [conditional input](research-cache/347-late-selector/conditional/input.pkl) has 3,078 elements, 66 states, 9,474,084 table entries and 67,879 reachable scalar/content pairs. Its [finite checks](research-cache/347-late-selector/conditional/design-verification.json) verify the three macro values and both unique outside stabilizers.

**Both individual targets are now excluded from the entire first graph.** The [first-pair proof](sigma3-selector-first-pair-gap.md) treats all products of initial elementary steps and checks 573,937 and 677,388 relaxed sandwiches. Later graphs and terminal outcomes are open. M3078 is the more targeted case for subsequent rounds because retaining the same core scalar in the changed middle can no longer traverse its connector.

# A guarded ideal certificate for pairs

Let α map words over A onto a finite monoid M. Suppose B is a subalphabet, N=α(B*) is an embedded submonoid, and α⁻¹(N)=B*. Its complement I is an ideal. Let R be a sound multiplicative relation on M containing the diagonal. Assume it contains every Σ₃ pair on N for the morphism from B*. Write R(e)={u:(e,u)∈R}. Suppose every idempotent e∈I satisfies

    R(e) r R(e) ⊆ R(e) whenever (r,e) is a Σ₂ pair of M.

Then R contains every Σ₃ pair of M. This certificate for individual inputs uses completeness of pointed PBPol(AT) saturation as its reference theorem.

## Proof

Use the S and U rules of pointed PBPol(AT) saturation with exact letter content b. An S point (s,b,F) has F⊆R(s). A U point (r,b,H) has F⊆R(e) for every inner point (e,F) of H. Prove these two assertions simultaneously over finite derivations, with downward closure understood.

Two auxiliary invariants hold independently of R. First, all first coordinates, including inner first coordinates, are images of words of content b. This follows by multiplication for the product rule and by equality of the three contents in each sandwich rule. Second, project an inner family H to its set Q of first coordinates. There is a pointed Pol(AT) rating at (r,b) containing Q. Initialization and products commute with projection. In the nested rule, projection of an idempotent inner family is idempotent, and projection of the middle S family is a subset of α(words of content b). Thus the projected conclusion is contained in the Pol(AT) alphabetic sandwich at r. Equivalently, if the chosen family is below a larger available rating, one may take its idempotent power before applying the sandwich. The auxiliary invariant implies (r,e) is a Σ₂ pair for each e in Q.

For the simultaneous assertions, the initial points use the diagonal. All S and U products use multiplicativity of R. In a nested U sandwich, each output rating is a product of an inner rating, a middle S rating and an inner rating. All three are bounded by the inductive assertions, so the product is bounded in the fiber of its product root. Downward closure and taking powers preserve these bounds.

For an S conclusion of the PBPol rule let (e,F) be the chosen inner idempotent of a U point rooted at r, allowing an idempotent subrating. The conclusion has rating F{1,r}F. If b contains a letter outside B, then e∈I. The hypotheses give FrF⊆R(e), and FF=F⊆R(e). If b⊆B, every contributing premise has content contained in B, since product combines contents by union and sandwiches use equal contents. This derivation is therefore an old-alphabet derivation under the embedded multiplication. Its conclusion consists of Σ₃ pairs on N by soundness, and those pairs lie in R by hypothesis. This completes the induction. Reference saturation completeness gives the claimed upper bound.

## M1088 and M1140

The checker in experiments/verify_sigma3_guarded_ideal.py reconstructs the first graph by closing all individual diagonal updates under multiplication. This is equivalent to taking the graph of the generated pointed ratings because choosing a member of each factor produces exactly its individual graph products. The checker verifies the guard on every product, all old products and original generators against M347, aperiodicity of the input, equality of the old graph with its certified 1,131-pair upper family, and every required sandwich. All 27 new idempotents pass on each input. There are 459,669 distinct final multiplication checks for M1088 and 608,145 for M1140. The first graphs have 4,696 and 4,764 pairs respectively. The base Σ₂ input to the checker must separately be certified by the projected positive and upper verifiers. No source-expansion halt certificate is needed for graph equality: every later graph is sound and contains the first graph by downset monotonicity.

The computations give no conclusion about equality of full rating families. Rank-two gates in either of these inputs may create later undominated cyclic joint ratings without affecting exactness of their first graph.

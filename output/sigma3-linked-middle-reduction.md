# A missing pair with two idempotent target stabilizers

Let α:A*→M be onto a finite monoid, and write W=Σ₃ and V=Π₂. Let G⊆M² contain the diagonal and be closed under coordinatewise product. A finite lift is a morphism β:A*→N onto a finite monoid with α=πβ. The lift may recognize languages above BΣ₂. Write n ≼ m for the existence of original-alphabet profinite words u≤_W v with β(u)=n and β(v)=m. This relation need not be transitive.

**Linked middle lemma.** If G omits a W-pair of α, then for every finite lift there are n,f,y,g∈N such that

    n²=n,  f²=f,  g²=g,  fy=y=yg,
    n ≼ f,  n ≼ y,  n ≼ g,
    (πn,πf),(πn,πg)∈G,     (πn,πy)∉G.

The three displayed comparisons have matching cuts in one target factorization. In particular (πn,πy) is itself a genuinely omitted W-pair. The new missing pair can differ from the original pair.

**Proof.** For a profinite source u its height is the least h for which a sequence of finite approximants converges to u with β-factorization forests of height at most h. A uniform height exists by Simon's theorem. For a missed W-pair choose witnesses u≤_W v minimizing the source height over *all* missing pairs. Height zero is impossible because the singleton languages of leaves (including ε) belong to W. After taking a subsequence, a bounded number of root children would have a fixed value. Their individual convergent subsequences have smaller height, and factor transfer for the polynomially closed class W splits v into the same finite number of factors above them. Minimality and multiplication would put the original pair in G.

Thus a subsequence of the witnessing forests has unbounded homogeneous root arity. Take it with arity tending to infinity and all root children of the same idempotent N-image n. Fix L so large that every coloring of pairs among L+1 cuts with |N| colors has four homogeneous cuts. Retain the first and last L children and group the central nonempty string into one factor. Pass to a convergent subsequence and transfer this fixed factorization to v. Every retained outside factor has smaller height in the source. Its target scalar is therefore G-paired to πn. A product of any consecutive target factors has an original-alphabet W comparison from the product of their matched source factors, whose N-image is n.

On each side color each pair of cuts i<j by the N-product of the intervening target factors. Select four homogeneous cuts i₀<i₁<i₂<i₃ in the left window and j₀<j₁<j₂<j₃ in the right window. Write f,g for their respective colors. Decomposing an interval at the middle homogeneous cut gives f²=f and g²=g. Split the target into five literal intervals at cuts i₁,i₂,j₁,j₂. Their respective products are

    p, f, y, g, z.

The first ends with a complete f interval, the center starts with an f interval and ends with a g interval, and the last starts with a g interval. Consequently pf=p, fy=y=yg, gz=z. Every one of these intervals is nonempty in the sequence of factors, and all their contiguous products have actual W-comparable matched source intervals. In particular this gives the three asserted comparisons. The outside intervals p,f,g,z use only a bounded number of retained smaller-height children. All four scalar targets are G-paired to πn. If (πn,πy) were also in G, multiplying the five would contradict the original omission. This proves the lemma, without aperiodicity of M or any upper-level saturation-completeness theorem.

**Consequence for the exact stopping rule.** Let E be a terminal expansion for the replacement/all-elements/full-idempotence rule and G its graph. Choose any morphism λ:A*→E with πλ=α. There is always such a lift, by choosing an E-letter above each given original letter. Use N=im λ in the lemma. The idempotent n=(e,F) is a full idempotent in E. From n ≼ y, substitute λ(a), treated as a single letter of the full E alphabet, for each original letter a. Inverse morphism closure transfers the W inequality and in particular the V inequality, so πy∈P_E(n). If both πf and πg are in F then

    πy = (πf)(πy)(πg) ∈ F P_E(n) F.

The actual update of n belongs to the next generated stage, whose downset equals the stopped one. Its scalar target πy is therefore in G(e), a contradiction. Thus for every lift a genuine failure has a linked middle for which at least one of the two typed idempotent stabilizers projects outside F. This inference uses downset equality once and requires neither pointwise stability nor fixed maximal representatives.

**A finite joint screen.** Assume finite Σ₂ covers for every (α,alphabet) fiber, where each cover piece at target r and exact content B has image inside one listed Q rooted at (r,B). This is the lower-level cover hypothesis used in sigma3-joint-base-forest-proof.md. Choose a finite BΣ₂ morphism η recognizing all cover languages and the alphabet morphism. Apply the lemma to β=(α,η). Since every η-fiber and its complement are in W, the matched factors with scalar images e=πn, a=πf, t=πy, b=πg have the same η-image p. There is one cover piece for the (t,B)-fiber containing the entire η-fiber p: take a finite word mapping to (t,p), use a piece covering it, and use recognition by η. Hence e,a,t,b belong to a single listed Q *rooted at the omitted target t itself*. We have

    e²=e,  a²=a,  b²=b,  at=t=tb,
    a,b ∈ Q∩G(e),  e∈Q,  t∉G(e).

Any independent upper bound on W-pairs may also be imposed on (e,t), (e,a) and (e,b). The latter two are already sound when G is the graph of a sound expansion. If every surviving (e,t) has a Σ₃ separator, G is complete for pairs. An exact graph or a terminal-stage premise is unnecessary for this sufficient test. Every survivor is also a survivor of the older square-pruned joint test with the same upper on (e,t): a,b are idempotents of its initial support at root t and survive each pruning step, and atb=t.

The checker is experiments/sigma3_linked_middle_filter.py. The added filter leaves 0 candidates on M157 and all 8 known false candidates on M347 (both with the bidirectional base bound). Its necessity for genuinely missing pairs does not establish that the stopped algorithm excludes every candidate. Independent mutual Σ₂/Π₂ pairhood is only a usable outer approximation to the stronger W comparisons.

**First open inference.** At a genuine omitted middle the outside idempotents come from smaller-height source factors, with a specific comparison sharing the marked central cut. There is no proof that an ordinary terminal run provides one lift and one rate containing both projected stabilizers of every such cut. The ordinary update implication above is one-way. Independent choices of profinite comparison witnesses at two ends, or equality of all BΣ₂ profiles of those witnesses, do not provide this common rate.

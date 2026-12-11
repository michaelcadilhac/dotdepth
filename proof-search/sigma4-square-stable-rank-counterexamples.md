# Unbounded witness rank in the variety x²=x³

At every fixed level j≥2, there are true directed Σⱼ pairs on finite monoids satisfying `x²=x³` whose lower ω witnesses require arbitrarily large ω nesting depth. Each exhibited pair has explicit ω witnesses. This rules out a fixed depth cap for the positive search even in the indicated variety. It does not by itself exclude unbounded certificate search or give a pair without ω witnesses.

## Closure under tests on complete gaps

A regular language L has syntactic monoid in the variety exactly when, in every context, replacing `v²` by `v³` preserves membership. This property is closed under Boolean operations and inverse word morphisms. It also holds for tests of the first symbol, emptiness, and the occurrence of a specified literal factor of length at most two. In a square and a cube the same adjacent pairs occur, including the pair across a copy boundary.

Let D be a set of delimiter letters disjoint from a data alphabet A. Suppose L over A has the identity. Consider the language on `A∪D` testing whether some consecutive delimiters of selected types enclose a gap in L. One may also test the gap following the final delimiter. Each of these languages has the identity. If v contains a delimiter, the two seam copies in `v³` give exactly the same types and data gaps as the one seam in `v²`. All internal and exterior gaps give the same answers. If v contains no delimiter, the change occurs inside a single data gap, where the identity for L applies. A test permitting all marker types is a finite union of the typed tests. Taking complements gives universal guards on the data gaps of complete streams.

## Strict comparisons at every level

For j=2 take `q₂=(ab)^ω` and `p₂=q₂ a q₂`. The polynomial inequality gives `q₂≤₂p₂`, because `a≤₁q₂`. Let F₂ be the language containing the factor `aa`, and E₂ its complement. The comparison goes from E₂ to F₂, and F₂ belongs to Σ₂. Both syntactic monoids satisfy the identity.

Given `qⱼ≤ⱼpⱼ` from Eⱼ into Fⱼ, with Eⱼ the complement of Fⱼ, add a fresh marker # and set

    qⱼ₊₁ = (#pⱼ)^ω,
    pⱼ₊₁ = qⱼ₊₁ (#qⱼ) qⱼ₊₁.

Let Fⱼ₊₁ test whether some complete token starting at # has payload in Eⱼ, allowing the final token. Then `qⱼ₊₁≤ⱼ₊₁pⱼ₊₁` by the polynomial inequality. The lower point has only payloads of the theory of pⱼ, and the upper has the inserted qⱼ payload. Equivalently check the indicated marked-product test on their factorial approximants. Since `Eⱼ∈Πⱼ`, the token test belongs to Σⱼ₊₁ and excludes the reverse comparison. The gap closure above gives `x²=x³` for Fⱼ₊₁ and its complement Eⱼ₊₁. This supplies a strict gate at every fixed level within the variety.

## Forcing arbitrarily deep source witnesses

Fix j and one such disjoint positive pair E,F as a skeleton language pair and as initial payload domains. For a larger layer take a fresh marker `#_b` for each skeleton letter b. A nonempty stream starts in a marker, and each marker starts a token whose data gap extends to the next marker or the end. The skeleton is obtained by `#_b↦b` and data erasure. The new source has skeleton in E and every complete payload in the previous source language. The target has skeleton in F and every payload in the previous target language. These languages are regular. The common syntactic observer can be chosen in `x²=x³`: the skeleton condition is an inverse morphism, syntax only needs the initial symbol and nonemptiness, and the payload requirement is a Boolean combination of the complete-gap tests. The common reachable product of the two syntactic monoids still satisfies the identity.

The genuine Σⱼ comparison follows by a fixed substitution of lower payload witnesses in the two skeletons, then replacement of every upper-side payload by its Σⱼ upper witness. Multiplication and continuity preserve both comparisons. The new pair again has explicit ω witnesses and disjoint regular domains.

Any lower term T for a genuine directed comparison of these domains has an infinite skeleton, by projection and isolation of finite words at level j≥2. Some powered body H of T must therefore contain a marker. Two copies of H contain a complete interval between consecutive markers. The [adjacent delimiter factor lemma](_archive/sigma4-binary-mixed-omega-lift.md#extracting-a-mixed-tuple-from-a-common-source-tuple) applies with any marker types. Its syntax recursion produces that payload as an ω term of rank at most rank(H), hence strictly less than rank(T). The body occurs as a factor of T, using `H^ω=H² H^(ω−2)`; alternatively one takes compact limits of the corresponding literal occurrences in factorial approximants. The payload lies in the closure of the previous source domain.

Every Σⱼ test on that payload yields a positive whole-stream test for a complete payload satisfying it. The upper stream therefore has a payload satisfying each finite intersection of those tests. Compactness of the set of its complete payloads, including the possible final suffix, gives one actual upper payload satisfying all of them. Those payloads belong to the previous target domain's closure. This gives a true lower-rank witness for the previous pair. Repetition of the construction increases the necessary source rank by at least one each time. The base disjoint pair already forces a nonfinite source. Thus the claimed lower bound holds for any prescribed finite depth. The construction uses fresh symbols at each layer and does not imply a bound or an obstruction in terms of a fixed input monoid.

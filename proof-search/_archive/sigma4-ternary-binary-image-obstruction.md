# A ternary separator lost by every binary word morphism

The [binary separation algorithm](../sigma4-binary-arbitrary-monoid.md) does not give a procedure on arbitrary alphabets by choosing one binary word encoding, even if the encoding is chosen separately for the given two regular inputs. There is a fixed ternary `Σ₄`-separable pair E,F such that `η(E),η(F)` are `Σ₄`-inseparable for *every* morphism η to a binary alphabet.

Work on three letters. For each ordered choice of distinct i,j, use the remaining letter k and set

    l=i^ω,          g=k l,             d=k l j^ω l,
    X=k³ d^ω,       Y=k³ d^ω g d^ω,
    p₀=Y^ω,         p₁=Y^ω X Y^ω .

Let `Bad_(i,j)` test for two nonoverlapping fixed factors `kkkk` with no factor `k i* k` in the open word between them. The clean-factor test belongs to `Σ₂` by a marked product with a unary alphabet-star guard. Its negation is `Π₂`, and marking all eight letters with the appropriate adjacency tests gives Bad in `Σ₃`. Consequently its complement is in `Σ₄`.

The point p₀ does not have Bad and p₁ has it. To verify both assertions, replace every power by a strictly positive large factorial exponent. In these approximants the only runs of four k's are the three-letter prefix of an X or Y together with the first k of its following d; every other k is isolated between nonempty data runs. Each complete Y interval between these four-letter runs contains a clean `k i* k` from its g followed by another d. The X interval has no clean factor because every internal d contains a positive j-run. These facts persist in all sufficiently large approximants, hence in the profinite limits. In p₀ two nonconsecutive four-letter runs enclose a good interval as well, so they cannot witness Bad.

Give the six ordered branches different fixed ternary prefixes of the same length, `z_(i,j)`. Let E be the union of each such prefix followed by the complement of its Bad language, and F the union with its Bad language. The equal-length tags are disjoint. Both are regular, and E itself is a `Σ₄` separator by marked concatenation with fixed prefixes. In the corresponding branch, `z_(i,j)p₀∈cl(E)` and `z_(i,j)p₁∈cl(F)`.

Fix any η into two letters, including an erasing morphism. The Boolean lattice of subsets of two letters has width two. Among the three supports of the images of i,j,k, some ordered pair i≠j therefore satisfies `alph(η(j))⊆alph(η(i))`. The point `η(i)^ω` contains every finite scattered word over its support. Thus `η(j)^ω≤Σ₁η(i)^ω`. The polynomial sandwich gives

    η(l) ≤Σ₂ η(l j^ω l),         η(g) ≤Σ₂ η(d),
    η(d)^ω ≤Σ₃ η(d)^ω η(g) η(d)^ω,       η(X) ≤Σ₃ η(Y),
    η(p₀) ≤Σ₄ η(p₁).

This remains true for empty images. Add the common branch prefix on both sides. By continuity the resulting points belong to the closures of the two regular binary images, establishing their inseparability.

The branch witnessing inseparability can depend on η. The proof does not give a single pair of profinite points that all binary morphisms fail to distinguish, and does not rule out combining tests from multiple binary encodings or using another form of reduction.

## One ternary pair defeating all positive combinations of binary pullbacks

There is a stronger construction using a common witness for every encoding. Let the raw letters be x,y,z and put

    D=(xy)^ω (yz)^ω (zx)^ω.

The scattered pattern `xyzxyzx` does not occur in D: each consecutive part assigned to one of the three factors has length at most two because each length-three piece uses all three letters. It occurs in D² by allocating `xy|z|x|y|z|x` over the six factors. This proves that the factor-closed `Π₁⊆Σ₂` language forbidding that scattered pattern separates `z₂=D` from `w₂=D²`.

For any word morphism η into a binary alphabet, two of the three raw letters between them supply the entire image support (also when some images are empty). Thus `η(D)=L e R` with e an idempotent power in the displayed product that has full image support. It contains every scattered subword over that support, so `e R L e≤Σ₁e`. The polynomial sandwich gives `e≤Σ₂e R L e`; in the fixed context L,R this is exactly `η(D)≤Σ₂η(D²)`. This holds for the same two points for every η.

The following step raises the level without enlarging the alphabet. Suppose `zⱼ,wⱼ` are separated in this direction by a **factor-closed** `Kⱼ∈Σⱼ`, yet `η(zⱼ)≤Σⱼη(wⱼ)` under every binary η. Suppose their finite power approximants have uniformly bounded constant x-run lengths. Take a longer marker `m=xᴿ`, define `T(p)=m y p y`, and put

    zⱼ₊₁=T(wⱼ)^ω,       wⱼ₊₁=zⱼ₊₁ T(zⱼ) zⱼ₊₁ .

The test for a factor in `m y Kⱼ y m` belongs to `Σⱼ` for `j≥2` by marked products with fixed literals. It rejects the first point and accepts the second. In the first point all occurrences of m are the entire marker runs, protected by y at the boundaries; between two such markers the prospective `Kⱼ` gap contains at least one full `wⱼ` block. That block fails `Kⱼ`, hence so does the gap by factoriality. This argument can also be performed on the large finite power approximants, where each approximant of `wⱼ` eventually fails `Kⱼ`. In the second point the inserted `T(zⱼ)` and the following marker witness the factor. The complement of that factor test is again factor-closed, and is in `Πⱼ⊆Σⱼ₊₁`. The new run length bound is R. At the same time `ηT(zⱼ)≤ΣⱼηT(wⱼ)`, so the polynomial sandwich gives `η(zⱼ₊₁)≤Σⱼ₊₁η(wⱼ₊₁)` independently of how η encodes the marker. In detail the proposed middle, padded by two powers of `ηT(wⱼ)`, is `Σⱼ`-below that power by aperiodicity of the language class.

Initially the constant x-run bounds in D,D² are at most two. Apply the step twice with R=3 and R=4. The resulting single ternary pair `z₄,w₄` is separated by the constructed `Π₃⊆Σ₄` language. All its binary morphic images compare in the opposite-to-separation direction for `Σ₄`. Therefore the **positive lattice** generated by all inverse images of binary `Σ₄` languages, allowing all word morphisms, cannot separate the two points or the regular fibers selected by the raw separator. This statement concerns finite unions and intersections; it makes no claim about arbitrary Boolean combinations of the pulled-back `Σ₄` languages.

More generally fix any target alphabet size `k≥2` and use k+1 raw letters. For D concatenate one ω-power of a listing of every k-letter subset. Under any morphism to k letters one of these factors supplies full image support, proving the same `η(D)≤Σ₂η(D²)`. Raw D omits a finite scattered pattern: choose a long repetition of the cyclic listing of all k+1 letters, since each factor of D contributes at most k consecutive positions of this pattern. But `D^ω` contains every finite scattered word over the raw support. Thus D and D² must already differ on a scattered pattern: equality of their complete scattered profiles would persist for all powers by congruence, and then at the ω limit. D's scattered profile is included in that of D², so avoidance of a pattern in the difference gives the required factor-closed separator. Constant runs in D and D² have length at most two, and the same two lifts give the assertion at level four. No fixed smaller alphabet yields a complete positive lattice of such pullbacks.

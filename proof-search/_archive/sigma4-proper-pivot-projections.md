# Every proper projection can hold while the endpoint stays hard

Fix k≥2, W=Σₖ[<] and C=Σₖ₋₁[<]. Use the [mixed criterion](sigma4-sandwich-mixed-covering.md) with a lower word z, pivot w and two uppers u,v. Write their respective actions r,e,i,j. For every two regular languages X,Y over a common alphabet, one can effectively construct a finite observer α with four idempotent actions such that the following are equivalent.

1. X is not W-separable from Y.
2. There exist actual idempotent points z,w,u,v of these actions with z≤W w≤W u,v.
3. There is a mixed witness z≤C w≤W u,v, even allowing arbitrary points.
4. The scalar endpoint e→i r j is true.

**Regardless of the answer**, every proper induced subdiagram of the stronger four-point order in 2 has explicit ground ω witnesses with idempotent points. This includes the order z≤W u,v after removing w, and the three connected triples obtained by dropping any one leaf and its incident premise from the original mixed star. Within each such induced witness all its points agree on every Boolean C test. If only an edge is dropped while its isolated leaf is kept, one can give the leaf an independent representative of its prescribed action. No common Boolean C type with that isolated point is asserted. Hence one can supply the whole list of proper witnesses as auxiliary input to this reduction. Neither i e i=i nor j e j=j holds. If X,Y have syntactic monoids satisfying t²=t³, so does α. The construction also preserves aperiodicity.

## Tokens

Take three disjoint copies of the [level-k strict gate](../sigma4-square-stable-rank-counterexamples.md#strict-comparisons-at-every-level). Each provides q≤W p and a W test false at q and true at p. Recall that the initial pair is (ab)^ω and (ab)^ω a (ab)^ω, distinguished by existence of adjacent aa. A fresh delimiter before p, powered and then surrounding one delimited q, gives the next pair by polynomial insertion. Testing for a delimited gap failing the preceding test, including a possible final gap, distinguishes it. These tests satisfy the square identity by inspecting the internal and seam gaps of a repeated word.

Use a data alphabet consisting of the gate alphabets and a disjoint copy of the input alphabet. Apply the three tests to the respective erasing projections of a payload. Write K for the third test on data. A complete token has form c d $, where c is one of five fresh color letters, d consists entirely of data and $ is a fresh end marker. The table specifies its possible label by truth vector, allowed color and, only at color 4, an extra condition on the input projection of d.

| Label | Vector | Colors | At 4 |
| --- | --- | --- | --- |
| A | 001 | 1,2,3,4 | X |
| I | 101 | 2,3,4,5 | Y |
| J | 011 | 1,3,4,5 | Y |
| G | 000 | 1,2,4,5 | X |

Let E consist of nonempty streams of A tokens and F of streams with label sequence in I⁺G⁺J⁺. Use the joint syntactic observer of E,F. Every single token of a given label has the same action regardless of payload and color. In any accepting context its two boundaries are necessarily stream boundaries, so one can substitute any other such token. The same proof allows two consecutive tokens of a label in place of one. Thus their four actions e,i,j,r respectively are idempotent. The F contexts with remaining labels GJ on the right or IG on the left distinguish i from i e i and j from j e j. The e-fiber is contained in E and the i r j-fiber in F.

To check the identity, replace a factor h² by h³ or conversely inside a context. If h has no marker, in a valid stream only one data payload can change and all its tests preserve the identity. Otherwise legality of either repetition requires the marker projection of h to alternate starts and ends cyclically. This follows by observing a whole copy and a seam. Both repetitions then have the same stream syntax. The list of affected internal tokens changes from U t U to U t U t U where t is the seam token and U is the list of complete tokens within one copy. Exterior fragments stay fixed. If U is nonempty the label set and adjacent label pairs are unchanged, with the same first and last labels. If U is empty a single seam token is duplicated. Either operation preserves validity, all-A membership and the requirement that all three labels I,G,J occur in nondecreasing order. This also proves aperiodicity with any common stabilization exponent ≥2 in place of 2.

## Witnesses

For each vector concatenate q or p on its three respective tracks according to the bit, followed by the chosen input point. At a fixed color with empty input the comparisons G≤W A≤W I,J hold whenever the indicated labels are allowed. Here comparisons refer to these concrete tokens and follow by multiplication. Use color 1 when omitting I, color 2 when omitting J, color 3 when omitting G and color 5 when omitting A. Power all tokens simultaneously to ω to obtain the asserted proper diagrams. Their actions remain fixed. Each comparison preserves both signs of every C test.

For 1⇒2 take points x≤W y in the respective closures of X,Y by compactness. At color 4 use x on G,A and y on I,J. The same powering gives the full diagram. Implication 2⇒3 is immediate, and 3⇒4 is polynomial insertion into w^ω with the two outer copies replaced by u^ω and v^ω. This uses no identification of independently chosen pivots.

## A separator survives the reduction

Suppose P∈W contains X and misses Y. The conjunction of the following tests belongs to W and separates E from F.

* Color 5 is absent.
* Color 1 is absent or the first color 1 starts a complete token satisfying K.
* Color 2 is absent or the last color 2 starts a complete token satisfying K.
* Color 4 is absent or some color 4 starts a complete token satisfying K whose input projection is in P.

Absence is a universal test. For the first and last occurrences use a prefix or suffix free of that letter, literal boundaries c and $, and the W payload predicate restricted to data. These are marked products in W. Erasing projections preserve W. Every E stream passes. In F choose a G token. At color 1 the first 1 lies in G since I excludes it. At color 2 the last 2 lies in G since J excludes it. Both violate K at the designated position. Color 5 fails the first test. At color 4 no token of that color can pass both K and P since G fails K and I,J require Y. Thus 4 implies 1.

Already X=Y=∅ gives a square-stable false endpoint with every proper witness supplied. One may take the sound product closure of the diagonals and the two certified flank edges as the initial graph. The endpoint is absent even from the true graph in that case. In the general reduction this initial graph also misses the proposed endpoint. A diagonal factor inside an E spelling contains neither a complete non-A token nor a fragment transformed by the edge leaves, since every e→i or e→j leaf can be spelled by complete tokens on both sides. Thus every diagonal region between, before or after those leaves is itself a complete A stream or empty, and the target has no G token.

This concerns inference from proper projections at a single observer. It does not obstruct a certificate retaining the full shared pivot, or an algorithm allowed to refine observations and check additional compatibility conditions.

## Agreement on arbitrary preliminary finite observations

At k≥3 one can prescribe any finite list β of additional regular observations **before** constructing α, over a fixed alphabet for fixed k and input alphabet. The proper diagrams above can be made to agree, role by role, on all these observations across all diagrams where the role occurs. This includes every test of any prescribed bounded quantifier rank. For observations in Boolean C the agreement is even across the different roles. The claims about α, including square stability for square-stable inputs, are unchanged. The extra observations need not be adjoined to α.

Replace each color c by a start marker #, a code d_c on four new letters, and a separator |. Take five distinct nonempty square-free codes with identical values under the joint finite recognizing morphism of β. For existence let a_n count square-free words of length n on four letters, with a_0=1. Among extensions of a square-free word producing a final square of period h, its prefix of length n+1−h determines the whole word. Thus

    a_{n+1} ≥ 4 a_n − Σ_{1≤h≤(n+1)/2} a_{n+1−h} ≥ 2 a_n.

The last inequality follows inductively from doubling at earlier steps and the geometric sum. Pigeonhole at a sufficiently large fixed length gives the codes effectively. Every singleton code language satisfies the square identity because a nonempty square cannot occur in the code.

Now use complete tokens # d_c | d $ with payload d. For the identity proof the marker projection cycles through #,|,$. Any repeated factor with a marker in a legal square or cube has a whole number of marker cycles. The internal-token and seam argument is unchanged, counting the seam token also when the cut is inside its code or payload. If the repeated factor starts and ends exactly at token boundaries, one instead repeats a whole list U of tokens. Then U² and U³ have identical labels and adjacent pairs with identical extremes when U is nonempty. For a marker-free repetition the change is in one code or data gap, each satisfying the identity. This proves the same assertion for α. Aperiodicity follows as before.

Use absence of the literal contiguous pattern # d_c | for the absence tests and for the guards before the first and after the last designated token. Occurrence of any fixed contiguous pattern belongs to Σ₂ by existential positions and universal adjacency, so these guards are Π₂ and belong to W. No such pattern straddles a token boundary in a legal stream. The same separator proof applies. Each given role in a proper diagram uses a fixed choice of gate words and empty input. Its code alone varies, so all its prescribed finite values agree, also after powering. Equivalently the proper diagrams can use consistent lifted actions even for α×β, though the lifted observer may lose the square identity. For X=Y=∅ the false endpoint stays false by projection.

The order of quantifiers matters. For a fixed false endpoint some finite Boolean C observation must break the agreement between the upper fork's pivot and the pivot in a lower comparison. Otherwise compactness gives two such pivots of identical complete Boolean C type. Transitivity at C transfers the lower predecessor to the pivot with both uppers, contradicting falsity. Thus this extension excludes a preliminary fixed finite list independent of the instance. It leaves open how to choose a sufficiently strong list effectively from α.

## Hardness for the whole mixed query

For k≥3 the same padding reduces [arbitrary mixed compatibility](sigma4-covering-to-binary-separation.md#direct-version-for-a-mixed-pivot) to one endpoint with every proper witness given. At color 4 use independent regular languages X,Y,Z,R in rows A,I,J,G respectively. Replace condition 1 by existence of a point of X with W uppers in Y,Z and a C predecessor in R. Drop condition 2, which asked for a stronger lower edge than the input now supplies. All proper witnesses retain their stronger comparisons. The forward construction uses G[r]≤C A[x] at color 4 and the same two powered upper comparisons. In the converse separator retain the tests on colors 1,2,5. Instead of the old color-4 test apply the selected-token disjunction from the direct mixed reduction to **color-4 tokens satisfying P**. Existence of such a token in an interval is in C, also for the square-free code version because k−1≥2. If the target has any G token of color 4 then a selected G exists. The selected subsequence has only I before its G stretch and only J after it, so the disjunction fails. Other G colors already violate one of the retained tests. This proves equivalence with the scalar endpoint while preserving all auxiliary proper witnesses. Taking R=X already covers arbitrary pointed two-target W covering.

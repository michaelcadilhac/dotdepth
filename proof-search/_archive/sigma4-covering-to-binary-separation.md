# Merging covering targets by a single gap

Fix W=Σₖ[<], C=Σₖ₋₁[<] for k≥2. Allow a finite enlarged alphabet in a reduction. Then **ordinary finite W covering reduces effectively to one binary W separation instance at the same level**. The converse is immediate. The reduction preserves aperiodicity and the identity t²=t³ when the input languages have the respective property. At k≥3 a second version converts an arbitrary [mixed pivot query](sigma4-sandwich-mixed-covering.md) directly to binary separation. All constructions concern genuine witnesses without any presentation requirement.

Write noncoverability of X against Y₁,…,Yₘ as existence of one point x in the profinite closure of X with a W-upper in each target closure. This is equivalent to the usual finite-cover definition. If a point lacks an upper in a target, a finite intersection of W neighborhoods excludes that whole compact target. If every source point lacks some upper, finitely many of those neighborhoods cover the source closure. Conversely a finite cover with each member missing a target precludes any such witness. Closures of regular languages are clopen, and every language below is evaluated there.

## Token format

Enlarge the input alphabet by two fresh markers #,$ and three private disjoint [strict gate alphabets](../sigma4-square-stable-rank-counterexamples.md#strict-comparisons-at-every-level). Each copy has points q≤W p and a W test false at q and true at p. The gates use the initial pair (ab)^ω and (ab)^ω a (ab)^ω with the adjacent-aa test, then the fresh-marker construction at each higher level. In that construction the lower word is a power of a marked p and the upper word inserts one marked q between two such powers. The new test asks for a marked payload failing the old test. These are polynomial insertions, and the tests obey t²=t³ by inspection of complete gaps and seams.

A token is # d $ with d over the union of input and private alphabets. Read the three tests on their respective erasing projections. Give the token label A,I,J,G according to truth vector 001,101,011,000 respectively. Other vectors are unused. Write K for the third positive test and π for erasure to the input. For a label B and language L write B(L) for the regular language of single tokens with label B and π(d)∈L. For designated points write B[x] for one concrete token with the prescribed q or p on each track in order, then x. In particular

    G[x] ≤W A[x],       A[x] ≤W I[y] and A[x] ≤W J[y] if x≤W y.

The first comparison holds unconditionally. These facts follow by multiplication and inverse morphism closure. At the level of W tests on payloads all erasing projections can be used freely.

## The merge

For m≥2 replace the instance by the following source and m−1 targets.

    source       A(X)⁺
    target 1     I(Y₁)⁺ G(X)⁺ J(Y₂)⁺
    others       A(Yₗ)⁺                       for 3≤l≤m.

If x witnesses the old instance with upper witnesses yₗ, use A[x]^ω as the new source. The mixed target has upper point

    I[y₁]^ω G[x] J[y₂]^ω.

Indeed G[x]≤C A[x], so polynomial insertion followed by the two powered replacements proves the comparison. The other uppers are A[yₗ]^ω. This direction uses just products, powers and one insertion on the retained points.

Conversely let s witness the transformed query. Take B(s) to be all d occurring in an actual factorization s=l # d $ r with d in the closure of the data alphabet star. This is compact by the closed factorization relation. For every regular data predicate U, membership in the closure of the language “has a token with payload in U” is equivalent to existence of d∈B(s) satisfying U. One direction takes a convergent subnet or subsequence of marked finite factorizations, the other uses independent finite approximants to the four factors and continuity of multiplication. Consequently B(s) is nonempty and every d in it has vector A and projection in the closure of X.

Every x=π(d) for d∈B(s) has a W-upper in each remaining Yₗ, l≥3. For each W neighborhood of x, lift it to the whole-word test that some token has projection in that neighborhood. The test is W by marked products, with the data alphabet restriction in Π₁. It transfers to the corresponding all-token upper, hence that neighborhood meets Yₗ. The same holds for finite intersections, and compactness gives the assertion separately for each target at this same x.

Suppose none of these x has uppers in both Y₁ and Y₂. By compactness of π(B(s)) there are W languages L,D covering that set with L disjoint from Y₁ and D disjoint from Y₂. Indeed use the finite-neighborhood argument at the start and union the neighborhoods according to the missed target. Define two positive payload tests

    Left = K ∩ π⁻¹(L),              Right = K ∩ π⁻¹(D).

Every actual token in s satisfies at least one. Now use the W disjunction

* the first token satisfies Left,
* the last token satisfies Right, or
* two consecutive tokens satisfy Right then Left.

The tests use literal endpoints or the literal adjacent boundary $ # and W predicates on the relevant data gaps. Emptiness of any required gap is Π₁. This disjunction holds on s. Indeed the regular condition that every token satisfies at least one holds there by the compact factorization argument. On any nonempty finite stream with that condition, if the first token fails Left and the last fails Right, the first Left token has a Right predecessor. The finite regular implication passes to closures.

But the disjunction fails throughout the first transformed target. I cannot satisfy Left, J cannot satisfy Right and G satisfies neither. A consecutive pair cannot jump over the nonempty G stretch. This contradicts the first upper comparison. Thus some x has all original upper witnesses simultaneously, proving the merge equivalence.

Iteration ends with one target, which is binary nonseparability. An empty target list merely tests emptiness of X for coverability. No binary oracle has been used to identify individual upper witnesses.

## Direct version for a mixed pivot

For any regular X,Y,Z,R ask whether some x in X has W-uppers in Y and Z and a C-predecessor in R, all in the profinite sense. Use source A(X)⁺ and target I(Y)⁺ G(R)⁺ J(Z)⁺. A joint witness works as before, now using G[r]≤C A[x] for r≤C x. Here the first inequality G[r]≤W A[r] gives the needed C comparison by inclusion.

If the pivot does not exist, take the compact subset of the X closure consisting of points with both W uppers. The C preorder has no edge from the R closure to this set. By compactness there exists a C test P containing R and excluding the subset. To see this, intersect finitely many separating tests at each point of the R closure to exclude the compact subset, then union finitely many such intersections to cover the R closure. Thus X∩P admits a W cover L,D missing Y,Z respectively.

Select tokens with input projection satisfying P. In the same W disjunction use the first, last or consecutive **selected** tokens, and add the case of no selected token. Selection of a complete token somewhere in an interval belongs to C for k≥3, by marked products and restriction to data. Absence therefore belongs to W and can be used in the exterior or intervening gaps.

Every source stream passes the disjunction by applying the same finite argument to its selected subsequence. In every target all G tokens are selected, and the selected I and J tokens still fail Left and Right respectively. No disjunct can hold. This is a W separator. The forward and reverse implications prove the direct mixed reduction for k≥3.

## Stability of the observer

The token vectors and input conditions are Boolean combinations of inverse images of languages satisfying the indicated identity. A marker-free repetition in an accepting context changes only one data interval. For a repeated factor containing a marker, validity of either its square or cube requires the marker projection to alternate starts and ends cyclically. Both powers give the same stream syntax. The internal token list changes from U t U to U t U t U, with U the tokens entirely in one copy and t the seam token, when a token crosses the seam. With a cut exactly at token boundaries the lists are U² and U³ instead. All exterior token fragments stay fixed. If U is nonempty, both lists have the same labels, adjacent label pairs and extreme labels, and each token condition is checked on the same set of complete tokens. For empty U the sole seam token is duplicated. These changes preserve each all-token requirement and the nondecreasing label order with all three labels present for the mixed target. The labels are disjoint, as needed here. This proves the square identity. Using a common stabilization exponent at least two proves the aperiodic version.

## Extracting certified comparisons back through a merge

There is also a reverse construction on [automatic interval credits](sigma4-automatic-address-credits.md). Its hypotheses matter. Assume that the merged source and all target words are automatic emissions on a common final tape, with **whole-word comparisons certified at that stage by interval credits**, and regular language guards. Allow earlier tape stages with their joint divergence obligations. One can extract a simultaneous certificate for the old query on the same final tape, permitting a fixed finite number of existentially guessed annotation tracks there. This holds for the covering merge at k≥2 and for the direct mixed merge at k≥3. No arbitrary panel of semantic comparisons on unspecified representatives is assumed.

Such final annotations are an effective convention. Take the supremum over them of the minimum of all joint costs, with their regular guards, before [pulling back the resulting regular cost](sigma4-staged-regular-pullback.md). For every finite tape with a nonempty choice set the supremum is attained. A joint divergent sequence therefore has a single simultaneous choice at each step. With just one stage they are ordinary free base tracks. Alternatively use an existential query over the addresses in the terminal certificate, without exposing new wires. The argument does not claim that arbitrary final guesses are automatic functions of the earlier input.

**A bounded number of cuts.** On any sequence where root credits diverge, every prescribed ordered list of at most four source cuts has replies retaining divergent credit on all residual intervals, uniformly in the cuts. Indeed apply the cut promise successively to the interval containing the next cut and retain the others. Equivalently, for each fixed required residual threshold there is a finite sufficient root threshold independent of the tape and cuts. If no such threshold existed a sequence of counterexamples would contradict the divergence promise. A switch and any further fixed number of cuts have the same property.

In particular attack the # and $ of a token, or those of two tokens in order. At W the replies enclose complete tokens. More precisely, for sufficiently high residual threshold, no extra marker lies inside the responding gaps, since reversed lower credit then transfers the one-letter occurrence tests. K holds in every responding payload by forward W transfer from A for sufficiently high threshold, so the responding tokens in the mixed target are I or J. Both statements are uniform, since only fixed tests occur. The same complete-token argument works at C when k≥3, without the assertion about K. These arguments use the original credits on the literal payload intervals. The target streams already have the required syntax by their regular guards.

**Direct mixed merge.** Fix any positive threshold b. Select each source token whose payload has reversed level-(k−1) credit at least b from the payload of some G token in the target. Call an I or J match available if the corresponding forward W payload credit is at least b. These are definitions on a single finite pair of words. For all sufficiently large root credits the following hold.

1. There is a selected source token. Switch at the root and attack any complete G token.
2. The first selected token has an I match. Attack it at W, retaining forward payload credit at least b and sufficiently high prefix credit. If the reply is J, a complete G lies in the target prefix. Switch there and attack G at C, obtaining an earlier selected source token. The reply cannot be G by the K test.
3. The last selected token has a J match by the suffix argument.
4. For any consecutive selected tokens, attack both together. A reply of I then J would put a complete G in the intervening interval. Switching there and attacking G gives a selected token strictly between them. Thus that combination of replies is impossible, while the replies still have payload credit at least b.

There is no dependence of the root threshold on the number of selected tokens. First fix b, then the credits needed for the switched two-cut response, then the forward residual thresholds and finally the root threshold for at most four cuts. Selection uses b throughout. If no selected token has both matches, take the first selected token with a J match. Its selected predecessor exists by 2 and must respond I, while the chosen token must respond J, contradicting 4. Therefore the maximum over simultaneous quadruples of the minimum of the three required payload credits diverges. The lower witness and the two upper witnesses now use **one and the same** payload at the source.

**Covering merge.** Select every token. First and last replies of I and J and exclusion of the consecutive I,J reply now follow just from preservation of empty prefix, suffix and intervening gap under the W credits. No C token attack is needed. For every other all-token target the same two-cut attack supplies a match for every source token, uniformly. Thus one token has all required high-credit matches. Only finitely many targets are involved.

**Returning to the old alphabet.** Guess the addresses of the selected token and its particular matches. Enforce the regular token and action guards and require the minimum of the corresponding interval credits to diverge. This is one regular cost obligation, by the fixed tuple of address projections. Clip the words to those payload intervals and erase the gate tracks in their emissions. The projected interval credits allow the old residual intervals before erasure as parameters. A challenge in the projected interval is a retained letter of the old interval, and its equal-letter response is also retained. The old clipped residual intervals project to the required new residuals. A switch reverses the old intervals unchanged. Formally maximize over old intervals projecting to the indicated new ones, with endpoints inside the guessed payloads. Projection here simply suppresses emissions and the relation is regular. These are valid credits on the projected words with the claimed original language guards.

This gives a conditional equivalence of extraction problems for simultaneous final-stage credits. In the forward direction the gate terms, products, common powers and insertion are the usual credit constructions. One can append a diverging padding field to the base and copy it unchanged through the record transformations if unbounded final tape length is needed for powers. Old tests and addresses ignore this field. In the backward direction the argument applies repeatedly on the same tape, retaining all earlier annotations jointly. In particular a scalar extraction theorem of this form for arbitrary observers supplies simultaneous star and mixed-pivot extraction of this form as well. For language queries one may choose the two scalar images of an actual pair in the joint syntactic observer. The argument does not turn an arbitrary proof using cross-stage equations into simultaneous final-stage credits, nor supply the missing scalar extraction theorem.

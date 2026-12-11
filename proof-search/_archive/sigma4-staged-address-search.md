# Staged automatic addresses for directed separation

## The candidate

Fix a finite alphabet, any finite monoid morphism α and a level j. The search below enumerates a sound lower graph effectively. At j=4 it tests the directed order whose polynomial step takes the reverse level-three comparison. No identity is assumed of the observer.

The current verifier pulls arbitrary regular costs back through each automatic address stage, up to corrections that preserve boundedness and divergence. This removes the sufficient-count witness from the certificate format. The counting construction below gives a special case and the two-stage calibration. See the [general pullback proof](sigma4-staged-regular-pullback.md) and its [independent audit](sigma4-staged-pullback-independent-audit.md).

A state records a finite list of named words, their simultaneous α-images, and a finite set of claims u ≤ᵢ v, 1 ≤ i ≤ j, about those words. Further finite observers can be included by direct product. A proof binds fresh names together, never by solving the incident edges separately. Reuse is by name. Allow the [ground equation and comparison rules](sigma4-exact-equation-register-kernel.md) at each level, in particular exact-subject transitivity, multiplication, powers and

    w ≤ᵢ u    implies    u^ω ≤ᵢ₊₁ u^ω w u^ω.

Any lower binder must come with a checkable simultaneous proof. No decision procedure for arbitrary lower diagrams is built in. For example, two incoming comparisons sharing their target are admissible when a single ground diagram proves both. This qualifier matters for incoming forks.

Here is an additional binder. A finite acyclic circuit starts with one freely chosen finite tape. An internal wire is an [automatic address output](sigma4-automatic-address-credits.md) on a preceding tape, which may itself be such an output. Wires may be copied or concatenated. Multiple outputs on one tape are allowed. A concatenation of wires on different tapes can instead be implemented by maintaining one tagged record of all prior outputs at each stage, copying forward unchanged fields and evaluating each new output on its tagged input field. To implement this on a single record, ignore unrelated tape positions and require dummy digits there. A bounded tag selects an output field. Literal field delimiters are fresh. Require any needed nonempty input fields by regular guards. This gives a chain of finite record transformations with one actual base tape.

At any stage compare two outputs over its common input by the automatic interval credit rules. At level i require reversed lower credit when i>1 and, for each challenging emitting address, a response preserving both strict exterior intervals at level i. These are regular cost domination checks on that stage's own input, with its regular guard. The whole-word credits become outstanding divergence obligations. The single-stage rules include order isomorphisms of emitting positions, regardless of how the automata split their subtrees. They require no stationary substitution.

One may also emit a previously bound finite library of actual blocks as events in a terminal output. For each candidate response event require a certified level-i comparison between the two *particular* blocks. At any fixed rank choose simultaneous finite representatives of the entire library preserving the relevant game types and finite observations. For a move strictly inside a block use its level-i game at that rank. It supplies the response letter and both internal residual games with one fewer move. Combine each inner residual with the corresponding exterior game by ordered sum. A switch uses the reversed lower promise. Induction on rank and then level proves soundness, including empty blocks, which carry no challenges. This is a modular rule. When an entire library already has one automatic certificate, placing the outer address tracks before the inner ones can often implement the same construction in one stage. The distinctive operation here is using the **whole preceding output as a new tape**, so the number of new address digits can itself grow exponentially in the first tape length.

## An effective boundary between two stages

Every regular condition on the next tape pulls back through the automatic output by the finite-observer suffix computation. The same applies with a fixed number of marked positions in the output. Guess their digit addresses, require actual emission, and tag exactly those addresses in the observer. This lets the verifier transport the following class of sufficient divergence tests.

* A basic cost counts output positions satisfying a regular marked-word predicate, with finitely many additional position parameters.
* Use finite minima, maxima, regular cases and infimum or supremum over individual positions. Empty extrema have the game conventions.
* For each required downstream cost g, supply a test b of this form and verify on the relevant regular guard that b tending to infinity forces g to tend to infinity. This is ordinary regular cost domination in the direction b bounded by a correction of g. Taking b=g works for costs already in the fragment.

For the basic count the accepting addresses form a synchronously regular set with the previous tape and fixed parameters. A bounded output tag gives finitely many cases. For one tag, regard the digit tuple at each tape column as one letter in a finite alphabet of size D≥2. This trie is used for counting alone, so the output's track-major order causes no problem. Guess an accepting path and count columns where some other digit tuple allows an accepting continuation from the same earlier prefix. This is a regular marked-column test. Maximize over accepting paths, assigning zero to the empty set. If B is that maximum and N>0 is the number of accepting addresses, then

    B+1 ≤ N ≤ D^B.

For the lower bound use one distinct sibling leaf at each branching column and the original path. For the upper bound compress all nonbranching edges. B therefore represents the count up to uniform corrections, also when N=0. Fixed tags combine by maximum. Corrections uniform in all parameter values survive minima, maxima and the two projections. Each output-position quantifier now ranges over digit tracks with a regular validity guard. The resulting cost on the preceding tape is regular cost-MSO.

The [cost audit](sigma4-staged-cost-audit.md) gives a larger transferable fragment using simultaneous regular labellings. The position-count fragment suffices here.

At the next boundary use another sufficient test for the resulting cost, which need not itself be in the fragment. This restriction avoids assuming closure of arbitrary output-set quantification under exponential address maps. It is a choice of proof data at each boundary, not an oracle.

At the base take the minimum over **all** pulled-back and local root obligations on the intersection of **all** regular action and guard cells. Check unboundedness there. Use the [regular cost verification and simultaneous witness theorem](sigma4-cost-cut-credits.md#verification-and-divergence-witnesses). One sequence of base tapes meets every obligation, and one joint convergent subsequence realizes all ports. Each finite observer of any downstream output pulls back to a regular observation of the base. Thus all stages also extend continuously to profinite inputs. Recording an actual wire equation is legitimate. The preservation of divergent credits, and the finite-rank game induction at each stage, prove every claimed comparison. No branch can substitute a different witness having the same action.

## A strict difference in the witnesses that can be required

On a unary base tape of length n tending to infinity, a binary address track gives the next tape b^{2^n}. A ternary track on that tape gives

    S_n = c^{3^{2^n}},             T_n = S_n c.

The two arms compare both ways at every fixed level by the [large repeated-block game](sigma4-automatic-address-credits.md#construction-rules-for-credits). The count credit for these two lengths in base three, capped by the second tape length, is the second tape length itself. The count boundary above transfers its divergence. In the two-element group with c the nonidentity, their actions are respectively the nonidentity and identity. This is a new joint calibration with a genuine group observation.

An ordinary **single-stage** address certificate with regular terminal cells and regular cost divergence always has some realizing limit in which each output letter count agrees with a fixed rational in the p-adic integers for all but finitely many primes p. The rational may depend on the letter and role. To see this, choose the common sharp-expression tape witness, unfolded by factorial powers. The number of addresses emitting a chosen letter is an integral matrix count on the tape. Sum over the finitely many possible digit tuples in each transition matrix, multiply in tape order, and apply the initial and accepting vectors. Output order is irrelevant for counts. Sum over bounded tags.

Induct through the sharp expression. Products preserve the property entrywise. For a rational square matrix H, split the rational vector space into the stable kernel and stable image of a sufficiently high power of H. On them H is respectively nilpotent and invertible. Outside finitely many primes the change of basis, its inverse, the matrix and the inverse of the invertible restriction are integral over the p-adics. Modulo each p^k the invertible restriction has finite order, so factorial powers tend to the rational projection onto the stable image along the stable kernel. The same argument applies when the child matrices vary with the unfolding index and tend p-adically to H. For each fixed p^k they eventually coincide with H modulo p^k before the outer power is taken. This proves the claim for every nested power, and the sharp witness really realizes the certificate.

In contrast **every** limit of S_n with n tending to infinity violates that property. Letter count is observed continuously modulo every positive integer. At each odd prime p other than 3, the residue is a unit of odd multiplicative order, since the exponent 2^n eventually removes the full 2-part of the order of 3. If a nonzero rational r=u/v in lowest terms has |u|≠|v|, the integers

    u^{2^m} + v^{2^m},       m≥1,

have odd prime divisors for all large m. They grow unboundedly and have 2-adic valuation at most one by coprimality and the square residues of odd numbers modulo four. Each such odd prime gives order exactly 2^{m+1} for u/v, so infinitely many different primes contradict the odd-order property. The values zero and −1 are excluded by the unit and order tests. For +1, at any fixed odd prime p≠3 the valuations of 3^{2^n}−1 remain bounded. If the residue ever becomes 1, every further squaring multiplies the difference by a unit, since the old residue plus one is then 2. Otherwise all valuations are zero. Thus no such rational exists.

Consequently no satisfiable ordinary one-stage certificate can force all its realizations into this staged family of limits, even just on the S coordinate. This is a separation for **retained witnesses**. It does not separate the scalar images of the two searches. The displayed group pair is also realized by c^ω c and c^ω.

## A strict comparison at every level through two stages

Use the same unary tape of length n≥1 and binary expansion b^{2^n}. Write m=2^n and N=3^m. For a fixed requested level j≥2 form finite words on the second tape by the following recursion, with a different fresh letter fᵢ at each step.

    U₂=(ab)^N,                 V₂=U₂ a U₂,
    Uᵢ₊₁=(fᵢ Vᵢ)^N,           Vᵢ₊₁=Uᵢ₊₁ fᵢ Uᵢ Uᵢ₊₁.

For each power use one whole ternary track over this same second tape. Bounded product tags and zero padding on unused tracks implement the displayed concatenations. No tape depends on a move or choice of arm.

**Inner and outer obligations.** The scattered comparison a ≤₁ ab has infinite credit. The [insertion rule](sigma4-automatic-address-credits.md#the-insertion-rule-with-shared-lower-data) gives U₂ ≤₂ V₂ with root credit at least m. Given Uᵢ ≤ᵢ Vᵢ with this credit, attach the same literal fᵢ by the product rule. Insert fᵢ Uᵢ into the repeated fᵢ Vᵢ at the next level. The crossing-interval rule takes the minimum of the lower credit and the complete-copy credit. At the whole root the latter is the capped digit length of N, namely m. Thus all root credits are at least m. At internal cuts the same proof uses counts of complete remaining copies and matched partial ends. The inserted lower comparison is used once in the lower reverse decomposition between the two long flanks. No claim of level-i comparison on the two finite words at all ranks is needed.

The sole seam test b on the second tape counts every position. Its divergence implies simultaneous divergence of these roots, with regular cell b⁺. The binary trie of all n-digit addresses has branching depth exactly n on every path. Hence the pulled-back sufficient cost equals n, and it is unbounded on the base cell of nonempty unary tapes. All action constraints below hold on the entire cell.

**Finite actions and strictness.** Let L₂ be the language containing an adjacent aa. Let Lᵢ₊₁ ask for two consecutive fᵢ positions with intervening factor outside Lᵢ. These are regular predicates in Σᵢ at the respective levels. For the induction existentially mark the delimiters and relativize the lower complement between them, including the universal check excluding intervening delimiters. No Uᵢ satisfies Lᵢ and every Vᵢ does. At the step all complete gaps in Uᵢ₊₁ equal Vᵢ and the inserted gap in Vᵢ₊₁ equals Uᵢ. Thus for j=4 the two limiting words compare forward at level four and fail the reverse, witnessed by L₄.

Take the syntactic morphism of Lⱼ. It satisfies x²=x³. For L₂, two copies of a repeated factor already expose all possible adjacent pairs including both exterior seams. In the induction, if a repeated factor has no new marker, at most one gap changes and the lower identity applies with its two contexts. Otherwise two copies already expose every internal and junction gap and leave both exterior fragments fixed. Consequently all prescribed actions are obtained simply by replacing N by 2 throughout the recursion, independently of n. They are different by the preceding acceptance test. For j≥3 the newest marker occurs exactly N times in Uⱼ. The same nonrational count obstruction therefore applies on a **strictly compared** source, while the scalar pair again has ordinary ground witnesses. To keep a genuine periodic observation as well, take the product with the count of the newest marker modulo three. Its two residues are 0 and 1 since the target count is 2N+1. All joint actions are computed by setting N=3 in this version.

## Calibration and the open extraction statement

The two recent index-two misses enter without a decoder-specific rule.

* For [1069→11400](sigma4-index-two-opaque-stars.md#a-true-ordered-pair), the ground comparison diagram uses the same u=μ(J(x)) in w=μ(Z) ≤₃ u and u ≤₄ v=μ(J(y)). Sandwich gives u^ω ≤₄ u^ω w u^ω. Multiplication and exact-middle transitivity replace the final u^ω by v^ω. The alternative incoming-fork proof in that note also supplies one joint choice.
* For [130→169](../sigma4-index-two-screen.md), the four actual tokens, with their proved common BΣ₂ type, substitute into d^ω and d^ω g d^ω. There is no binary generator cap. Both comparisons in this list have ground ω witnesses, hence finite [ground comparison certificates](sigma4-equation-register-compilation.md), also compilable by the single-stage rules.
* The [displaced one-limb roots](sigma4-one-limb-stationary-obstruction.md) use their regular emitted-position bijection directly. The procedure never replaces their separate state expansions using return bands.

The [scalar interface reduction](sigma4-scalar-interface-compression.md) can shrink the joint goal before tape synthesis. Write e,i,k for the respective idempotent images of u and its two level-j upper arms, and r for the lower predecessor image. If i e i=i, it suffices for the desired e→i r k to find an independent level-j edge e→i and just one joint diagram with center e, lower predecessor i r and upper k. Release that diagram with a reflexive left flank and multiply on the left by the independent edge. The resulting target is i e i r k=i r k. These are **different** copies of the center, and multiplication is what justifies their use. In the original four-port witness the smaller diagram exists by squaring u, using the first upper arm followed by the lower predecessor as the new lower word and squaring the second upper arm. This gives a useful conditional extraction target at every level without dropping the remaining shared subject.

Enumerate finite certificate descriptions fairly, in parallel with all separating Σⱼ sentences tested on finite automata. For a fixed α there are only finitely many ordered pairs. Report the exact graph if the proved positives and the surviving upper graph agree. This halting test is sound. There is no effectiveness claim for how long to wait when they differ.

The missing statement is an endpoint extraction theorem. For every α and every true ordered pair, must **some** staged certificate have those two α-values? The extraction may choose all witness words and their presentations. The [covering reduction and its inverse for credited comparisons](sigma4-covering-to-binary-separation.md) show how such an extraction result would also supply joint witnesses for covering and mixed pivots within the stated certificate calculus.

The original sufficient-count interface leads to a separate, narrower question. For a fixed two-stage presentation with jointly unbounded root costs, must there be sufficient boundary tests in the counting fragment on some regular subcell? The [restricted-fragment analysis](sigma4-staged-fragment-boundary.md) settles a special case. A missed scalar pair in the current search would require excluding every accepted diagram and presentation with its endpoint values.

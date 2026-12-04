# Fixed ground anchors and fresh regular ports

Let `α:A*→M` be any finite observing morphism, including observers with groups. For a ground ω-term `T` define

    Uⱼ(T) = {α(x) : T ≤ⱼ x},      Lⱼ(T) = {α(x) : x ≤ⱼ T}.

Here comparisons preserve pure-order Σⱼ languages upwards, and points live in the free profinite monoid. The anchor is kept literally fixed. For every ground term we can compute `L₂(T)` and `U₃(T)`, with ground ω witnesses for every admitted value. The lower result also works for one fresh point constrained below *several* fixed anchors, with any finite Boolean algebra of regular gap tests in place of content. The regular constraints on a port are synchronized into the observation. A finite list of independent ports can reuse the same literal anchor.

## Upward recurrence at every level

For `j≥2` the following operations are exact, with setwise multiplication in the finite powerset monoid.

    Uⱼ(ε) = {1},      Uⱼ(a) = {α(a)},
    Uⱼ(HK) = Uⱼ(H) Uⱼ(K),
    Uⱼ(H^ω) = E L_{j−1}(H^ω) E,       E = Uⱼ(H)^ω.

The singleton tests and stability under multiplication give the first two cases and the easy product inclusion. For the other inclusion, if `HK≤ⱼx`, every pair of positive neighborhoods of the factors has a concatenation containing `x`. Unmarked concatenation is available at these polynomial levels. Compactness of the cut relation and finite intersections give an actual cut of `x` into two respective upper witnesses.

Take `n` a sufficiently large factorial so `Uⱼ(H)^n=E`. The source of any comparison out of `H^ω` factors as `Hⁿ H^{ω−2n} Hⁿ`, with the middle given by the limit of exponents `m!−2n`. This middle is first-order equivalent to `H^ω` since aperiodic images have eventually constant powers. Transfer both cuts. The outside actions belong to `E`, and reversing the middle comparison at the next lower level puts its action in `L_{j−1}(H^ω)`. Conversely `H^ω≤ⱼ H^ω z H^ω` for each `z≤_{j−1}H^ω` by the polynomial inequality. Each action in `E` can be reached above `H^ω` by the following pumping argument.

For `s∈E` there are arbitrarily long strings over `Uⱼ(H)` of product `s`. In one sufficiently long such string repeat a nonempty loop between equal prefix products, obtaining `p q^ω r` still of product `s`. Substitute one upper witness of `H` for each letter. On the source side this gives `H^|p| (H^|q|)^ω H^|r|`, first-order equivalent to `H^ω`. Thus both flanks can be chosen independently, with terms whenever the input witnesses are terms. This proves the recurrence, including the constructive claim. The finite negative shift in the necessity argument is never required in the output syntax.

## Regular marked patterns of an anchor

Let `β:A*→D` be a finite morphism. The pattern language `P_β(T)` consists of strings over disjoint copies of `D` and `A`

    [β(g₀)] a₁ [β(g₁)] ⋯ a_m [β(g_m)]

from actual factorizations `T=g₀ a₁ g₁ ⋯ a_m g_m`. Include zero marks. Equivalently the term belongs to the clopen lift of the corresponding product of gap fibers and literal marks. This equivalence follows by compactness, density and continuity of multiplication. Write `⊙` for concatenation of patterns fusing the two incident gap labels by multiplication in order. Use `[1]` for its unit.

The language is effectively regular. For a letter or the empty word enumerate its markings. At a product use `P_β(H) ⊙ P_β(K)`. At `H^ω`, take all finite fused products of factors from

    P_β(H)  ∪  { [β(H)^ω] }

in which at least one distinguished one-gap factor from the second alternative is used. Require the number of ordinary factors from the first alternative to be 0 modulo the eventual period of `β(H)`. This condition is automatic for an aperiodic gap observer. These operations preserve regularity. A finite automaton can guess the factor boundaries and run the respective constituent automata, storing one pending finite gap product until it sees a mark or the end. A flag and a finite counter record the distinguished occurrence and the residue.

For correctness fix a pattern and use common factorial approximants of the term. A pattern holds at the limit exactly when it holds on all sufficiently large approximants, by clopenness. At a product split a witnessing marking at the product boundary and stabilize the finitely many partial gap values along a subsequence. This proves the fusion formula in one direction, and concatenation of actual marked cuts gives the other. At a power at most `m` copies contain marks. Thin to one grouping of the marks and one set of gap labels on those copies. Each intervening, initial or terminal run of intact unmarked copies may be taken constant or divergent, with at least one divergent. A divergent run has, after thinning, value `β(H)^ω β(H)^r` for some finite `r≥0`, by the eventual cycle. Finite extra copies are zero-mark ordinary factors. The resulting number of ordinary copies has residue 0 since the full count is factorial and the removed counts are multiples of the period. Conversely, assign all but one distinguished run a growing multiple of the period small compared with the factorial, and give the last run the remainder. Every ordinary marked copy is available for all sufficiently large indices. This proves the formula including the group case.

For `β` the content morphism, `x≤₂T` is precisely inclusion `P_β(x)⊆P_β(T)`. Indeed Σ₂ is the polynomial closure of the alphabet tests. To see the normal form directly, fix a finite ordered equality and letter pattern of the existential variables in an existential-universal sentence. Universal violations are finite scattered patterns between the chosen positions. Equivalently one may use piecewise-testable gaps. Each Boolean combination of scattered patterns is a finite union of marked products of alphabet-testable gaps, by recording the finitely many strict advances of the automaton tracking all bounded scattered subwords. Between advances the possible letters form a fixed subalphabet. Conversely exact gap contents are expressible with existential letter witnesses and universal exclusions. The same inclusion statement holds for the polynomial closure of any finite Boolean algebra of gap languages whose atoms are the `β`-fibers. For an arbitrary finite Boolean algebra of regular gaps, take a morphism recognizing its atoms and relabel each gap by the containing atom **after** constructing the pattern language. In the cost automaton below emit these atom labels too. Inclusion before relabeling would enforce the finer tests.

## A finite calculation for downward comparisons

Intersect the pattern languages of all prescribed anchors. On a finite word `w` let `d(w)` be the minimum number of marks in a pattern of `w` outside this intersection, with value ∞ when there is none. A finite distance automaton guesses marks. Unmarked letters update the pending gap product at cost zero. A marked letter outputs the current gap value and that letter to the bad-pattern automaton, resets the pending gap, and costs one. Acceptance additionally feeds the final gap to that automaton. For each `s∈M` the desired lower witness exists in the fiber exactly when

    for every n there is w with α(w)=s and d(w)>n.

There are finitely many patterns of each bounded length. Avoiding these bad patterns is clopen, so either direction follows from finite-word density or compactness of the fiber.

Here is the finite computation and term extraction. Use triples `(s,Z,B)` where `Z⊆B` are binary relations on distance-automaton states. At a letter record its action, its zero-cost transitions and all its transitions. Use componentwise multiplication, the diagonal unit and componentwise inclusion of relations at a fixed action. At an idempotent use

    (e,Z,B)^# = (e,Z,B Z B).

This is a stabilization monoid. Monotonicity and decrease follow from inclusion and idempotence. The relation `B Z B` is idempotent and stable under another sharp, since each product can be enlarged to `B Z B` by absorbing extra factors in `B`, or shrunk back by using `Z⊆B` and `Z²=Z` in the middle. For cyclic consistency let the two relation pairs be `(C,A),(D,B)`, with both products idempotent. The bounded relations of `(ab)^#` and `a(ba)^#b` are respectively `AB CD AB` and `AB A DC B AB`. Expand `CD` to `CDCD` and enlarge the exterior letters to `A,B` for the first inclusion. Expand `DC` to `DCDC` and absorb the outside `AD,CB` into `AB` for the reverse. The zero and action coordinates obey the identity by idempotence. The unit is fixed. [Colcombet, Definition 3.1](https://lmcs.episciences.org/1221/pdf#page=14)

Close the letters and unit under products and sharp at idempotents. A fiber is admitted exactly when a generated triple at that action has **no initial-to-final edge in B**. For necessity use a 2-computation of height at most `3|S|` in this finite stabilization monoid `S`. The only external forest ingredient is the structural existence theorem. Every node has the actual action and zero relation of its word. Each `B` edge at height `h` has an actual path of cost at most `2^h`. For a product use the two child paths. For a sharp node of degree greater than two use the first and last child paths and zero paths through all intervening children, possible since the child zero relation is idempotent. Thus any nonempty word of cost above `2^{3|S|}` has a witnessing generated root. The empty word uses the unit. [Colcombet, Theorem 3.3](https://lmcs.episciences.org/1221/pdf#page=20)

For sufficiency turn a generating derivation into a ground term by replacing sharp by ω. Along common factorial approximants the action and zero relation eventually equal the recorded ones. For each fixed cost bound, all paths within that bound eventually lie in the recorded `B`. This follows at products by splitting the path. At a sharp node a bounded-cost path through sufficiently many copies has an interior copy of cost zero. Each copy lies in the child `B` by induction, and both nonempty flanks collapse into `B` by idempotence. The path therefore lies in `B Z B`. Absence of an accepting edge forces the costs to diverge, so the term avoids every fixed bad pattern and realizes the required downward comparisons. Together with the upward recurrence this computes `U₃` on arbitrary ground anchors.

## Recurrent anchors with one delimiter and several phases

Fix `j≥2`, data alphabet `A` and a fresh letter `#`. Let `p_i` for `i∈I` be a finite palette of ground terms over `A`. Put `μ(i)=#p_i`. Use one or several fixed anchors `μ(T_h)` where the `T_h` are ground terms over `I`. We seek **one** point `x` of specified finite action with `x≤ⱼμ(T_h)` for every `h`.

Use the following checkable promise. Color each `i` by the complete Boolean Σ_{j−1} theory of `p_i`, identifying colors by the two directed tests on the given ground terms. For each `h` give a nonempty finite color word `R_h`. The colored `T_h` must belong to the clopen lift of `R_h^*` and have unbounded length, meaning that its factorial approximants have lengths tending to infinity. Both tests on the supplied terms are finite. In particular **every single powered phase list** `(#p₁⋯#p_k)^ω` qualifies, regardless of the lower theories of its phases. If the palette has a single lower theory then the skeleton may be any infinite ground ω-term. The terms may use the same delimiter at every phase.

The reduction uses the simultaneous spectra for strictly smaller payloads. For every nonempty `S⊆I` and every data action `s` compute whether

    α(q)=s,            q≤ⱼp_i for all i∈S.                        (1)

Take one such `q` for each successful pair. A letter of a new alphabet `J` is a successful pair `(s,S)`, with action `α(#) s`. Each `S` is monochromatic since (1) forces both directions one level lower. The following test is exact.

* Compute the marked patterns of each `T_h` using only the two gap values empty and nonempty. Allow a selected target letter `i` to be read as any `(s,S)` with `i∈S`. Intersect the resulting regular pattern languages on `J`.
* Apply the preceding finite distance-automaton calculation to this intersection and the desired whole action. Return its successful actions. For a successful skeleton term substitute the chosen `#q` at each letter. This gives ground witnesses whenever the payload calls give ground witnesses.

**Necessity.** Fix all the true comparisons at the prescribed action. The source is in the clopen stream language `(# A*)*` and has infinitely many delimiters, since failure of the initial syntax or having fewer than a specified number of delimiters is detectable at Σ₂. For finite data words `v` we can choose one finite family of Σⱼ tests `ℱ` so that

    S(v) = {i : every test in ℱ true at v holds at p_i}

always gives a successful pair `(α(v),S(v))` when nonempty. Indeed for each failed pair `(s,S)` and every point in the compact `s`-fiber choose a positive neighborhood excluding some `p_i` with `i∈S`. A finite subcover suffices. Take the union of these finite lists over all failed pairs. No algorithm for guessing a complete theory of an arbitrary point is required.

Approximate the source by finite streams of the prescribed action. For each selected payload `v` impose the conjunction of the tests in `ℱ` true at `v`. A request for a finite list of selected tokens with those tests and with empty or nonempty stream gaps is a Σⱼ test. Interpret data tests on the larger alphabet and intersect with `A*`. Concatenate these complete tokens with the prescribed gaps, which are either empty or streams beginning with `#`. This also handles the two exteriors. Each such request on `μ(T_h)` holds exactly when its skeleton has a matching pattern. For finite skeletons this follows by uniqueness of complete tokens and clopenness on their payloads. For profinite skeletons use continuity and regularity of the matching-pattern test.

For each bounded number of marks only finitely many requests occur. Thus on all sufficiently late approximants every request of that size transfers to every target. The one-mark requests guarantee nonempty `S(v)` throughout. Decorating these approximants by `(α(v),S(v))` gives words of the requested action avoiding all bad patterns up to the bound. This proves necessity by the cost criterion.

**Sufficiency.** Fix one target, with period `R` of length `k`. Write `U` for the successful decorated skeleton. All its finite marked patterns transfer with the indicated compatibility. We may work on sufficiently late factorial approximants of `U,T`. For any fixed mark bound the transfer holds simultaneously for **all** patterns up to that bound, since these form a finite list of clopen tests. The target color word is an exact power of `R`. The source also has length tending to infinity, since a bounded entire word could be marked with all gaps empty and would have to equal the infinite target in length.

Every contiguous window of `k+1` source colors occurs in the periodic target, and its prefix of length `k` matches the target prefix by requiring an empty initial gap. Consequently its entire color word follows this periodic sequence. A length-`k` window determines the next color even if the listed period is nonprimitive. This argument applies to each anchor separately.

Fix one raw Σⱼ test, written as a finite union of marked products with Boolean Σ_{j−1} gaps. Take a single finite aperiodic quotient `β` recognizing these gaps whose fibers are Boolean Σ_{j−1} languages, using the syntactic quotients and Boolean closure. All complete tokens of a given color have the same `β` value, including the chosen source tokens by (1). In the periodic sequence of these values there is a bound `N≥k` such that two intervals of lengths at least `N` with the same first and last `k` colors have equal products. Indeed reduce to the primitive period of the color word. The first and last windows determine the two residues, and the powers of each period product are eventually constant.

Consider a successful marking of one of the raw products on the substituted finite source skeleton, retaining the actual profinite payloads. The marks can be assigned to individual tokens by approximating all payloads simultaneously, fixing their grouping and the finite partial gap values along a subsequence, then taking compact limits of the cuts. Select every token carrying a mark. In each intervening or exterior run of unmarked tokens select its first and last `N` tokens or the whole run if shorter than `2N`. The number selected is bounded solely by the raw test and `N`. Transfer this skeleton pattern, including all empty and nonempty gaps. Each short run then has identical length and colors. A long run has matching first and last windows and sufficiently many tokens on both sides, so its product in `β` agrees, including when there are no raw marks.

Within each marked token transfer its marked subfactorization with exact `β` gap values using `#q≤ⱼ#p_i`. The subfactorization is a Σⱼ request because the fibers are at the Boolean lower level. Rejoin the fragment ends and the intervening unmarked runs. The entire raw marked product holds with the same gap values. This proves transfer of the fixed test on all sufficiently late approximants, hence on the limits. It proves the comparisons to every target for the **same** substituted source.

This gives a recursive procedure whenever all simultaneous calls (1) are available. The next family supplies a seed with strict comparisons at level three.

## A finite list of source theories for rank-one token skeletons

Suppose one prescribed target has the form `μ(T)`, with a fresh delimiter as above and

    T = u₀ v₁^ω u₁ ⋯ v_m^ω u_m,

where the skeleton words are finite and each `v_i` is nonempty. Additional prescribed targets may be arbitrary ground terms over the same raw alphabet. Assume the following about the payloads of this first target.

1. Distinct labels have distinct Boolean Σ_{j−1} payload theories.
2. Each `p_i` is downward rigid at level `j`, meaning that `q≤ⱼp_i` implies full first-order equivalence. Its action set `D_i={α(q):q≡FO p_i}` is computable with one ground term per action.

Then the simultaneous downward problem has a finite list of candidate first-order theories with computable action sets. The first target itself can have strict lower comparisons.

**Decoding the source.** Choose a finite disjoint Boolean Σ_{j−1} classifier on data words, with class `i` containing `p_i` and a possible residual class. These tests exist by pairwise distinction and can be found by enumeration. If `x≤ⱼμ(T)`, each actual complete token of `x` has a payload below some `p_i`. Otherwise a finite intersection of positive tests separates that payload from all the `p_i`, and the occurrence of a complete token passing the intersection contradicts the comparison. Use the same stream syntax and exterior treatment as in the previous proof. Thus a payload lies in the uniquely specified class and is first-order equivalent to the corresponding `p_i`.

Take any sequence of finite streams converging to `x` and decode by this fixed classifier. Eventually no residual label occurs. For every fixed finite aperiodic observer `γ`, eventually every payload labeled `i` has `γ`-value `γ(p_i)`. Also eventually every such payload has `α`-value in `D_i`. A contrary subsequence would give by compactness a complete token factor of `x` violating one of these conclusions. The same argument works for a last token by fixing whether the suffix is empty or begins with `#`.

Every finite request for specified labels at ordered positions, with specified adjacency and endpoint conditions, transfers from the limiting source to the target. Indeed the selected classifier tests are at the Boolean lower level, and whole-token gap requests are positive at level `j`. In particular any fixed request absent in `T` is eventually absent on the decoded finite streams. This is **one-way** transfer. For a finite `T` it forces that exact skeleton by marking the whole source and using a length upper bound. We now suppose `m≥1`, so the decoded stream lengths diverge.

**Bounding the possible skeletons.** Choose `k≥1` divisible by every period length `|v_i|`. A window of length `k+1` is good if it occurs on one of the two-sided periodic words with periods `v_i`. The good edges on length-`k` window states form disjoint directed cycles. A length-`k` prefix determines the entire two-sided periodic word in that phase, since all periods divide `k`. The suffix determines it as well. All other edges are called bad.

On factorial approximants of the target all bad edges start in bounded clusters at the seams of the repeated words, including the initial and terminal pieces. Indeed a window internal to one repeated word is good. A start outside these interiors lies in some `u_i` or at most `k` slots to its left. Include the two exterior endpoints as virtual boundaries. For example

    b = 2 + ∑ |u_i| + 2(m+1)(k+1)

bounds the number of bad edges and the diameter of every such cluster, including the exterior boundaries. Distances between distinct clusters tend to infinity. We use coordinates on the path of length-`k` windows, starting at 0 and ending at length minus `k`; this shifts the final endpoint by only `k`.

Consequently, eventually the decoded sources have at most `b` bad edges. Otherwise the presence of `b+1` ordered bad windows would transfer. This is a finite union of requests, by enumerating the labels, ordering, and overlaps of their finitely many positions. Thin to a constant bad-edge list including the actual window states and the boundary states. Each successive distance between these edges and boundaries can be taken constant or divergent. Every constant distance is at most `b`: a larger fixed distance is itself a forbidden finite request, marking the entire interval and pinning the relevant endpoint when necessary. This leaves only finitely many choices of finite good paths. Each divergent good path runs around a known cycle. Fix its start state and its final residue modulo that cycle length on a subsequence. Its contribution to the emitted skeleton letters is first-order equivalent in the limit to a power `c^ω` followed by the fixed residual prefix of `c`, where `c` is the cycle word starting in that state.

Enumerate this finite list of descriptions, retaining the initial `k` letters and the letter emitted by every bad edge. Each description gives a skeleton term `V`. The preceding observation for all aperiodic observers shows `x≡FO μ(V)` for one description. No uniform choice of a finite observer distinguishing all theories was used.

**Action sets and filtering.** Replace each occurrence of `i` by the finite action set `α(#) D_i` and multiply these sets along the description. At each divergent cycle with one-round set `F` use the eventual tail union

    ⋂_{n≥1} ⋃_{r≥n} F^r

before the residual prefix. This is computable from eventual periodicity in the powerset monoid. It contains every limit action of that cycle run. Conversely any selected action is realized by the prefix-loop-suffix construction above on arbitrarily long strings over `F`, choosing ground payload representatives separately for every finite occurrence in a round. The loop is nonempty, so in every aperiodic image its expansion is equivalent to the intended infinite cycle. This proves that all enumerated actions for that description have ground representatives first-order equivalent to `μ(V)`. Retain a description precisely when `μ(V)` is below **every** given anchor. These are comparisons of specified terms, decidable by the [ground ω-inequality theorem](https://doi.org/10.1515/forum-2016-0028). The test filters any extra descriptions admitted by the coarse bound. Thus all and only the required actions are returned.

## A strict seed and a terminating level-four application

Here is a concrete supply of rigid data at `j=3`. On `{a,b}` put

    Q=(ab)^ω,       P=(ab)^ω a (ab)^ω.

They differ on the Σ₂ test for an `aa` factor. Every word below either at level three agrees on all Boolean Σ₂ tests. For `Q` this forces an arbitrarily long alternating word starting with `a` and ending with `b`. For `P` it forces the same endpoints, no `bb`, exactly one `aa`, and that defect arbitrarily far from both endpoints. The exceptional positions, including two possibly overlapping occurrences, and bounded distances from an end are tested by finitely many marked adjacent letters. Thus the respective finite approximants eventually have form `(ab)^r` or `(ab)^r a (ab)^s`, with all displayed exponents diverging. This proves downward rigidity and computes the exact action sets by eventual unary cycles, choosing terms `(ab)^{ω+t}` to realize each residue independently. Finite literal payloads are also rigid with singleton action sets. The [visible-cycle and bare rank-one proof](sigma4-visible-anchored-rigidity.md) gives additional rigid payloads. More generally, the [rank induction](sigma4-ground-anchor-rank.md) directly supplies a terminating simultaneous downward call at level three whenever **any one** of its targets has rank at most two, with arbitrary additional fixed anchors.

Write `y=#P`, `d=#Q`, `Z=y^ω`, and `X=Z d Z`. Since `a≤₁(ab)^ω`, the polynomial inequality gives `Q≤₂P`, hence `Z≤₃X`. They are first-order distinct because only `X` has a complete token without `aa`. The rank-one skeleton algorithm applies to `X`, so this seed includes a strict comparison at the same level used by the recurrence.

One decidable input class is specified by finite recursive descriptions. At a simultaneous downward call choose one of these direct seeds, or use the periodic-color construction with every nonempty simultaneous subcall on the payload palette certified by smaller descriptions. Each periodic-color step uses a fresh delimiter relative to the next data alphabet. The number of subsets is finite, and recursion strictly decreases the description height. A work-sharing implementation may reuse results for duplicate calls. At the outer level accept any ground source for which every powered subterm has such a description for its `L₃` call, also allowing the elementary rigid bases directly. The upward recurrence computes the exact `U₄` actions, including witnesses. No bound on the number of repetitions or on the finite observing monoid is needed. The shape checks, color comparisons and finite-action tests are effective for these declared bases and constructors.

For instance take a fresh `$` and `B=($X)^ω`. Its outer downward call uses a one-phase list with payload `X`. The inner powers use the rigid or rank-one cases. The resulting upper spectrum contains the action of

    B ($Z) B.

Indeed `$Z≤₃$X` and the polynomial rule yields the claimed level-four comparison. The target has a complete dollar block all of whose hash tokens contain `aa`, whereas the source has none. An aperiodic observer can distinguish them. Thus this term class permits strict level-four comparisons and shared old anchors in repeated applications. All successful fresh ports still admit ground witnesses, so the construction gives a terminating subroutine within the [equation-register kernel](sigma4-equation-register-compilation.md).

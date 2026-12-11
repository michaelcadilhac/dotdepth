# Staged comparison certificates for directed separation

This handoff specifies the verifier and search on pure-order `Σ_j[<]`, with `Σ₄[<]` as the original target. **The verifier is effective and sound. The independently audited all-level proof establishes scalar completeness, hence termination of the search on every finite input.** It supplies ground witnesses, which the staged calculus already accepts. Section 9 states the scope of that result and links the separate finite algorithm. [Completeness proof](all-level-compact-feedback-proof.md) · [Independent audit](all-level-compact-feedback-independent-audit.md)

Start with the [direction conventions](#1-problem-and-direction-conventions), the [algorithms](#3-verifier-and-search), and the [cost pullback](#4-effective-pullback-of-arbitrary-regular-costs). The later sections collect [reproducible examples](#5-reproducible-examples-and-what-they-establish), [restricted extraction results](#7-extraction-theorems-for-restricted-classes-and-limits-on-extending-them), and the [completeness theorem and current scope](#9-completeness-and-current-scope).

## 1. Problem and direction conventions

The input is a finite alphabet `A`, a finite monoid `M` given by its multiplication table, and the images of the letters for a morphism `α : A* → M`. Replace `M` by the reachable image if necessary. An element `e` is idempotent when `e²=e`. The verifier allows groups in `M`. Some examples and partial lemmas use aperiodicity, meaning that powers of every element eventually stabilize, or the stronger identity `x² = x³` for every element. Those assumptions are identified where used.

`Σ_j[<]` is the class defined by first-order word sentences with at most `j` alternating quantifier blocks starting existentially, with order and letter predicates. The dual class is `Π_j[<]`, and `BΣ_j[<]` consists of Boolean combinations of `Σ_j[<]` tests. Regular languages are clopen in the free profinite monoid `Â*` after taking their closures. A profinite word specifies compatible values in all finite monoid quotients of `A*`. Multiplication and evaluation in any one finite quotient are continuous. The operation `x^ω` is the limit of `x^(n!)`, whose value in each finite monoid is the idempotent power of the image of `x`.

Write `u ≤_j v` to mean that every `Σ_j[<]` test holding at `u` also holds at `v`. This fixes the direction throughout the handoff. A separator of `K` from `L` must contain all of `K` and avoid all of `L`. The graph sought is

```text
P_j(α) = {(s,t) : α⁻¹(s) cannot be Σ_j-separated from α⁻¹(t)}
       = {(α(u),α(v)) : u ≤_j v}.
```

For the second equality, one direction follows by transfer along the comparison. Conversely, if every candidate pair of points in the two clopen fibers can be distinguished in the indicated direction, first use compactness of the second fiber to intersect finitely many tests at each point of the first fiber. Then use compactness of the first fiber to take a finite union. Both operations stay in `Σ_j`.

Three assertions throughout the work have different scopes.

| Assertion | Quantifiers and evidence |
| --- | --- |
| A semantic graph edge | Some profinite words in the prescribed fibers compare. Any representatives are allowed. |
| An edge in the certificate calculus | Some finite checked derivation realizes the two actions and comparison. The currently constructed lower graph contains these edges. |
| A claim about retained words or a fixed presentation | Prescribed words, equations, tapes, address layouts, or cut schemes must be preserved. An obstruction here can disappear when representatives or presentations change. |

In particular a rejected certificate, a timeout, or failure to preserve a fixed word gives no exclusion of an edge in `P_j`.

### Polynomial insertion and shared words

For `i ≥ 1`, use the polynomial insertion rule

```text
w ≤_i u  implies  u^ω ≤_(i+1) u^ω w u^ω.
```

This is the polynomial-closure direction for `Σ_(i+1) = Pol(Π_i)`, where polynomial closure forms finite unions of marked products. A game proof compares a long run of `u` with two long runs and the inserted `w`. Answer cuts in identical copies and retain the insertion between long flanks in one residual. After the switch, the reversed lower game uses `w ≤_i u` in the middle and matches long identical flanks on both sides. The retained copy counts give arbitrarily large fixed-rank bounds as the powers tend to `ω`. Also, `u ≤_(i+1) v` implies both comparisons at level `i`, since `Σ_(i+1)` contains `BΣ_i`. In particular it implies the reversed lower comparison `v ≤_i u`.

Products and `ω`-powers preserve a fixed level comparison. Transitivity uses the actual middle word. At level four, from `w ≤_3 u`, `u ≤_4 v₁`, and `u ≤_4 v₂` on the same `u`, insertion and two powered replacements give `u^ω ≤_4 v₁^ω w v₂^ω`. Arbitrary independent witnesses of the three scalar edges do not furnish this joint premise. Section 6 gives a separate scalar release in a special case.

## 2. Certificate format

A certificate is finite. Its derivation records named roles, their finite actions, and directed comparisons or equations about the same tuple. A role can be a literal, a verified ground `ω`-term, a product or power of named words, a wire of a staged circuit, or a derived marked interval from such wires. Reused names denote the same word. Independent bindings start with disjoint names. Equality of monoid actions alone cannot merge names. When using a named-word derivation, distinguish literal equality in the free profinite monoid from agreement on every FO test. For example aperiodic absorption supplies FO agreement, while a group-bearing observer can distinguish the literal profinite words. Ground comparison certificates use finite proof rules and the known decision procedure for `ω`-inequalities at any fixed Straubing–Thérien level. Literal identities likewise require a valid check for the equation asserted.

In the effective verifier the equation syntax is explicit. Accept syntactic sharing or actual wire copies, equations constructed by product and power, and instances of a fixed sound finitely checkable identity rule set, such as associativity, idempotence of an `ω`-power and rotation `x(yx)^ω=(xy)^ωx`. A supplied regular equal-letter order-preserving bijection of two emitting address sets, checked for totality, injectivity, surjectivity and order preservation on the guard, can certify literal identity of the emitted words on that guard. The available regular checks use address automata and synchronous projection. An arbitrary equality between profinite outputs requires an allowed finite derivation before either name can replace the other. Same-action or FO-agreement facts never serve as literal equations.

### Automatic tapes and addresses

- Start a binding with one freely chosen finite tape. The tape alphabet can include guards, advice, or additional synchronous data. An automatic output has a fixed finite number of digit tracks, each as long as its input tape, and a finite automaton reading the input and all tracks synchronously. An accepted address emits a letter or an empty output. Its state transitions and accepting output data determine the emission.
- Output order is **track-major**. Compare entire first digit words lexicographically, then entire second digit words if tied, and so on. Within a track comparisons read from left to right. Finite component tags or individual copied fields can be coded with additional digit tracks and finite guards. Suppressed positions contribute no letter.
- An output word may be a new tape. A finite circuit can be evaluated as a chain of record maps carrying tagged copies of earlier fields. A literal copy is a construction of the actual same finite word. Marked occurrences in distinct copies are still distinct positions. The joint realization uses a single selected base tape per tuple. Independently bound tuples can be combined with separate tagged fields and a joint test.
- Products, powers, and insertion can be checked as algebraic steps on named words. If later certified residuals must inspect such a word, materialize it with a corresponding finite scheme. Products use consecutive fields. Powers use increasing common exponents and repeated copies. For endpoint actions one may use `D^n` with `D` divisible by the eventual periods of the chosen finite observers. This preserves those actions eventually, but need not converge to a prescribed literal profinite `ω`-power in all finite quotients. Any later tape-dependent use requires a valid wire identity or comparison scheme on the actual emitted words.

All finite observations of an automatic output pull back effectively. For an arbitrary finite monoid observer, enumerate the digit choices in address order and multiply their emissions. To eliminate the last address track, maintain for each automaton state the ordered suffix product over all continuations of that track. One input column updates this finite vector by multiplying the entries of its digit successors. This is a finite right-to-left computation for a fixed assignment of the other tracks. Repeat the elimination to obtain a finite observer on the input. Regular language guards, actions, and any fixed number of synchronous marked addresses fit this construction. Each such output map consequently extends continuously to profinite inputs. The effective cost counterpart is in section 4.

### Interval games on an actual stage

An interval is specified by cuts in one named emitted word. Each cut has an address or a distinguished exterior tag. Let `c_i(I,J)` be a supplied regular cost on annotated tapes for comparing those two actual intervals. A large value is a credit for many moves at level `i`. The tape and annotation guards are regular. Regular costs take values in `ℕ ∪ {∞}`. Write `f ≼ g` when on the indicated guard some nondecreasing correction `ρ` with finite value on each finite argument satisfies `f ≤ ρ(g)`. Equivalently, each subset on which `g` is bounded also bounds `f`. In particular `f` tending to infinity forces `g` to tend to infinity. Write `≈` for mutual domination. It preserves boundedness and divergence, including under the finite minima and fixed projections used below.

For an emitting point `p` in `I`, `I_<p` and `I_>p` are the strict residual intervals. Write `ℓ(p)` for its letter. The local obligations at level `i` are

```text
c_i(I,J) ≼ inf_(p in I) sup_(q in J with ℓ(q)=ℓ(p))
                      min(c_i(I_<p,J_<q), c_i(I_>p,J_>q)) .

If i>1, c_i(I,J) ≼ c_(i-1)(J,I).
```

Use `inf ∅ = ∞` and `sup ∅ = 0`, and assign zero when a needed residual is outside the admitted comparison domain. Check both implications throughout the regular guarded domain, including tapes outside the range of earlier maps. Comparison at a weaker level in the same direction is an ordinary game restriction. Each selected source position must have an equal-letter answer allowing both residual games. A switch reverses the roles and lowers the level. Induction on the move bound and then the number of switches shows that divergent credit transfers every fixed-rank test of the indicated fragment. At level one this includes scattered-word matching. Finite products of interval games are justified by the ordered-sum strategy at the same rank, without charging one unit of rank per component.

Credits can be specified in cost MSO or a regular-cost automaton representation. A simple nondeterministic `B`-automaton suffices for explaining the pullback: each counter increments, resets, or idles, and each increment is checked. A run costs the maximum number of increments of any single counter in one reset-free segment, including the exterior segments. Minimize over accepting runs and give cost `∞` if no run accepts. Equivalent representatives use uniform corrections, rather than preserving exact numerical scores. Regular restrictions and minimum, maximum, infimum, and supremum over synchronous annotations are effective in cost MSO. Boundedness and domination have effective standard regular-cost tests. Unboundedness on a regular cell is the negated boundedness test on that cell. [Regular-cost algorithms and models](https://lmcs.episciences.org/1221) · [Automatic interval credits](_archive/sigma4-automatic-address-credits.md)

## 3. Verifier and search

The main algorithm does not require a finite cap on stage count, address dimension, or the number of certificate descriptions. Each submitted description has finite size and its verifier terminates.

```text
Verify(j, α, D):
  Parse D as a finite derivation of simultaneous named facts.
  Check literals, ground derivations, equations and algebraic inference.
  Require the same word at any reuse or transitivity join.
  For each staged binding, run VerifyTape on the complete tuple.
  Check every reported conclusion and its two prescribed actions.
  Return exactly the verified level-j conclusions.

VerifyTape(j, α, circuit, claims):
  Check the circuit, address and interval domains, and exposed word identities.
  For each stage and each level i ≤ j:
    Check the cut and switch obligations for the supplied local schemes.
    Record all required root credits at that stage.
  Compile all regular guards and action constraints to local cells.
  For each record map y = F(x), working backwards through the stages:
    Pull the cell on y back exactly to x and intersect the local cell on x.
    Pull all outstanding regular costs on y back to x up to ≈.
    Keep the root obligations already on x as well.
  In the joint base cell test unboundedness of the minimum of all costs.
  If no costs are required, test nonemptiness of the joint cell.
  Accept exactly when every check succeeds.

FindPairs(j, α):
  L := {(s,s) : s in M}
  U := M × M
  Enumerate finite certificates and Σ_j sentences fairly, by encoding length.
  For each accepted certificate, add its verified endpoint pairs to L.
  For each sentence, construct a finite automaton for its language V.
  Remove (s,t) from U if α⁻¹(s) ⊆ V and V ∩ α⁻¹(t) = ∅.
  Return L when L = U.
```

The last two tests on a sentence are finite automata inclusion and emptiness checks. The accepted `VerifyTape` joint minimum supplies one sequence of tapes along which all required comparison credits diverge, with all regular guards and finite actions fixed as specified. Extract a simultaneous convergent subsequence of the finitely many role words. Every comparison transfers its fixed-rank tests, and continuity preserves the literal finite-wire operations and the finite actions. The algebraic proof rules carry these facts to the reported conclusion. Consequently `L ⊆ P_j(α) ⊆ U` always. Every separable pair eventually leaves `U`, and the all-level completeness theorem supplies a finite ground certificate for every true ordered pair. Since there are finitely many pairs, equality eventually occurs. Agreement of two successive approximations, or a long interval with no changes, supplies no stopping rule.

### Optional finite markings and derived comparisons

For the validated residual calculus, allow a **fixed finite tuple** of endpoint addresses, occurrence marks, and finite-alphabet annotations on chosen stages. Carry a newly created position forward by decorating its unique emitting address and copying the mark in later records. Use distinct occurrence bits when selecting distinct copies of one field or different occurrences of a library block. At a product, copy, or library event, guard the required correspondence by its actual component and address. An exterior cut is given its own tag. A fixed set of interval actions is just an additional regular observer.

At the last stage add its guard as a cost valued `∞` on success and zero on failure. Take the minimum of **all** costs on the same marked assignment before supremizing over the local guesses. Pull that regular cost back through the decorated map. At the preceding stage combine with its still-required local obligations before supremizing over its guesses. Iterate to the base. Each stage's finite tape gives only finitely many choices of annotations, so each successful finite threshold has a simultaneous witness. This is existential projection of annotations, with regular tests on the actual stages. An annotation selected on a later stage need not be a regular function of an earlier tape.

The checked derived schemes include literal identity and copying, products with finitely many cuts, transitivity through a named actual middle interval, clipping, erasing letters, matched runs, unequal long runs with matching partial ends, insertion, and automatic outer events carrying a finite library of previously proved blocks. In a library match, the supplied comparison must apply to the two actual blocks. An internal move uses the inner game and combines its two residual fragments with the outside residual event runs. Empty emissions carry no moves. The numerical credit of a fixed derived scheme has a finite maximum over cases and a fixed number of existential address choices, taking a minimum of guarded local costs. The original local implications must still have their universal cut and switch checks. In particular an arbitrary derived formula with an unverified cross-stage universal move is outside this extension. [Finite marking and residual proofs](_archive/sigma4-staged-residual-extraction.md) · [Independent audit](_archive/sigma4-staged-pullback-independent-audit.md)

## 4. Effective pullback of arbitrary regular costs

**Audited theorem.** For each fixed track-major automatic output map `F` and every regular output cost `c`, construct a regular input cost `g` such that `g(w) ≈ c(F(w))`. Extra synchronous input tracks are allowed. This covers, for example, the distance-automaton cost given by the minimum number of marked transitions over accepting runs. The earlier sufficient-count test was a provisional restriction. The current verifier pulls every regular root cost back directly, with no supplied minorant or additional guard required. This is a theorem about a specified automatic map and specified regular cost. It gives no automatic presentation of arbitrary witness words or regular representation of an arbitrary semantic predicate. [Theorem and construction](_archive/sigma4-staged-regular-pullback.md) · [Independent audit](_archive/sigma4-staged-pullback-independent-audit.md)

### Constructive routine

```text
PullCost(F, c):
  Represent c by a simple B-automaton.
  If there are no address tracks, evaluate the finite output observation.
  Otherwise, form the trie of the first address track.
  Enumerate run summaries: two boundary states, and for every counter
    a reset flag and positive-increment flags for the first and last segments.
  For each summary s, recursively pull back the cost of min-cost accepting
    runs on the remaining tracks restricted to boundary data s.
  Construct a finite game on the input tape:
    Min announces all child summaries before Max chooses a child.
    Check their concatenation at the node and the prescribed leaf summary.
    Charge the maximum of the leaf cost and the branching cost of a single
      coherently tracked global reset segment, maximized over such segments.
  Express the finite tape game's value up to uniform correction as a regular cost.
  Return that representative.
```

Tags can use a leading track whose first digit is active. The empty tape has a fixed output and is a separate finite case. A leaf of the first-track trie is an entire ordered block on the remaining tracks. The selected outer digit word enters each recursive call on a **synchronous** track. Do not serialize separate copies of the input tape to expose the tracks one by one. Even equality of two binary digit words cannot be checked by a finite scan that receives the two words on successive tape copies.

At the root the run states must be initial and accepting. Internal state pairs must concatenate, and the three flags for each counter compose using resets and the boundary pieces with increments. At a leaf use the recursive cost for the chosen summary. Missing restricted runs and failed checks cost `∞`. Min commits all siblings before the choice so the successful branches describe one consistent summary tree. The contributions of adjacent blocks to each counter segment are joined across the last and first boundary pieces, identifying them inside a reset-free block. An internal segment in a block cannot extend outside it.

For a particular segment `S`, count the maximum branching depth of its contributing first-track blocks. Along a chosen path, follow a single segment through the boundary pieces and charge one when at least two children have positive contributions to that segment. The path may begin strictly below the root, and the counter and segment are chosen in the payoff **after** the play. The minimizer does not learn which segment will be challenged. If `B` is the largest such branching depth and `d` bounds the trie degree, each segment meets at most `d^B` contributing blocks. This follows by contracting unary nodes of the contributing subtree. Conversely branching steps give distinct contributing siblings. The payoff can check the segment trace by finite span annotations on the play and take the maximum as a regular cost. If `L` is the largest minimum local completion cost and `M` the cost of the concatenated run, then

```text
max(L,B) ≤ M ≤ L · d^B.
```

Conversely an accepting run supplies all consistent summaries. Optimizing the worst payoff therefore gives the original minimum run cost up to uniform corrections. The finitely many summaries allow the same corrections for all leaves. The recursion decreases the number of tracks and does not assume exact numerical equality.

To compile the tape game's value, take a simple hierarchical history-deterministic `B` monitor for the regular play cost. Its online resolution on any uniformly bounded family of plays costs a uniform correction of that bound, and every bounded valid run bounds the play cost. Let Min choose the monitor transitions as part of the game. The arena on each fixed tape is acyclic and has fixed finite width per column, with counters as payoff data. On the region where acceptance is possible, positional Min tables suffice up to a uniform correction. One finite proof starts from a strategy of bound `N`, chooses at every reached vertex a compatible history with lexicographically greatest incoming counter vector, and uses that history's outgoing move. During an interval without reset of a given counter, the higher-priority part of the representative vector is nondecreasing and an increment of that counter makes it strictly increase. With `h` counters the resulting bound is at most `(N+1)^h`. Losing terminals can stay in the formula with infinite cost. Encode finite tables by a fixed alphabet per input column. Take the infimum over legal tables and supremum over consistent finite plays, charging accepted plays by the maximum counter and reset-free segment. Those annotations and extrema are effective cost MSO. This finishes the construction used in `VerifyTape`.

## 5. Reproducible examples and what they establish

Examples here test the proof format. The commands are documented below for reproduction from the workspace root. The handoff does not require rerunning established checks.

### Strict comparisons on two stages

Let the base tape be unary of length `n ≥ 1`. A binary address track makes the next tape `b^(2^n)`. A ternary address track on this actual next tape makes `c^N`, where `N = 3^(2^n)`. The two roles `c^N` and `c^(N+1)` have a joint comparison in both directions at every fixed FO level in the limit. The advancing root cost is the second tape length `2^n`, with a regular input representative growing with `n`. The observer counting `c` modulo two gives different actions. The group example has ordinary ground replacements for the same scalar actions, such as `c^(ω+1)` and `c^ω`.

For a strict directed comparison at each level, use instead these finite outputs of the second stage, with fresh `f_i`:

```text
U₂ = (ab)^N                  V₂ = U₂ a U₂
U_(i+1) = (f_i V_i)^N        V_(i+1) = U_(i+1) f_i U_i U_(i+1)
```

The base `a ≤₁ ab` and the repeated-copy insertion argument give `U_i ≤_i V_i` in the limit on one common tape sequence. For reverse separation take `K₂` to be occurrence of adjacent `aa`, and `K_(i+1)` to test for a gap between consecutive `f_i` letters whose payload fails `K_i`. Each `K_i` is in `Σ_i`, fails on `U_i`, holds on `V_i`, and has syntactic monoid satisfying `x²=x³`. The identity follows because two copies already expose every possible adjacent pair or delimiter gap that a third copy could contribute. In this observer compute the endpoint actions by replacing every `N` in the expression by `2`. An added count of the newest marker modulo three gives residues `0,1` for levels `i ≥ 3`, and its joint actions can be computed at `N=3`.

There is a proved difference at the **retained witness** level. A successful one-stage certificate has some limiting realization whose letter counts agree with rational numbers in the `p`-adic integers for all but finitely many primes. Agreement means the same congruences modulo every `p^m`. The construction uses a common sharp witness, one finite product-and-power expression unfolded at growing factorial exponents. Integral count matrices evaluate the unfoldings, and their rational Fitting projectors give the limits of factorial powers. The Fitting projector of a matrix projects onto its stable image along its stable kernel. Every limit of `3^(2^n)` avoids the rationality property: each fixed odd prime other than `3` eventually sees odd multiplicative order. For a nonzero rational `a/b` other than `±1`, odd prime divisors of `a^(2^m)+b^(2^m)` produce arbitrarily high even orders. The values `0`, `−1`, and `+1` are excluded by unit, order, and bounded valuation checks respectively. The newest marker in the strict examples has the same count. This excludes retaining those limits in every realization of a one-stage certificate. It does not provide a strict gain in scalar coverage. [Constructions and count proof](_archive/sigma4-staged-address-search.md)

### Existing regression witnesses

| Case | Reproduction and scope |
| --- | --- |
| `M324`, pair `130→169` | The four actual tokens with common Boolean `Σ₂` type substitute into the documented strict ground pair. A certificate may use all four. The example excludes the specified binary-substitution calculus, including the stated identity `x²=x³`, and the staged candidate recovers it with the known ground proof. [Proof](sigma4-index-two-screen.md) · [Checker](check_sigma4_index_two_gate.py) |
| `M14694`, pair `1069→11400` | The known witnesses `w≤₃u≤₄v` use the same `u`. Insertion and the right powered replacement give the pair. This excludes the earlier opaque fresh-star calculus in the stated scope. It is already a ground case, and in its published sandwich one of the two upper scalars is the reflexive anchor. [Proof](_archive/sigma4-index-two-opaque-stars.md) · [Checker](check_sigma4_index_two_star.py) |
| Displaced one-limb comparison | Use the documented regular matching on the original emissions. The stationary return compiler failed on the prescribed layout, while this matching is admissible and the scalar pair itself has a common ground witness. [Proof and regression](_archive/sigma4-one-limb-stationary-obstruction.md) |
| Residual extraction | `PYTHONDONTWRITEBYTECODE=1 python proof-search/check_sigma4_staged_residuals.py`. The finite screen includes an `IIGGJJ` merge test and literal same-middle interval composition with erasure. It supplies high-credit implications as finite hypotheses and does not implement the general verifier or test endpoint completeness. [Recorded results](_archive/sigma4-staged-residual-screen.md) |
| Distributed dyadic insertions | `PYTHONDONTWRITEBYTECODE=1 python proof-search/check_sigma4_dyadic_insertions.py`. The sequence has unbounded gaps and recurring short spacers, yet its scalar actions replay using ground comparisons. Evaluate full transition actions, including states other than the initial state. [Recorded results](_archive/sigma4-dyadic-insertion-screen.md) |

Checker paths in the table are relative to this document. When invoking a checker from the workspace root, prefix its filename with `proof-search/`.

The names `M324` and `M14694` refer to the sizes of specific recognizing monoids. In each case the arrows use zero-based breadth-first enumeration of the transformation monoid of the minimal automaton with the checker’s generator order. A transition action acts on **all** states of that automaton. The following language descriptions identify the examples without needing a saved multiplication table.

- For `M324`, use the alphabet `{#,a,b}`. Read a token as `#` followed by a binary payload up to the next `#` or the end. The first and last adjacent equal-letter pairs give two bits, each zero for `aa` or an absent pair and one for `bb`. Name the four bit pairs `00,01,10,11` by `A,B,C,D` in that order. Accept the empty word and complete token streams whose label words have no factor `C A* D`. Take the syntactic monoid of that language, with letter order `#,a,b`.
- For `M14694`, first define `Cycle(s₁…sₖ)` as the words whose compression of each equal-letter run to one letter is in `(s₁…sₖ)*`. A decoded frame is `p s h t q s' o`, with side words `s,s'` over `{u,v,w}` and work word `t` over `{a,b,c,C,D}`. A side succeeds when it is in `Cycle(uvw)`. Work is positive when a consecutive `C,D` pair in its projection to `{C,D}` encloses a gap in `Cycle(abc)`. Class `A` has two failing sides and negative work, class `B` has two failing sides and positive work, and class `G` has two successful sides and work in `Cycle(CbDac)`. The two decoded languages are `(A∪B)*` and `A*G⁺B*`. On raw input the gates `p,h,q,o` emit themselves and clear a bit, while `#` sets the bit and emits nothing. Each data letter clears the bit and emits itself only if the bit was set, with `0` always silent. Start at bit zero. Take the joint syntactic monoid of the inverse images of the two decoded languages, using the generator order `p,h,q,o,#,0,a,b,c,C,D,u,v,w`. A joint syntactic monoid uses the equivalence of words that agree on membership in **each** language in every two-sided context.

## 6. Scalar releases and same-level covering reductions

### Independent release when both loop equations hold

Fix `k ≥ 2`, `W = Σ_k`, and `C = Σ_(k−1)`. Suppose `e²=e`, `iei=i`, and `jej=j`. From independently certified pairs `e→i` and `e→j` at `W` and `r→e` at `C`, all with the same finite observer, one can certify the **scalar** endpoint `e→irj` at `W`. No joint pivot or idempotence of `i,j` is required for this conclusion.

Choose actual words `A ≤_W I`, `B ≤_W J`, `R ≤_C Z` with actions `α(A)=α(B)=α(Z)=e`, `α(I)=i`, `α(J)=j`, and `α(R)=r`. Lower reversal gives `IRJ ≤_C AZB`. Put `U=AZB` and insert `IRJ` in `U^ω`. Use the two independent comparisons on the outside:

```text
A U^ω B ≤_W I U^ω I R J U^ω J .
```

Its target action is `i e i r j e j = i r j`. This supersedes the failed independent splice that put `e r e` next to the inner flanks. It gives the scalar endpoint, not an existence theorem for the originally specified simultaneous pivot. With only one loop the documented releases still need appropriately mixed premises, and the note gives counterexamples to dropping either of the particular remaining premises. A separate family over `x²=x³` is recorded for failure of the **specified one-arm-only scalar calculus** even with exact one-arm premises and arbitrary products. The staged verifier can represent actual two-arm comparisons. [Successful splice and exact hypotheses](_archive/sigma4-independent-loop-splice.md) · [Failed splice](_archive/staged-proof-search-handoff-addendum.md) · [One-arm scope](_archive/sigma4-scalar-interface-compression.md)

### Covering and mixed pivots

For regular `X,Y₁,…,Y_m`, a `W` cover of `X` avoiding the list of targets is a finite set of `W` languages whose union contains `X`, each member disjoint from at least one `Y_i`. Noncoverability is equivalent to one shared `x` in the closure of `X` with a `W` upper in the closure of every `Y_i`, by the same compactness and finite-lattice argument as for separation.

At `k ≥ 2`, covering reduces to a single ordinary two-language `Σ_k` separation query over a finite enlarged alphabet. The construction uses legal tokens `#payload$` colored `A,I,J,G` by three private gate tests. There are ground colored lifts with `G[x] ≤_W A[x]`, and `A[x] ≤_W I[y],J[y]` for `x ≤_W y`. Erasure to the input alphabet recovers the payload. To merge the first two targets, replace the source by `A(X)^+`, the combined target by `I(Y₁)^+ G(X)^+ J(Y₂)^+`, and keep other targets as all-`A` streams. A common source gives the new witnesses by one insertion and two powered flank comparisons. Conversely, if no single source token can serve both merged targets, two `W` tests cover the source payloads, each missing its respective target. The source then has the left test on the first token, the right test on the last token, or a right-to-left adjacency. The nonempty `G` stretch in the target prevents the adjacency, and the other two alternatives fail there too. Iterate the merge.

At `k ≥ 3` a related one-step reduction encodes one source with two `W` uppers and a `C` predecessor in `R` by `A(X)^+` and `I(Y₁)^+ G(R)^+ J(Y₂)^+`. For the reverse implication, if no mixed pivot exists a `C` separator selects the relevant tokens. Apply the cover argument to the selected subsequence. Excluding another selected token in a gap is expressible at the required level. Both reductions preserve aperiodicity and preserve `x²=x³` under the documented input hypothesis. They solve neither separation nor covering without an oracle for the same-level separation target. Proper projections, even with the documented complete lower Boolean agreements among the retained roles, can all be feasible while the full shared pivot is absent. [Covering, mixed reduction, and proofs](_archive/sigma4-covering-to-binary-separation.md) · [Proper projections](_archive/sigma4-proper-pivot-projections.md) · [Audit](_archive/sigma4-staged-pullback-independent-audit.md)

### What credited inverse extraction supplies

For an already **credited** comparison of the encoded instance, finitely many interval attacks suffice to locate a common source occurrence and all its payload matches. At a fixed residual bound, consider source occurrences admitting a reverse lower match from a `G` token in the mixed case. High root credit lets the first eligible occurrence match in `I` and the last in `J`. If none has both matches, two consecutive eligible occurrences admit an `I` then `J` pair. Their intervening target residual contains a complete `G` token. Switching and attacking it supplies a further eligible source occurrence between them, a contradiction. For ordinary covering all source tokens are eligible. Since only a fixed tuple of final matches needs to be witnessed, the selection made in the mathematical argument need not be an automatic set of marks.

Mark the common occurrence and its chosen matches, require divergence of all residual credits on that one assignment, then clip and erase fresh gate letters. The validated finite marking calculus in section 3 works across real shared staged fields and the specified derived schemes. It proves a certificate implication that can be iterated for merges. Generic semantic comparisons on unspecified words do not supply those residual credits. This direction yields no automatic selector for all later guessed addresses. [Credited inverse and limits](_archive/sigma4-covering-to-binary-separation.md#extracting-certified-comparisons-back-through-a-merge) · [Cross-stage residuals](_archive/sigma4-staged-residual-extraction.md)

## 7. Extraction theorems for restricted classes and limits on extending them

For this section, **content** is the subset of letters occurring in a word, a finite observation that extends to profinite words. A **directed star** is a finite list of comparisons from one actual source to several targets. The **upper rating** at a source is the set of actions of all its uppers. In a semigroup `Q`, let `Q¹` allow an identity in contexts. Green's order `a ≤_J b` means `a∈Q¹bQ¹`, or that `b` divides `a` as a factor with two contexts. Its equivalence classes are the `J`-classes. The `R` and `L` classes identify equal principal right and left ideals, and `H` identifies equality of both. An element `a` is regular in this sense if `a=ata` for some `t`. Some arguments use the group in the `H`-class of an idempotent. A **ground term** is a finite expression from letters, empty word, products and `ω`-powers, with rank the maximum nesting depth of `ω`.

### Scalar collapse, rulers, and rigidity

- **Audited identical-copy collapse.** A common base chosen by a regular joint objective, followed by fixed finite chains of concatenation, identical-copy powers, deterministic two-way traversals of repeated records, and arbitrary annotations under the stated joint regular objective, adds no scalar coverage beyond ordinary ground `ω` certificates. Along a subsequence keep a fixed finite expression shape, with each power count constant or diverging. In a finite observer, stabilize the residues of diverging exponents and replace them by `ω` plus the corresponding residue. Aperiodic observers see just the idempotent powers. The annotation lemma chooses structured labellings that project to the exact input and still make the joint objective diverge. Its length adjustment keeps a distinguished child with a variable run separate from the new repeated run. This theorem covers the group and strict two-stage examples in section 5, even though their prescribed words can exceed one-stage capacity. It does not cover arbitrary index-dependent block contents. [Proof](_archive/sigma4-staged-power-collapse.md) · [Audit](_archive/sigma4-staged-pullback-independent-audit.md#collapse-for-identical-copies-and-two-way-walks)
- **Capped skeletons.** A stream of blocks `a^i#` can be read as colors `min(i,m)`, with `m` beyond the initial transient of the action of `a`. A scan gives a continuous encoding. Tests with successor and endpoints on colors lift one level to pure order. For connected diagrams of levels at least three, a low-rank ground representative of one capped skeleton can give simultaneous ground scalar replacements. Use a powerset observer assigning each color all possible raw block actions, reconstruct desired members, then lift each retained action by literal blocks, large unary residues and loop pumping. The ordinary ruler `R_(n+1)=R_n a^(n+1)# R_n` has an eventually periodic capped skeleton and a rank-one ground representative. [Capped extraction](_archive/sigma4-capped-gap-extraction.md)
- **Modified ruler.** Put `d_n=n+1` at odd `n` and `d_n=1` at even `n`, and use `V_n=V_(n−1)a^(d_n)#V_(n−1)`. The gap at index `i` has length `d_(1+ν₂(i))`, where `ν₂(i)` is the exponent of two dividing `i`. Every cap at least two has a binary projection that records the parity of `ν₂(i)`. For each period `p` its `p`-periodic factors have a length bound, so its infinite skeleton has no ground FO type. Nevertheless each finite window repeats with bounded gaps, by translating it by a sufficiently high power of two. The regular `H`-class argument in the finite powerset observer gives scalar replacement for a connected diagram of levels at least three containing one such role. It stabilizes the `J`-class of long chunks and the first and last ideal classes from their respective end windows. The general sufficient condition is that the infinite capped skeleton's factors lie in the factor language of a uniformly recurrent infinite word, meaning each of its factors reappears with bounded gaps. The scope includes the stated periodic-position variants, not a claim of arbitrary recurrent extraction. [Modified ruler and recurrence resolution](_archive/sigma4-capped-gap-extraction.md#resolution-of-the-modified-ruler-by-recurrence)
- **Rigid words and powers.** A word rigid from below has every `Σ₂` predecessor in its FO class. The nested marker-stream theorem assumes the following stronger condition on every complete gap: rigidity from below, and, for each finite observer, simultaneous ground representatives of all predecessor actions with a common FO theory. Finite words and uniformly recurrent-factor points have both properties. If every finite truth-vector coloring of the gaps yields an infinite skeleton with factors from a uniformly recurrent word, the whole stream has the two properties, even with unbounded nested gaps and a group-bearing observer. The separate rigid-power proof starts only from hereditary rigidity from below, meaning that each actual factor has the first property. It shows that `x ≤₃ R^ω` forces FO agreement with `R^ω` for a finite product `R` of such words, and proves simultaneous action reconstruction separately. The higher-level version gains one predecessor-rigidity level after an unmarked power. These are extraction hypotheses for the specified classes. [Sparse markers](_archive/sigma4-rigid-gap-recursion.md) · [Rigid power descent](_archive/sigma4-rigid-power-descent.md)

### J-maximal sources and finite observations

For a sound reflexive product-closed graph, call a source bad when some true upper action is missing. There is also a simultaneous version in which its entire upper rating is missing from a downward and product-closed table. Compactness gives a bad source whose image in a chosen profinite quotient is `J`-maximal among bad images. Factors with image strictly `J`-above it are good, and the maximal bad image is regular. On a compact collection of good factors, finitely many positive neighborhoods can be chosen so each neighborhood has exactly the relevant finite set of upper actions. This finite cover does not fix the full lower Boolean theory of a replacement factor. Refining the observer can change which factors count as good and hence the maximal bad class. The gate family in the note also shows that `J`-maximality does not provide a uniform literal window scale for the visible-color observer. In that family even every representative of the two prescribed fibers has arbitrarily many long token gaps, and fixed literal blocks reveal incompatible delimiter classes. Treating a complete large payload as one block escapes that particular obstruction. [Maximal-source theorem and counterexample](_archive/sigma4-maximal-bad-source.md)

Some finite regions do permit stronger control. For example when all literal windows of lengths `L` through `4L` lie in one `J`-class of a finite observer, the proof in [uniform refinement](_archive/sigma4-uniform-refinement.md) gives FO-equivalent ground reconstruction while also preserving any additional finite lower Boolean observer selected later. The separate [recurrent-profile extraction](_archive/sigma4-recurrent-profile-extraction.md) uses a one-class condition in a visible powerset observer and a fixed-level finite placement property. The `J`-maximal lemma does not supply either window hypothesis. Nor does a joint upper rating alone justify preserving an arbitrary negative test when replacing all factors.

### New obstruction to a cost for a retained lower predecessor

At each `k ≥ 2` there are a **fixed** aperiodic regular language `R` and ground words `P_i,Q_j` such that some `y∈cl(R)` satisfies `y ≤_k P_i Q_j` precisely when `i=j`. Thus no finite multiplicative observation of the retained input determines this question. More strongly, no regular cost can recognize it by divergence on every convergent sequence of finite approximants, even up to a uniform correction. It already affects the level-three predecessor used in a level-four sandwich.

The macro example uses fresh `ℓ,z,r` and payloads over `{a,b}`. An enriched existential comparison from `ℓ{a,b}*r` to a limit of `ℓu_n z v_n r` exists exactly when the longest common **contiguous** substring of `u_n,v_n` tends to infinity. If an existential pattern can transfer, a window in its payload travels from left to right and the overlapping consecutive windows force a common substring. Conversely a sufficiently long common substring gives a gap to omit the `z` interval without changing any fixed tuple of signed order, adjacency or endpoint tests. For `u_n=(a^i b)^(n!)`, `v_n=(a^j b)^(n!)`, unequal periods bound common substrings because one cannot match the spacing between two `b`s. The fixed-width code at level two and the exact gate trace at higher levels lift this to pure order. A finite `B`-automaton cost on a product is equivalent to `min_q max(g_q(left), h_q(right))` over boundary states, up to the factor of two contributed by joining the two boundary counter segments. Finitely many bounded/divergent state signatures cannot distinguish the infinite diagonal matrix above. This obstruction concerns **synthesizing or recognizing a lower predecessor while retaining its specified upper word**. The regular pullback theorem still applies to regular costs on already supplied staged words and interval strategies. [Proof and exact finite threshold](_archive/sigma4-predecessor-cost-obstruction.md) · [Checker](check_sigma4_predecessor_overlap.py) · [Recorded checks](_archive/sigma4-predecessor-overlap-verification.json)

## 8. Presentation-constrained synthesis

These auxiliary results and proposals seek certificates from a given finite presentation of possible streams. They concern synthesis under presentation constraints, a different question from finding some ground witnesses for true endpoint actions. The visible-array and fixed/chosen-separator results below are documented in research notes. This handoff has no separate full audit verdict for those notes. The newer unrestricted-label, advised Skolem and positive-menu claims explicitly remain pending independent audit here.

| Scope | Recorded synthesis and its boundary |
| --- | --- |
| **Visible arrays** | One shared labelling of an array indexed by all `n`-bit addresses. Bodies have a fixed tree of ground leaves, explicitly delimited products and variable positive repetition counts. Score an equal-count or proven leaf comparison by `n`, an unequal count by the smaller digit length and a false leaf by zero. Bounded score yields a fixed separating test after taking a subsequence. Unbounded worst aligned score gives an automatic strategy via finite suffix relations and the component games. Effective hypotheses make the local failures visible to semantic comparison: end visibility forces an otherwise hidden bounded-score failure to occur at bounded ordinal distance from an end, and a second test uses growing windows of fixed visible headers in the interior. The headers in that test are label-independent. Outside the respective visibility hypotheses, synthesis on success is sound and failure of this synthesis is inconclusive. The construction also treats a stated one-scale expression syntax. [Visible arrays and both tests](_archive/sigma4-staged-visible-array-synthesis.md) |
| **Fixed separators on a one-track binary output** | A synchronous finite machine with finite per-column advice chooses one shared labelling satisfying a regular whole-stream guard. It retains diverging counts in every complete gap of the fixed partition after a uniform threshold correction. The note starts with one required count and then gives fixed finitely many colors and per-gap required subsets on the same partition. For one count the displayed `4k²` input bound suffices for output at least `k`. The route through compressed jumps with arbitrary branch destinations cannot by itself encode freely chosen separators in finite-column advice. [Fixed-gap synthesis and its boundary](_archive/sigma4-staged-gap-strategy-synthesis.md) |
| **Chosen separators on a one-track binary output** | A separate construction lets the joint accepting labelling choose the one common separator partition and finite subsets of marks required in each complete gap. Its one-column chain checks avoid storing an arbitrary destination per branch. The claimed result does not cover independent resetting partitions by replacing them with their union, since an increment total may span many pieces of the union. It retains the separate semantic visibility requirement of the array application. [Chosen-separator construction](_archive/sigma4-staged-chosen-separator-synthesis.md) |
| **Arbitrary regular label objective on one binary track, pending audit** | A common advised synchronous machine is proposed for arbitrary regular costs under finite labelling guards, via a hierarchical `S`-automaton. An `S` cost maximizes over runs, with a run valued by its minimum checked counter value, dual to the bound-seeking `B` convention above. The proposal reduces to lower-counter atoms at highest-reset positions and regular path obligations on selected paths. It claims no arbitrary track-major multi-track selection and no removal of semantic visibility. [Single-track proposal](_archive/sigma4-staged-regular-choice-synthesis.md) |
| **Advised Skolem choices, pending audit** | For a fixed finite alternation of whole synchronous tracks, a proposed regular function at each maximizing move uses common advice and all earlier played tracks. This is a regular graph with lookahead on completed tracks, not causality when digits are revealed one at a time. It can select independent inner witnesses per outer index when the joint measure is their worst optimum. It does not alone select labels satisfying a cost on the ordered concatenation of all inner outputs. [Whole-track proposal](_archive/sigma4-staged-advised-skolem.md) |
| **Two-limb positive menus, pending audit** | A proposed restricted combination connects an ordered outer stream, a finite profile menu at each outer address, and independent inner regular costs. The criterion uses a checkable positive finite description of the outer objective with respect to menu enlargement. This is a proposed sufficient class, not arbitrary two-track synthesis. [Positive-menu proposal](_archive/sigma4-staged-positive-menu-synthesis.md) |

A further pending proposal handles a fixed number of deleted markers through ordered overlaps, either for free word fields under joint regular guards or for dense automatic ordinal presentations. [Matched-factor synthesis](_archive/sigma4-staged-matched-factor-synthesis.md)

## 9. Completeness and current scope

The all-level theorem proves **scalar endpoint extraction** and more. For every finite observer and every common-source star at any finite pure-order `Σ_j[<]` level, there is one ground `ω`-term for the source and a ground term for each upper witness, preserving their finite actions and all the specified directed comparisons. The proof also gives a finite derivation using products, powers, FO shifts, lower weakening and reversal, polynomial insertion, and transitivity through the same word. Those are already rules of `Verify`, so ground proof enumeration suffices for the lower graph in `FindPairs`. The theorem also covers finite outward rooted trees with edge levels at least two, where each edge points from its parent to its child and different branches use private witnesses. Prescribed layouts, literal equations between distinct named words, and arbitrary diagrams that share a target are outside the theorem’s scope. [All-level proof](all-level-compact-feedback-proof.md) · [Independent audit](all-level-compact-feedback-independent-audit.md)

- The compact proof builds families of actual witnesses and pays for a loss of one finite quotient refinement with each strict decrease in the finite Green `J` order of its labels. A refinement is allowed to replace a witness within a coarser cell. This is why the cost obstruction for a retained predecessor does not apply. The all-level proof supersedes the [level-four draft](_archive/sigma4-compact-feedback-proof.md).
- The [direct finite feedback procedure](all-level-finite-feedback-algorithm.md), also covered by the audit, is a second algorithm for the same scalar problem. It uses recursion on the logical level and bounded loops on finite label tables. It has not been implemented or benchmarked in this workspace.
- The staged format still supports further research on retained witnesses and presentation-constrained synthesis. Keep a failed layout, a failure of a specified extraction lemma, and a missing scalar pair separate. The count and power examples establish distinctions about prescribed realizations. The all-level theorem settles scalar coverage via ground proofs.

Primary entry points for a new proof or implementation are the [staged certificate design](_archive/sigma4-staged-address-search.md), the [effective pullback construction](_archive/sigma4-staged-regular-pullback.md), its [independent audit](_archive/sigma4-staged-pullback-independent-audit.md), and the [finite residual extension](_archive/sigma4-staged-residual-extraction.md). All note and code links are relative to the output directory. Keep the author's arXiv version out of this research workflow.

# Main proof-search handoff — 1 December 2026

This handoff replaces proof agent `/root/sigma3_completeness_proof` at the user's explicit request for a new `gpt-6.2-astra` agent. Stop reading this as a completed proof: **there is still no general completeness proof and no genuine omitted-pair counterexample** for the modified algorithm at the requested level. Several proposed invariants have now been rigorously refuted, and new targeted inputs are prepared.

## Scope, instructions, and environment

- Repository: `/home/micha/src/dotdepth`.
- **Never read `src/main-arxiv.tex` or the user's arXiv version.** The original user explicitly prohibited consulting the arXiv version that identifies the paper's flaw. We have respected this.
- The active problem is the modified **all-element, fully-idempotent expansion**, with input variety **Π₂**, targeting **Σ₃ = Pol(Π₂)**. The user's ultimate target is correctness/completeness for **pairs**, or a genuine missing-pair counterexample, not merely a missing joint rating or a nontight monoid.
- The user explicitly requested parallel proof and counterexample agents. Parent is `/root`; counterexample agent is `/root/sigma3_counterexamples`. Both old children are being replaced with new `gpt-6.2-astra` agents.
- The user wants an **independent completeness/cover/separator proof, without using Place's saturation-completeness theorem as a black box**. Exact saturation computations remain useful as diagnostic/reference calculations, and positive derivations/finite upper certificates are used for independent checking. Do not confuse those computational checks with a proof of the proposed algorithm.
- Read and incorporate **all** of `proof-search/_archive/proof-handoff-side-2026-11-30.md` (1049 lines). The old proof agent read it in full. It contains important independent lower-level cover arguments and explicit obstructions summarized below.
- Other principal notes: `proof-search/_archive/sigma3-power-before-pair-lemma.tex` (owned/updated by this proof agent), `proof-search/_archive/sigma3-self-pair-invariant.tex` (parent-owned), and `proof-search/_archive/pdf/modified-expansion-sigma3.tex`.
- `/tmp` was temporarily lost during an environment change but the user restored it. Many raw computations are there again. Important new artifacts have been saved durably in `output/` or `proof-search/_archive/research-cache/`.
- Parent also wrote `proof-search/_archive/research-restart-manifest-2026-12-01.json`; consult it for complementary state and paths. Counteragent is writing its own handoff.

## Exact algorithm under investigation

For a finite aperiodic monoid M, an expansion is a finite submonoid

    E ⊆ M × 2^M,   (s,F)(t,G)=(st,FG),   s∈F.

Write π for first projection and

    P_E(x) = { π(y) : (x,y) is a Π₂-pair of E }.

Equivalently, compute Σ₂-pairs `(y,x)` and project y. Start with all diagonals `(s,{s})`. Update **every** element:

    T_E(s,F) = (s, F ∪ F P_E(s,F) F)  if s²=s AND F²=F;
               (s,F)                otherwise.
    E⁺ = < T_E(E) >¹.

This is replacement followed by generation; do **not** silently adjoin all of E. Stop when maximal sets agree, equivalently `↓E=↓E⁺`. Downward closure is among pointed ratings `(s,F)` with s∈F. The reported graph consists of `(s,t)` with t∈F for some `(s,F)∈E`.

Variants already separated:

- Printed pseudocode updating only first-coordinate idempotents is unsound.
- Formal maximal-only variant is incomplete already for Π₁→Σ₂ (M138 example).
- The present all-element/full-idempotent variant is sound and terminating, and is complete at Π₁→Σ₂.
- At Π₂→Σ₃, general completeness is still open in this work.

Soundness must mean the **simultaneous original-alphabet witness** invariant: each `(s,F)` has one profinite source u with α(u)=s and u≤Σ₃v_t for every t∈F. This is stronger than separately knowing every graph pair is sound. A chosen substitution τ on E-letters does **not** factor through evaluation in E. Never pull original-alphabet inequalities backwards through τ.

## Current rigorous positive lemmas

These are written in `proof-search/_archive/sigma3-power-before-pair-lemma.tex`. None proves completeness.

### 1. Sound power-before-pair rule

For every x=(s,F), including nonidempotent x,

    (s^ω, F^ω ∪ F^ω P_E(x) F^ω)

is simultaneously Σ₃-sound. No aperiodicity of E is needed. Use **profinite ω**, not a fixed numerical exponent in a universal logical identity. Choose witnesses u_y≤Π₂v_y evaluating to x,y, and a common source

    B = x^ω (product_y u_y^ω) x^ω.

After τ, Σ₃ aperiodicity and the Pol(Π₂) inequality permit the insertions. If π(y) is already idempotent, ordinary update at x^ω covers that individual strong conclusion by powering the pair premise.

### 2. Strong closure gives own-downset ordinary closure

If every strong rating above is dominated in D=↓E, then every full idempotent `(e,F)∈D` satisfies

    (e, F ∪ F P_D(e,F) F) ∈ D.

Lift each D-letter to an E-dominator. A lifted source need not be idempotent, which is why the stronger rule is used. Different partners may lift to different sources. The apparent union gap is repaired by products: for idempotent F, the product of the ratings `F∪F r_i F` contains F and every individual sandwich.

### 3. Stable local majorants directly from ordinary stopping

If `↓E=↓E⁺`, every full idempotent q=(e,G)∈E has a full idempotent h=(e,H)∈qEq with

    G⊆H,   GH=HG=H,   H P_E(h) H⊆H.

Choose a maximal idempotent dominator in qEq. Its update K satisfies GK=KG=K and K⊆K^n. Stop gives an E-dominator L of K; `(qLq)^ω` is a larger idempotent local dominator unless K=H.

This is stronger than merely finding a stable upper somewhere in E. If h≠q, then h is strictly below q in the J-order: qh=hq=h, and equality of their J-classes would force h=q in the finite local monoid qEq. This J-descent may be useful for context-dependent evaluation forests, but **no bounded-height cover construction has been proved from it**.

Even if E is aperiodic and q=x^ω so hxh=h, padding an arbitrary pair `(x,y)` by h produces the projected middle `e π(y) e`, not π(y). The scalar local-unit obstruction remains.

### 4. First-round self-pairs, and the NEW simultaneous strengthening

Define the self-pair condition

    I(E):  F⊆P_E(s,F) for all (s,F)∈E.

It is rigorously true throughout the first expansion E₁. More generally, if E satisfies I, a full-idempotent update h=T_E(e,F) is itself idempotent and

    e P_E(e,F) e ⊆ P_{E⁺}(h).

The proof uses the substitution z↦T_E(z), and the absorption `X R X=X` for substituted old source words. General preservation of I is **false**, as M347 shows below.

**New stronger first-round fact:** every `(s,F)∈E₁` has one **internal** profinite E₁-word u evaluating to `(s,F)` such that for every t∈F there is v_t with

    u≤Π₂v_t,   π(eval(v_t))=t.

For an updated diagonal generator h=(e,X), take individual self-pair witnesses u_t≤Π₂v_t and multiply all sources. h is idempotent, and replacing one source factor by its target leaves first image t because `ete=t` for all t∈X. No ω is needed for this combination. Unchanged singleton diagonal generators are immediate; products preserve a common witness.

### 5. NEW cyclic power-union lemma, without aperiodicity of E

If x=(s,F) has a common internal Π₂ witness as above, put

    q=x^ω=(s^ω,G),   Z=union_{k≥0} F^{ω+k}.

Then `Z⊆P_E(q)` and ordinary update at q contains all of Z. For t∈F^{ω+k}, choose products of n!+k F-members equal to t; multiply their target witnesses and take a convergent subsequence. This gives `u^{ω+k}≤Π₂v`, with target first t. Π₂ aperiodicity gives `u^{ω+k}=Π₂u^ω`, while u^ω evaluates to q in possibly periodic E. Finally GZG=Z.

Consequently, a second ordinary round recovers every cyclic group union generated by a first-round element. This explains the repair in M378 below.

The same argument using the **original-alphabet common Σ₃ witness** proves that `(s^ω,Z)` is sound for every current rating, at every stage, even when internal Π₂ self-pairs fail. Thus cyclic power union is an additional sound diagnostic for late periodic examples.

### 6. First-round generators are permanently retained

For idempotent e∈M the first generator is `(e,X_e)` with

    X_e={e}∪eP_M(e)e.

Any future Π₂ partner projects into P_M(e). Since P_M(e) is a subsemigroup, this generator is permanently pointwise stable. Other first-round generators are nonidempotent diagonals, hence unchanged. Thus **E₁ is contained in every later expansion**, even though general E_i⊆E_{i+1} is only empirical.

## Major refuted invariants and exact obstructions

### A. General self-pair preservation fails at M347

Trajectory: 347→1355→1611→1611; graph already 1131 and unchanged in the later enlargement. All 256 elements new at the second round fail I. There are 56 full-idempotent failures. A concrete one is

    q=E1611[98]=(28,{28,151,160}),   160∉P_E(q).

The final exact projected relation has 59,731 pairs and 10,431 maximal pointed ratings. Independent positive verification checked 21,443 nodes; upper verification checked 108,805,761 products.

Durable files:

- `proof-search/_archive/sigma3-347-invariant-data.pkl`: input, old expansions, exact E1611, projected Π₂ rows, next elements.
- `proof-search/_archive/sigma3-347-input-reconstructed.pkl`: reconstruction exactly matched the recovered original input.
- `proof-search/_archive/sigma3-347-{positive.json,upper.txt,input.txt,projection.txt}.gz`: preserved raw final-stage certificates/tables.
- `proof-search/_archive/sigma3-347-stage2-{positive,upper}-verification.json`.
- Original restored files `/tmp/dotdepth-root-347-exact-next.pkl`, `/tmp/dotdepth-root-347-stage2.*` and `/tmp/dotdepth-agent-sigma3-interacting-projected-clang/candidate-00141-347-expansion*`.

The source input is default seed584103, trial141 of `experiments/sigma3_interacting_lifts.py`. General self-pair failure is independently checked, not an oracle artifact.

Parent also checked that no stable+self-pair majorant exists for 68 of the 184 full idempotents of E1611, even without imposing a local-corner condition. Of 184 full idempotents,156 are stable and100 are stable+self-pair. There are32 maximal E elements failing I. Thus cofinal stable majorants with I are not a viable repair on E.

### B. Restricting I to powers of nonidempotents also fails

Initially M347 looked consistent with the weaker condition `rho(x^ω)⊆P_E(x^ω)` only for nonidempotent x. The following product refutes it.

Let C={1,a,0}, a²=0. Π₂ pairs in E×C are exactly `((x,c),(y,c))` with `(x,y)` a Π₂-pair of E. Necessity follows from BΣ₁-recognizability of C fibers; sufficiency lifts old witnesses to coordinate1 and appends `(1_E,c)`.

Identify `(x=(s,F),c)` with `((s,c),F×{c})`. Whenever E⊆E⁺, the new expansion of E×C is exactly E⁺×C: coordinate1 gives the new generators and the retained `(1_E,a)` supplies the other coordinates; old elements in nonidempotent coordinate a are contained because E⊆E⁺.

All steps of the verified M347 trajectory are increasing. Therefore the product input of size1041 has trajectory1041→4065→4833→4833. Nonidempotent `(q,a)` has power `(q,0)`, retaining the missing self-pair member `(160,0)`.

Files: `proof-search/_archive/sigma3-product-weaker-invariant-refutation.json`, and the proof in the main lemma note. This is not a completeness counterexample.

### C. Sound ratings and sound downsets may be periodic

In first E677 over M157,

    E677[39]=(13,F),   F={13,65,81,91,103}.

F is a five-element Brandt semigroup B₂ with zero13. The subrating

    H={13,65,103},   G={13,81,91}

satisfies H²=G, HG=GH=H, G²=G, H≠G. Since13∈H⊆F, `(13,H)` retains the same simultaneous Σ₃ witness. A surjective sound periodic expansion obtained by adjoining this subrating to all M157 diagonals has225 elements.

This also disproves the tempting structural assertions that DA-pointlike or BΣ₂-pointlike subsets of an aperiodic monoid must have aperiodic powers. Do not resume that route.

Soundness here is certified using only two positive Π₂ premises `(46,49),(46,34)` in M157, whose reversed Σ₂ pairs have a separately checked20-node derivation. They yield z=(46,{46,66,70}); with a,b,c,d the original diagonal generators,

    d z a z b c b d z c = (13,F).

Files:

- `proof-search/_archive/sigma3-sound-periodic-subrating.{pkl,json}`.
- `proof-search/_archive/sigma3-sound-periodic-premises.json`.
- `proof-search/_archive/sigma3-sound-periodic-verification.json`.
- `experiments/verify_sigma3_sound_periodic.py` (ran successfully).

### D. NEW: even actual diagonal-start expansions can be periodic (M378)

The root and proof agent constructed a small gate lift of M157. Duplicate the old10-state representation on two disjoint copies; old generators fix3 additional states20,21,22. Add partial maps

    S:20→9,21→18;    T:8→21,19→20,

undefined elsewhere. The input monoid has378 elements and is aperiodic (all142,884 table products independently recomputed from transformations, maximal stabilization index3).

The exact first expansion has2905 elements,8 generators, graph1639. It contains

    x=(22,{22,54,151}),
    x²=(22,{22,313,315}),
    x³=x≠x².

The cyclic union `{22,54,151,313,315}` is not dominated in E2905. Nevertheless the common-internal-Π₂-witness lemma above proves that ordinary update at x² adds it. Hence this is not a premature stop counterexample.

Latest parent status: adjoining the two resulting ordinary premises enlarges the sound lower expansion to E4102, with the same graph1639. Independent local Π₂ upper bounds certify `↓(actual next expansion)=↓E4102`; a strong-rule upper check on E4102 succeeds. A reference Σ₃ computation finds exact1639 pairs. Counteragent independently checked23,826 positive derivation nodes; its independent Σ₃ upper check was still pending at its final status message. Ordinary and strong **algorithmic** upper checks are complete:5,449,745 and223,914 E×DFA states, respectively.

Files:

- `proof-search/_archive/sigma3-periodic-actual-gate-input.pkl` (input, old embedding, first generator, explicit periodic element/square).
- `proof-search/_archive/sigma3-periodic-actual-first-expansion.pkl` (input, elements, generators, transitions, pairs, base_rows, base_events).
- `proof-search/_archive/sigma3-periodic-actual-verification.json`.
- `proof-search/_archive/sigma3-periodic378-base-{input.txt,projection.txt,positive.json,upper.txt}.gz`.
- `proof-search/_archive/sigma3-periodic378-base-{positive,upper}-verification.json`.
- `proof-search/_archive/sigma3-378-{ordinary,strong}-upper-verification.json`.
- Raw base files `/tmp/dotdepth-proof-actual-periodic378.{in,projection,jsonl}`, `-positive.json`, `-upper.txt`.

The exact base relation has7498 Σ₂ pairs and1199 maximal pointed ratings. Independent checks passed1952 positive proof nodes and1,437,601 upper products. The key first-round generator is exactly `(65,{65,103,107})`, the embedding of old z46.

### E. NEW stronger fixed-E stable-recognizer obstruction (completed immediately before handoff)

Earlier, a certificate showed that no Π₂-stable rating map on E677 can **extend its current ratings** while remaining within the true549 Σ₃ pairs. The new result is stronger:

Start the relational hull on the fixed monoid E677 with only

    rho(x)={π(x)},

then enforce multiplication `rho(x)rho(y)⊆rho(xy)` and the Π₂ sandwich stability rule at every idempotent of E677. It forces the false projected pair **(87,91)**. Thus even pruning all old ratings down to mandatory singleton first images cannot repair this monoid. No Π₂-stable relational map on this fixed N=E677 that contains the projection graph can avoid that false pair.

The derivation has15 membership nodes and uses only Π₂ premises

    (258,191), (345,187), (435,485).

Their reversed Σ₂ pairs have a separately verified17-node positive certificate (7 trivial,7 product,3 omega). Every initial membership was independently checked to be exactly π(x), not merely an old rating member. Every product and sandwich step was checked. Exclusion of(87,91) uses the previously independently checked549-pair Σ₃ upper certificate for M157. Both directions(87,91),(91,87) are Σ₂-pairs, so there is no simple single Σ₂/Π₂ separator between these fibers.

Files:

- `proof-search/_archive/sigma3-minimal-stability-obstruction.json`: verified derivation, statistics, conclusion, and15 steps.
- `proof-search/_archive/sigma3-minimal-stability-obstruction.pkl`: full input/E multiplication table and certificate.
- `proof-search/_archive/sigma3-minimal-stability-premises.json`: positive17-node base certificate.
- `/tmp/dotdepth-proof-minimal-stability157.py` and `.log`: driver and printed derivation.
- `/tmp/dotdepth-proof-minimal-stability157.pkl`: original working result.

The driver was adapted from `/tmp/dotdepth-root-stability-obstruction.py`, replacing initial ratings by singleton first images. The final extra certificate verification was completed before the handoff-only instruction; no checks remain pending for its positive steps. A new standalone durable verifier for this strengthened variant has **not** yet been written, but the JSON/pickle and the existing verification logic are complete.

This rules out a target-specific stable-recognizer proof that keeps N=E677 as well: for forbidden pair(87,91), even the mandatory seed forces it. Any such proof must refine/enlarge the recognizing monoid, not merely choose different ratings on E.

## Rank-guarded gate construction: exact history preservation

This construction is the most useful new targeted counterexample direction.

Let old M act by partial transformations on n states. Duplicate this action on two copies and add3 fresh states fixed by every old generator. The embedded old monoid has rank at least3 at every element, including its old zero. Add two rank-two gates S,T using fresh states and chosen internal source/target positions. Every word containing a gate has rank at most2. Hence:

1. The embedded old monoid and the new low-rank ideal are disjoint.
2. The old fibers consist exactly of old-letter words.
3. Alphabet avoidance is BΣ₁, so Π₂ pairs from old elements are exactly the old Π₂ pairs; partners cannot move to the low-rank ideal.
4. The same argument inducts through expansions, using first-coordinate rank as the guard. Ratings in the old branch stay entirely old, ratings in the ideal branch stay entirely low-rank. The entire old expansion history embeds unchanged at every round.
5. Diagonal S,T are nonidempotent (square empty) and persist at every round.
6. Therefore every old rating F gives an actual new rating SFT at the same round.

For input aperiodicity, choose edge predicates A,B on old transformations such that **no old element satisfies both**. S selects their two source positions in distinct copies, and T sends their target positions to the opposite fresh states. Then every SgT has rank at most1. A word using gates either exposes such a factor, has one after squaring, or squares to empty. Thus the enlarged input is aperiodic. The opposite-edge case A:i→j, B:j→i automatically has mutual exclusion because old M is aperiodic. More general mutually exclusive predicates can also be used.

Duplicating the representation is important: it eliminates unwanted diagonal entries from SFT even when F contains an entire Brandt semigroup.

## Priority unfinished candidates: late periodic gates over M347

M347 has genuinely new joint two-cycles at round2. Underlying state pairs jointly realized by some E1611 rating but by **no E1355 rating at any first coordinate** are:

    (1,2), (7,8), (3,5), (0,2), (4,5), (6,8), (10,11), (9,11).

All16 new ratings realizing these pairs have first coordinate zero28 and fail self-pair I. This avoids the first-round common-internal-witness repair premise.

### Cycle12 variant: M1088 (owned by old proof agent)

Use the two-copy construction on old12 states, with fresh24,25,26:

    S:24→2,25→13;    T:1→25,14→24.

The input has1088 elements and is aperiodic. Old E1611[444] has first28 and rating `{28,151,160,225,250,263,305}`. Its gated image is

    H=(15,{15,435,437}),   H²=(15,{15,845,848}),   H³=H.

Files:

- `proof-search/_archive/sigma3-later-periodic-cycle12-input.pkl`.
- `proof-search/_archive/sigma3-later-periodic-cycle12-first.pkl`.
- `proof-search/_archive/sigma3-later-periodic-cycle12-second-lower.pkl`.
- `/tmp/dotdepth-proof-cycle1088.{in,projection,jsonl}` and `/tmp/dotdepth-proof-cycle1088-positive.json`.

The exact base oracle completed (not capped):101,852 Σ₂ pairs,6475 maximal pointed ratings,70,890 additions,5723 content states. **Independent positive and upper checks of this base computation are still pending.** The generated first expansion has6152 elements,9 generators, graph4696. Neither targeted H nor H² occurs there. Do not infer that every first-round element is aperiodic; only the specified H/G absence was checked.

A sound lower bound on round2 was constructed by generating from the first-round generators plus the embedded exact old E1611 generators. This is justified because the guarded old branch is exact and all first-round generators are permanently retained. The lower expansion has11,842 elements,11 generators,1152 maximal ratings, still graph4696. It contains H,H² but does **not** dominate their union. It is not yet a certified stopping point and is not the full exact round2 calculation.

The pickle's `construction` field explains this lower-bound status. No exact Π₂ oracle has been run on E6152 or E11842. No Σ₃ reference computation for M1088 has been started by this proof agent.

### Exact badq98 variant: M1140 (parent owns follow-up)

This uses two edge predicates in M347:

    A: state2→2;    B: state0→2.

No old monoid element satisfies both. B is realized only by old element160; A includes151. No first-round old rating at any root meets both predicates. Six second-round ratings meet both, all with first28, including exact bad q98=(28,{28,151,160}).

On two old12-state copies plus fresh24,25,26:

    S:24→2,25→12;    T:2→25,14→24.

The input has1140 elements and is aperiodic. The gated bad q98 becomes

    H=(15,{15,42,506}),   H²=(15,{15,731,732}),   H³=H.

Files created by proof agent:

- `proof-search/_archive/sigma3-later-periodic-badq98-input.pkl` (includes old embedding/expansions/target and the explicit cycle).

Latest parent files/status:

- `proof-search/_archive/research-cache/1140-gate/input.pkl` and `first.pkl`.
- `proof-search/_archive/research-cache/1140-gate/base-positive.json` and `base.projected.jsonl`.
- `proof-search/_archive/sigma3-1140-base-verification.json`.
- Exact base relation107,772 Σ₂ pairs. Independent positive **and** upper checks passed, per parent's final message.
- First expansion E6240:9 generators,1522 maximal ratings, graph4764.
- Parent was planning targeted projected Π₂ bounds/obstructions once round2 is available. Parent reports no currently running computation.

Do not treat these late periodic candidates as counterexamples before exact/upper stopping certification and a genuinely missing graph pair. Missing cyclic unions are joint-rating deficits only.

## Other exact computations and statuses

- M157:157→677→677, exact Σ₃ graph549; terminal nontight,24 pointwise unstable idempotents. Actual E677 and its old tested ratings are aperiodic, but its downset is not. Full Π₂ oracle `/tmp/dotdepth-full-sigma3-157-oracle-active.jsonl`. Input/trajectory `/tmp/dotdepth-full-sigma3-157.pkl`.
- M211:211→763→955, graphs211→699→731; exact731. E763→955 genuinely adds32 graph pairs. Terminal graph tight; E955 exact full oracle was not necessary for its separate upper proof. Files `/tmp/dotdepth-full-sigma3-211.pkl`, `/tmp/dotdepth-full-sigma3-211-oracle-active.jsonl`.
- M291: not a counterexample. A partial oracle suggested plateau1259, but full projected oracle added128 ordinary pairs, giving1387 and a tight complete graph. Shows why partial plateaus are unsafe.
- M432: halted E1552, graph1346, nontight and complete by independent seeded PBPol computation/upper check.
- M394: genuine iteration1282→1314 and final nontightness; complete using component upper bounds and alphabet-restricted submonoid separators. `proof-search/_archive/sigma3-394-verification.{pkl,json}` and verifier in experiments.
- M686: block lift of formal138 example; a sound partial graph4418 was already tight against exact input Π₂, giving a separate completeness argument without finishing the huge E oracle.
- M661: complete graph2945. Original candidate E4517→positive lower E5061 had same935 maxima/graph, but only later local Π₂ bounds certified the stop. Independent local-factor verification checked282,436 E×DFA states; reference Σ₃ upper check passed per parent.
- M347: complete graph1131, including the later joint enlargement and self-pair failures above.
- M529: complete graph1697, independent reference upper passed per parent.
- M572: complete graph2092, independent reference upper passed per parent.
- M619: exact2027; counteragent says independent upper report exists and passes.
- M628: completed positive reference DAG89,651 nodes, graph2104; independent Σ₃ upper check still pending at final counteragent message.
- M684: completed positive reference DAG105,234 nodes, graph2016; independent Σ₃ upper check still pending.

Counteragent's completed628/684 files are `proof-search/_archive/research-cache/fast-sigma3-targets/{628,684}-complete-positive.json` and corresponding `.pkl`. Its final session20314 exited0; all its jobs are finished. Consult its own handoff for exact reference engine/checker details.

## The independent-cover obstruction, precisely

The side handoff reconstructs a genuine independent Π₁→Σ₂ proof by finite covers and Simon forests. It tracks original alphabet markers. At an idempotent node, idempotent child rating F plus the whole alphabet image α(B*) gives a safe middle. A bounded greedy decomposition selects first/last occurrences of equal idempotent blocks and swallows the long intervening region into B*. This remains an available lower-level tool.

At Π₂→Σ₃, from a stable h∈D choose a Π₂ separator K_h over the **D alphabet** containing its h-fiber, with projected image inside P_D(h). Stability makes `H π(K_h) H⊆H`. The missing step is using K_h on original input words:

- The diagonal map from original words evaluates to diagonal `(α(w),{α(w)})`, not to an arbitrary h.
- Replacing child blocks by their Σ₃ cover types substitutes Σ₃ languages into a Π₂ language. This can increase alternation and is **not justified**.
- Stable local majorants provide J-descent and context-dependent choices, but not a multiplicative or monotone selector.
- A finite Σ₂ profile may eventually repair this, but no such construction has been proved.
- At Stop an inflationary letter map λ:E→E can dominate T_E(x); iterating λ gives a cofinal set of pointwise-stable letters. Products of those letters may still be unstable. Compressing a factorization block to its stable upper letter is precisely another version of the same missing comparison-preservation step.

**Important scope correction from parent:** pair completeness may hold even when D omits genuine joint Σ₃ ratings. A proof that every full optimal imprint lies in D may be too strong. A target-specific cover is allowed to contain ratings outside D if it avoids the particular forbidden pair. Keep pair-directed separator constructions open. However the new diagonal-seed fixed-E obstruction rules out keeping N=E677 even for a target-specific stable-relational proof of the forbidden pair(87,91).

## Earlier simulation work and obstacles worth preserving

An attempted PBPol(AT) auxiliary-U simulation was investigated as a guide, not as the final independent completeness black box. The exact reference theorem is Thomas Place, “Separating regular languages with two quantifier alternations”, Theorem7.11, primary PDF `https://lmcs.episciences.org/4978/pdf`. It uses nested S/U saturation. Merely simulating it still needs a proof of the simulation, and the user's independent-proof preference remains.

In frozen S=↓E763 for M211, a direct **root-preserving** lift of an auxiliary U conclusion fails. Yet every tested nontrivial whole conclusion was covered by one ordinary update with a changed middle:

- Frozen-U run:7703 derivation nodes,1183 maximal U entries,8180 idempotent subsets,1380 nontrivial conclusions.
- 1252 conclusions already belonged to D; the remaining128 were dominated by single ordinary updates.
- Concrete failure/repair: x=E707=(195,{23,191,195,208}), auxiliary root46; the new pair is(195,135).
- Only E707/E709 dominate that old rating, and neither has the required root46 projected Σ₂ lift. Ordinary update instead uses a partner with first135 (E504), or188 (E683), and succeeds.
- A short explicit repair witness over E763 letters uses original a…f and h=E23=(19,{19,23,35}):

      P=(d h b f)^ω, Q=(e b c d f)^ω,
      U=P Q b Q,
      V=P (d b h f)^2 P · Q d Q b Q c Q.

  U≤Σ₂V by alphabetic insertions, with E evaluations E504 and E707.

Files restored in `/tmp`: `dotdepth-proof-frozen-u211.py`, `-direct.py`, `-failure.pkl`, `-failure-small.pkl`, `-direct.pkl`, `dotdepth-proof-local-211-configuration.pkl`, `dotdepth-proof-repair211.pkl`, `dotdepth-proof-211-repair-positive.json`.

The unresolved mixed nested product has rating F=G₁ H G₂ and sandwich

    F r F = G₁ H (G₂ r G₁) H G₂.

The inner idempotent family does not make G₁/G₂ individually idempotent. Powering G₂G₁ does not directly recover G₂rG₁; nominal source H cannot simply be substituted for an arbitrary H rating choice. The changed-middle repair shows some direct-lift failures are harmless, but no induction covering all mixed cases exists.

## Additional side-handoff facts not to rediscover

- Generic quotient lifting of a Σ₂ pair to an idempotent endpoint is false: a10-element capped-c-count cover of a9-element partial-transformation monoid separates the only idempotent lift by an exactly-one-c BΣ₁ test. This is not an algorithm counterexample.
- Scalar local units `eF=Fe=F` and even `FeF=F` fail for genuine ratings; the set-product identities `FG=GF=G` in the majorant lemma are different.
- An explicit Π₂ separator in M157 is K=(a+b+d a* c)*; its complement is a finite union of five Σ₂ alphabet monomials. It separates zero13 from f99 as detailed in the side handoff. This independently rules out one monotone-stable-majorant repair.
- The side's17-element arbitrary expansion over B₂¹ is pointwise stable but fails strong joint closure. Its seed is unsound and its E is periodic; it was not an algorithm counterexample. The newer378 example is an actual expansion, but its next ordinary step repairs the union.
- Terminal graph Π₂-tightness is sufficient for a cheap completeness certificate, but not necessary: M157's exact549 graph is not tight (failure `(e,u,w,v,target)=(66,42,142,70,77)`). Do not try to prove all final graphs tight.
- Equal maximal sets at stopping do not imply pointwise T_E(x)=x.
- General self-pair I and its weaker omega-power version are now both refuted. Actual-E aperiodicity is now also refuted. Avoid resurrecting these as untested hypotheses.

## Verification tools and conventions

- `experiments/full_expansion_sigma1.py`: `Expansion(T)`, bitmask ratings; `product(F,G)`, `multiply((s,F),(t,G))`, `generate(gens)`, `maximal`, `graph`.
- `experiments/full_expansion_sigma3.py`: `multiplication_table`, `write_expansion_table`, full/projected oracle drivers. Beware creating huge n² Python tables; streaming writer is preferable.
- `experiments/full_expansion_fast_search.py`: `monoid(generators,limit)` enumerates partial transformation products and rejects nonaperiodic inputs; `omega` returned there contains idempotent **element indices**, not numerical exponents.
- `experiments/sigma2_projected_oracle.cpp`: safe projected Σ₂ oracle. Existing binary `/tmp/dotdepth-root-projected-certified-map`.
- Projected oracle command:

      projected TABLE PROJECTION [POINT_CAP [POSITIVE_CERTIFICATE [SECONDS]]]

  TABLE: n,k; generator indices; n² table. PROJECTION: m; n projection values; m² root table. Last stdout JSON has `projected_sigma2_pairs` and `maximal_pointed_ratings`; first JSON statistics. Stderr progress is separate. A capped result is only positive, not exact.
- `experiments/verify_projected_sigma2_positive.py`: independent positive derivation checker, no saturation. `--expected ORACLE_JSONL` checks final maximal sets/pairs match.
- `experiments/verify_projected_sigma2_upper.cpp`: independent closure checker. Existing binary `/tmp/dotdepth-proof-verify-projected-sigma2-upper`. Takes TABLE PROJECTION UPPER_TEXT. UPPER_TEXT begins count, then rows `root content number-of-members members...`. Checks trivial content states, every product, alphabetic omega operations and hidden idempotent subsets via powering maximal ratings.
- `experiments/sigma2_pair_certificate.cpp`: targeted positive Σ₂ pair certificate. Binary `/tmp/dotdepth-proof-sigma2-pair-certificate`; usage `TABLE s t [s t ...]`.
- `experiments/verify_sigma2_pair_certificate.py`: `verify(table,certificate)` checks those positive DAGs.
- `experiments/sigma3_local_factor_upper.py` and `verify_sigma3_local_factor_stop.py`: finite Π₂ upper bounds using allowed fixed prefixes, suffixes and contiguous factors. Their soundness is independently straightforward in FO[<]: fixed boundary/length tests are Δ₂, forbidden fixed-factor tests are Π₂. All source-fiber words satisfy the tests, so their finite image bounds P_E(source).
- `experiments/verify_sigma3_local_stop_chain.py`, `sigma3_profile_upper.py`: additional parent local/profile tools.
- `experiments/verify_sigma3_upper_bound.py`, `verify_sigma3_derivations.py`: reference Σ₃ certificate tools; counteragent has a newer isolated resumable C++ engine and separate checkers, see its handoff.

## Jobs and interruption state

At the handoff-only instruction, **this proof agent owns no active computation**. All its launched sessions have completed:

- session2303: M1088 base projected oracle, completed exit0; logs/results listed above.
- session55547: generation of M1088 sound second-round lower expansion, completed exit0.
- session23214: exploratory local-fork scan, completed; `/tmp/dotdepth-proof-local-fork-scan.json` (114 inputs, no relevant first-generator fork; superseded by doubled-copy gates).
- Older session76884 was a bounded25-second exploratory R-class power-semigroup scan; no useful result was preserved, and it is not an active task. Do not restart it: sound-periodicity already refuted the intended structural route.
- M378 base oracle/certificates and minimal-stability positive certificate jobs all completed.

There was a deliberate turn interruption during handoff preparation. No tool write was in progress at that instant; this handoff is the first attempted creation of the file. The final minimal-stability certificate verification had already completed and saved its durable artifacts. No mathematical searches were started after the handoff-only instruction.

Parent's final message: no active root computation; M1140 base positive+upper verification now both pass. Counteragent's final message: no active computation; latest session20314 completed. Its pending checks are upper certificates for reference378/628/684, not running jobs.

## Suggested next actions for replacement agents

1. Read the side handoff and this file, then the main lemma note. Preserve the pair-only scope and independent-proof requirement.
2. Coordinate with the new counteragent on1088/1140. For1088, independently verify the already completed base positive/upper certificate before trusting exact first-round claims; generate an upper text file from its final `maximal_pointed_ratings`. M1140 base is already independently verified by parent.
3. Investigate whether the late cyclic unions are recovered by ordinary round2/round3 Π₂ updates. Do not mistake E11842 lower data or undominated unions for a stop or omitted graph pair. Rank/alphabet guards may allow targeted partner bounds without full huge expansion oracles.
4. Use the cyclic power-union sound rule as an additional diagnostic at late periodic ratings. It remains sound even where internal self-pairs fail.
5. For proof work, the new first-round common-internal-Π₂ lemma and recurrent-union lemma are positive tools; their extension to later histories is not established and ordinary self-pair extension is false.
6. The target-directed stable-recognizer route must refine the monoid itself: the newly verified diagonal-seed obstruction rules out any stable rating assignment on fixed E677 avoiding(87,91).
7. The open finite-profile problem is to transfer Π₂ separators over rating letters to original words without substituting arbitrary Σ₃ child languages and increasing alternation. Local stable-majorant J-descent may help organize a refined recognizing monoid/forest, but is not yet a proof.

Do not declare completeness or a genuine counterexample from the material currently established.

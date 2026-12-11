# Counterexample-search handoff — 2026-12-01

This is the handoff from `/root/sigma3_counterexamples`, at the user's request to replace the research agents with `gpt-6.2-astra`. **No genuine missing-pair counterexample to the current modified algorithm has been found.** General completeness is still unresolved. The newest promising inputs have 1088 and 1140 elements and place periodic ratings at a later expansion stage.

All relative paths below are relative to `/home/micha/src/dotdepth`. Parent's complementary state is `proof-search/_archive/research-restart-manifest-2026-12-01.json`; proof agent is writing `proof-search/_archive/proof-handoff-main-2026-12-01.md`. The earlier side-chat handoff is `proof-search/_archive/proof-handoff-side-2026-11-30.md`.

## Scope and nonnegotiable constraints

- The user originally asked to inspect their flawed paper **without checking its arXiv version**. Do not read the user's arXiv paper or `src/main-arxiv.tex`. This agent did not read either.
- Current target is the **modified all-element, fully-idempotent expansion with input Π₂ and target Σ₃**, on finite **aperiodic input monoids**. It is not the old trivial-pair product closure, nor literal input Σ₁, nor only the printed generator algorithm.
- The user wants genuine incompleteness: a true Σ₃ pair absent from the returned graph. Nontightness, a missing joint rating, a partial-oracle plateau, and a resource cap do not establish this.
- Soundness and termination of the modified algorithm are known. General completeness is open. Do not treat empirical negatives as a proof.
- User authorized proof/counterexample agents in parallel and now explicitly requested their replacement. This handoff agent has stopped starting work; replacement should resume the research.
- Store durable data under `proof-search/_archive/research-cache/`. `/tmp` once appeared wiped, then the user recovered its old contents; old paths listed here are presently restored, but durable copies are preferable.

## Exact algorithm and diagnostic distinctions

Start with E0 = {(s,{s}) : s in M}. For every x=(s,F) in E, let P_E(x) be the projections of the second endpoints of Π₂-pairs with first endpoint x. If both s²=s **and** F²=F, replace x by

    T_E(x) = (s, F union F P_E(x) F).

Otherwise retain x unchanged. Generate the monoid from **all** T_E(x), not just an old generating set. Stop when the actual **sets of maximal elements** agree between consecutive stages, equivalently their downsets agree. Return graph(E)={(s,t): some (s,F) in E has t in F}.

Important distinctions:

1. Equal graph, equal cardinality of E, or equal number of maximal elements is not the stopping test. M291 had the same maximal count but different maximal sets and then acquired missing candidate pairs.
2. A lower Π₂ relation produces sound lower ratings. The resulting lower expansion need not literally be a submonoid of the actual next E, but its downset lies below the actual next downset.
3. There is a stronger sound rule for arbitrary x=(s,F), including periodic x:

       (s^omega, F^omega union F^omega P_E(x) F^omega).

   A missing whole rating under this rule is useful structural evidence but not a missing-pair counterexample unless at least one graph pair is absent after a certified halt.
4. Tightness of a sound multiplicative graph against exact base Σ₂ can provide an upper completeness certificate (parent's stable-expansion lemma). Failure of tightness is only a candidate, not a counterexample.
5. To prove a stop without the full source oracle, parent uses independent Π₂ local-language upper bounds: every exact ordinary update is below a chosen sound lower expansion L; then a stronger upper check shows down(L) closed under its own update. This proves equality of downsets and halt no later than the next round.

## Current highest-priority inputs: later periodic gates

These are built over M347, whose actual second expansion has bad self-pair ratings. They aim to evade the common internal Π₂ witness that repairs first-round periodicity in M378.

### M1088, cycle12 gate

Files:

- `proof-search/_archive/sigma3-later-periodic-cycle12-input.pkl`
- `proof-search/_archive/sigma3-later-periodic-cycle12-first.pkl`
- `proof-search/_archive/sigma3-later-periodic-cycle12-second-lower.pkl`
- `/tmp/dotdepth-proof-cycle1088.in`
- `/tmp/dotdepth-proof-cycle1088.projection`
- `/tmp/dotdepth-proof-cycle1088.jsonl`
- `/tmp/dotdepth-proof-cycle1088-positive.json`

Input has 1088 elements and 8 original generators. First expansion has **6152 elements, 9 generators, graph4696**. The second-lower file has **11842 elements, 11 generators, graph4696**, formed from first expansion plus the exact embedded old second expansion. Its construction field says rank guard and permanence of first-round generators certify membership in the actual second expansion. This has not been independently re-audited by this counterexample agent; consult the proof handoff for its precise certificate.

Input keys include `old_input`, `old_embedding` (347 entries), `old_expansions`, `old_target_index=444`, `old_target_element`, `gate_pattern`, `periodic_element`, `periodic_square`. First pickle keys include `input,elements,generators,transitions,pairs,base_rows,base_events`. Second-lower pickle keys include `input,source,source_generators,elements,generators,transitions,pairs,construction`.

Proof agent owned the construction and base computation. **Reference Σ₃ search has not been started by this agent.** That is an immediate next task for the replacement, coordinated with proof agent's successor.

### M1140, badq98 gate

Files:

- `proof-search/_archive/sigma3-later-periodic-badq98-input.pkl`
- `proof-search/_archive/research-cache/1140-gate/input.pkl`
- `proof-search/_archive/research-cache/1140-gate/first.pkl`
- `proof-search/_archive/research-cache/1140-gate/base.in`
- `proof-search/_archive/research-cache/1140-gate/base.projection.txt`
- `proof-search/_archive/research-cache/1140-gate/base.projected.jsonl`
- `proof-search/_archive/research-cache/1140-gate/base-positive.json`
- `proof-search/_archive/research-cache/1140-gate/base-upper.txt`
- `proof-search/_archive/sigma3-1140-base-verification.json`

Parent completed base and first expansion. **Exact base Σ₂ has107772 pairs**. First E has **6240 elements,9 generators,1522 maxima,graph4764**. Independent base positive and upper checks both passed:13411 positive proof nodes,8130 maximal ratings,7215 content states,66096900 checked products,1101 omega rules.

Targeted later periodic rating is H=(15,{15,42,506}), with H²=(15,{15,731,732}). Input keys include old target index98, exact old bad rating, gate pattern, old embedding, old expansions, and these periodic elements. Enriched input has `sigma2_pairs,content_states,content_images`.

Parent's former session86044 (`base-and-first.log` in this directory) is **finished**. Parent reports no active computations. **No reference Σ₃ search or source-expansion Π₂ oracle has been started by this agent on M1140.**

### Why these gates are interesting

M347 actual E1611 has newly acquired full-idempotent q=(28,{28,151,160}) with160 not in P_E(q), refuting an all-stage self-pair invariant. Old E1355 ratings have the property. There are new opposite-edge pairs jointly present only at the later stage, e.g.(1,2),(7,8),(3,5),(0,2),(4,5),(6,8),(10,11),(9,11). The new gate construction doubles the old representation and adds guarded rank-two gates on fresh states, aiming to turn this delayed joint information into a periodic fresh rating. Plain direct products did not create an incompleteness witness.

## M378: actual periodic expansion, but no pair counterexample

Input and exact first expansion:

- `proof-search/_archive/sigma3-periodic-actual-gate-input.pkl`
- `proof-search/_archive/sigma3-periodic-actual-first-expansion.pkl`
- enriched input `proof-search/_archive/research-cache/378-gate/input.pkl`
- base reports `proof-search/_archive/sigma3-periodic378-base-positive-verification.json` and `proof-search/_archive/sigma3-periodic378-base-upper-verification.json`
- periodicity report `proof-search/_archive/sigma3-periodic-actual-verification.json`

M378 is aperiodic (index3). Exact baseΣ₂ has7498 pairs. Exact E1 has **2905 elements,8 generators,graph1639**.

E1 contains H=(22,{22,54,151}) at index191, with square G=(22,{22,313,315}) at index842. H³=H. Thus an **actual first expansion is periodic**, contrary to an earlier possible invariant. Both ratings are maximal. Their union F5={22,54,151,313,315} is not dominated by E1: a genuine strong whole-rating deficit, but no individual graph deficit.

### Partial ordinary oracle, and its mathematical repair

Under `proof-search/_archive/research-cache/378-gate/`:

- `first.in`, `first.projection.txt`
- `first.projected.jsonl`, `first-positive.json`, `first-projected.log`
- `next.pkl`, `next-summary.json`

The90-second source oracle was **incomplete**:23460 projected pairs,48191 maximal ratings,104381 additions,13932 content states. Its ordinary lower update was unchanged E2905; this **does not certify a halt**. It showed92 strong whole-rating deficits, but zero new graph pairs.

Proof agent proved the missing Π₂ premises `(G,54)` and `(G,151)` using the common internal Π₂ witness for first-stage ratings. If u is common below v_a,v_b evaluating the two opposite units, then u^omega is Π₂-equivalent to u(uu)^omega and below v_a(v_b v_a)^omega. The symmetric construction gives the other endpoint. This explains why the incomplete oracle's plateau was misleading.

Adding these two true premises to the partial lower relation generates **E4102,9 generators,441 maxima,graph1639**:

- `group-premises-next.pkl`
- `group-premises-next.json`
- `group-premises-local-upper.pkl`
- `group-premises-strong-upper.pkl`

Independent local upper reports now passed:

- `proof-search/_archive/sigma3-378-ordinary-upper-verification.json`: all316 full-idempotent updates of E2905 dominated by E4102;291 local languages;5449745 E×DFA states.
- `proof-search/_archive/sigma3-378-strong-upper-verification.json`: all4102 stronger updates dominated by E4102;36 local languages;223914 states.

With the checked lower oracle plus the two mathematical premises, these give exact down(E2)=down(E4102) and closure of that downset, hence halt no later than stage3. A replacement should preserve the distinction between the certified local upper and the additional mathematical proof of those two lower premises.

### Reference Σ₃ status

The initial V4 reference search hit the1M rating-pool cap, not a negative conclusion. Its positive derivations were verified. V5 primitive resumes, both with and without an extra sound F5 seed, **completed exhaustively** with S1167/U1378 and no pair outside1639.

Use the version **without the external F5 seed** for the cleanest certificate:

- raw complete `proof-search/_archive/research-cache/378-gate/sigma3-resume1.json`
- log `sigma3-resume1-log.txt`
- checked prior `sigma3-partial-positive.pkl`
- independently checked complete positive result `sigma3-complete-positive.json/.pkl`

The positive checker passed **23826 nodes and1639 pairs**, with `complete_and_exhaustive:true`. **The independent reference upper check is still pending**; parent explicitly lists378 among unresolved upper checks in its restart manifest. Do not upgrade the complete search to independently certified exactness until this upper check passes. The raw search and positive result strongly indicate this is a negative example, and all pair growth is already absent in E1.

Files `sigma3-F5-resume1.json` and `primitive-plus-F5.S.txt` are the optional seeded parallel run, unnecessary for the final certificate. The F5 seed is mathematically sound: powers of a common Σ₃ witness for H yield common supports H andG, since Σ₃ is aperiodic. The standard positive checker does not automatically trust this external seed.

## Verified negative examples and remaining upper checks

The following newer cases have independently verified returned graph and independent Σ₃ upper equality:

| Input size | Exact graph pairs | Main report |
|---|---:|---|
|347|1131|`proof-search/_archive/sigma3-347-upper-verification.json`|
|529|1697|`proof-search/_archive/sigma3-529-upper-verification.json`|
|572|2092|`proof-search/_archive/sigma3-572-upper-verification.json`|
|619|2027|`proof-search/_archive/sigma3-619-upper-verification.json`|
|661|2945|`proof-search/_archive/sigma3-661-upper-verification.json`|

For529/572/619/628/684, independent algorithm-stop chains are in `proof-search/_archive/sigma3-{n}-stop-verification.json`. They bind baseΣ₂ positive+upper, source tables and generators, positive lower Π₂ DAG, target generation, local ordinary upper, and local strong upper. Thus the algorithm graphs below are already certified; only the independent reference Σ₃ upper remains pending for628/684.

| Input | Certified algorithm graph | Completed reference S/U | Positive checker |
|---|---:|---|---|
|628|2104|2950/5913|89651 nodes, passed|
|684|2016|2783/5171|105234 nodes, passed|

Paths for both:

- `proof-search/_archive/research-cache/fast-sigma3-targets/{n}.pkl` (input and allowed graph)
- `{n}.in`, `{n}.allowed`, `{n}.seeds`
- `{n}-primitive-resume.json` (complete V5 raw output)
- `{n}-primitive-resume-log.txt`
- `{n}-complete-positive.json/.pkl` (independently checked combined proof)
- `{n}-partial-positive.pkl` (checked older prior)

**Do not rerun searches for628/684. Run the independent upper checker on the complete-positive pickle.** Older `{n}-result.json` and `{n}-resume1.json` were timed out; do not mistake them for the completed result.

Earlier important negatives, covered in the older status files and parent history:

- M157: E677, exact549 pairs, final graph nontight. Strong closure tests pass, but terminal E has24 pointwise stability violations. This refutes equating stop with pointwise stability.
- M211: exact731 pairs, genuine iteration; final graph tight.
- M686: sound lower graph4418 passes exact baseΣ₂ tightness, certifying completeness without full huge source oracle.
- M291: apparent strong missing pairs were repaired by exact ordinary next stage. E1595→E1787,1259→1387 pairs. Same maximal count306, but maxima changed. Exact projected oracle and independent positive/upper certificates passed.
- M394: exact1314 pairs, with quotient/subalphabet proof and full independent PBPol check.
- M432: exact1346 pairs, independently checked complete PBPol upper. Genuine iteration and final nontightness occurred in coupled families, so neither property alone predicts failure.

### M661 recovered plateau case

`proof-search/_archive/research-cache/661-return/` contains input, stage1, table/projection, recovered240-second lower, and reference proof results. M661 came from M394 by a:2→12,b:12→2. E1 has4517 elements,10 generators,935 maxima,graph2945. Partial next expansions5061 and5241 preserved those maxima and graph, but were not initially stop proofs.

Parent's local factor-language upper of length4 certified all636 full-idempotent updates dominated by E1, checking282436 product states. Report `proof-search/_archive/sigma3-661-local-stop-verification.json`. Independent full referenceΣ₃ upper now confirms exact2945, report listed above. Do not spend more search time on this case.

## Fast Σ₃ saturation engine: use V5

Source **`experiments/sigma3_saturation_fast.cpp`**, current source corresponds to V5. It implements the pointed PBPol(AT) S/U saturation, including all needed nested idempotent powers and exhaustive nonempty idempotent subsets up to the configured cap. It records positive proof DAGs and can emit partial results at an internal deadline.

Current binary **`proof-search/_archive/research-cache/bin/sigma3-fast-v5`**. Earlier V1–V4 binaries are retained for comparison, not preferred. Build uses clang++ with C++17/O2; inspect current include paths if rebuilding. The engine includes the bitset Pool from `full_expansion_fast.cpp` after renaming that file's main; the independent verifiers do not import the search algorithm.

CLI:

```text
sigma3-fast-v5 INPUT_TABLE S_SEEDS ALLOWED_PAIRS SECONDS SUBSET_CAP OUTPUT_JSON [U_SEEDS]
```

Input formats:

- INPUT_TABLE: n k, generator indices, then n×n multiplication table.
- S_SEEDS: count, then each seed `s content member_count member_indices...`.
- U_SEEDS: count, then each seed `s content inner_count`, followed by each inner point `t member_count member_indices...`.
- ALLOWED_PAIRS: count then pairs s t. A newly proved pair outside this set stops positively.
- Unseeded file contains `0` followed by newline.

Exit statuses:0 complete+exhaustive;4 found outside allowed;3 timeout/cap/inexhaustive;2 input/error. Always inspect JSON. `complete` and `subset_exhaustive` are separate. A positive Found remains meaningful from partial output, but requires independent derivation validation.

Raw JSON includes `complete,subset_exhaustive,rounds,nested_power_steps,n,content_states,error,found,found_root,S_proofs,U_proofs,S_active,U_active`. S proof record is `[s,b,members,rule,left,right,e,subset]` with0init/1external seed/2mul/3PBPol. U proof is `[s,b,innerpoints,rule,left,right,middle_S_ids]` with0init/1external seed/2mul/3nested. Active entries are proof IDs.

### Validated optimizations and remaining limits

- V2 grouped inner canonicalization by root and reduced trivial products.
- V3 avoided repeating already processed products and PBPol applications.
- V4 switched closure to historical **primitive generators**: original letters plus newly added S/PBPol and U/nested points (and imported seeds). Every active point is right-multiplied by every primitive, with perpoint progress counters. At fixed point this entails full product closure. Inactive historical primitives are retained and valid.
- V5 tests candidate subset idempotence in scratchbits **before interning the subset**. Only idempotent subsets need PBPol. This avoids filling the pool with millions of unused nonidempotent subsets; it fixed M378's pool-cap bottleneck without changing enumeration.
- All versions were compared against independently checked exact157/394 upper families, with identical S/U families and independent positive DAG validation. Reports are under `proof-search/_archive/research-cache/fast-sigma3-validation/`, e.g.`157-v5-verified.json`, `394-v5-verified.json`.
- Current Pool and inner-pool caps are about1M, proof points500k. A cap is not a negative result.
- Subset cap has been18. If a larger candidate has a relevant rating exceeding it, `subset_exhaustive:false` prevents a negative completeness claim. A positive Found can still be checked.
- Do not silently drop powers of nonidempotent maximal inner sets. The old Python solver once did so; it has been fixed. Maximal inner E with idempotent outer root must contribute E^omega.

### Checkpoint and verification workflow

`experiments/verify_sigma3_fast_output.py` converts raw C++ proofs into the existing independently checked Python proof representation.

```text
python -u experiments/verify_sigma3_fast_output.py INPUT_PICKLE RAW_JSON \
  --output REPORT_JSON [--prior PREVIOUS_CONVERTED.pkl] \
  [--positive-only | --upper-only] [--generator-products]
```

- `--positive-only` independently verifies all positive rules and skips the potentially expensive upper check; it writes a standalone converted `.pkl` beside the report.
- `--prior` splices each imported seed by exact key into the previously checked DAG. Imported historical primitives need only occur in prior proof maps, not prior active sets. It rechecks the combined proof. Unresolved external seeds are not trusted.
- `--upper-only` is legitimate for an arbitrary candidate upper family: its seed provenance is irrelevant if every closure rule independently passes.
- A found_root is added to active S during conversion so its pair is included in verification.

For timeout/cap, verify the positive partial output, then export **historical primitives**:

```text
python experiments/export_sigma3_fast_checkpoint.py CHECKED.pkl PREFIX --primitives
```

This writes PREFIX.S.txt and PREFIX.U.txt. Resume V5 with these as seeds; use the checked pickle as `--prior` on the next proof verification. Exporting all active points works but caused expensive redundant closure, so prefer `--primitives`.

For the independent upper, parent added:

```python
from pathlib import Path
from verify_sigma3_upper_bound import verify
report = verify(table, generators, result,
    product_checker=Path('proof-search/_archive/research-cache/bin/verify-sigma3-upper-products'))
```

Here `result` is the converted complete proof pickle, though upper checking does not need its positive proofs. Source is `experiments/verify_sigma3_upper_bound.py`; external independent product sources are `verify_sigma3_upper_products.cpp/.py`. No search-code sharing. SHA256 binds serialized table/generators/upper family and checker executable. Python retains init, all PBPol idempotent subsets, and nested powers. The external checker verifies original-letter products and nontrivial products with direct domination of uncanonicalized products. Parent has used this successfully on157,394,347,529,572,619,661.

Recent modifications to independent Python checker were setbit enumeration (performance only) and optional original-generator reduction. Keep verifiers stable unless a demonstrated bottleneck requires a justified change.

## Projected Σ₂ oracle and local Π₂ upper tools

The source-expansion Π₂ premise relation needs only projected second endpoints. Compute Pol(AT) pointed imprints using root monoid M and rating monoid E via π:E→M. Finite union of source fibers is separable iff each source fiber is, giving exactly the needed projected relation after reversal.

- Source `experiments/sigma2_projected_oracle.cpp`.
- Shared core `experiments/full_expansion_fast.cpp` uses bounded direct-mapped PairCache. Earlier unordered_map versions produced nondeterministic faults even under clang/ASan; use current bounded-cache binaries and independent certificates.
- Current durable binary `proof-search/_archive/research-cache/bin/sigma2-projected`.
- `experiments/full_expansion_sigma3.py` exposes `projected_sigma2_oracle(table,elements,generators,transitions,engine,input_path,timeout)` and optional `projected_engine` on run.
- Projection file: root size m, then all n first-coordinate indices, then m×m root table.
- CLI supports a positive certificate JSON argument and an internal seconds limit. An unfinished run emits `complete:false`, exit3; exact wrapper rejects it. Partial positive data are still useful lower premises.
- Independent positive checker `experiments/verify_projected_sigma2_positive.py`.
- Independent upper binary `proof-search/_archive/research-cache/bin/verify-projected-upper`.

Parent's local factor-language upper is more efficient than full source oracles in many cases. It bounds P_E(x) using Π₂ languages containing the entire x-fiber, constraining starting/ending letters and allowed factors (length4 was often enough). Tools include `experiments/verify_sigma3_local_factor_stop.py`, `experiments/verify_sigma3_local_stop_chain.py`, and `experiments/sigma3_profile_upper.py`. Consult parent handoff/status for exact producer APIs. Elementary BΣ₁ count/profile bounds alone often failed; local length4 bounds resolved661 and the five larger coupled examples.

## Other screened families, currently lower priority

### Correlated M138×M157 products

Script `experiments/sigma3_correlated138_157.py`; log `proof-search/_archive/research-cache/correlated138-157.log`; percase directories under `proof-search/_archive/research-cache/correlated138-157/`.

All24 permutations of four original labels were tried with monoid cap2000. Five fit:

| Permutation | M size | Exact baseΣ₂ | First E | First graph | Tight? |
|---|---:|---:|---:|---:|---|
|0123|429|9013|1433|1333|yes|
|0132|1007|10147|2059|1931|no|
|0213|1330|8136|1934|1806|no|
|0321|1069|6364|1673|1545|no|
|1032|1486|21230|2446|2318|no|

The other19 exceeded cap. No periodic first elements or projected offdiagonal H were found. The four nontight cases have not had full modified/referenceΣ₃ analysis. Saved base positives/uppers should be independently certified before final claims. The later gates are currently more targeted.

### Older correlated M9 products

Parent's `/tmp/dotdepth-root-correlated-products` has49 candidates. This agent audited the23 based onM157 for first-expansion periodicity and projectedH={13,65,103}; none. All firstE sizes were Msize+520 and aperiodicity index3. Log `proof-search/_archive/research-cache/correlated-periodicity-screen.jsonl`. Saved older base relations were used heuristically; do not regard this screen alone as a final independent proof.

### Pure proof obstructions, not counterexamples

- A17-element pointwise-stable expansion over B2^1 from the side handoff violates strong whole-rating closure, but is periodic and unsound. It does not answer the user's question.
- A225-element sound surjective expansion overM157 containing a C2 was constructed by adding a subrating H to all diagonals; it was not an actual diagonal-start run. M378 now supplies actual-run periodicity.
- The generic idempotent Π₂-pair lifting assertion fails on tiny9/10-element monoids. This does not directly show algorithm incompleteness.
- The weaker self-pair property at omega of nonidempotents can be broken by product bookkeeping with a3-element nilpotent factor, but this also gives no missing algorithm pair.

## Running/interrupted job inventory at handoff

**No counterexample-agent subprocess is known to remain running.** The final completed verification session20314 was polled during handoff and returned exit0; both628/684 complete-positive reports and pickles exist. Parent states its1140 base/first and base-verification jobs are finished, with no root computation active. Proof agent states its owned jobs are all complete.

Historical sessions and their artifacts (do not restart merely because a session ID is listed):

- 20314: sequential positive-only checks of628/684 complete primitive resumes; **finished exit0**. Command was `verify_sigma3_fast_output.py {n}.pkl {n}-primitive-resume.json --prior {n}-partial-positive.pkl --positive-only --output {n}-complete-positive.json` in `fast-sigma3-targets/`. Reports passed89651/105234 nodes.
- 90549 and60914: V5 primitive resumes628/684; **finished**, complete/exhaustive, logs `{n}-primitive-resume-log.txt`, raw `{n}-primitive-resume.json`.
- 52807 and33386: M378 V5 primitive resumes without/with externalF5; **finished**, complete/exhaustive. Logs `sigma3-resume1-log.txt` and `sigma3-F5-resume1-log.txt`.
- 30120: M37890-second projected source oracle; **finished incomplete**. Its unchanged lower next expansion was repaired mathematically as described above.
- 16951: initial M378 V4 Σ₃ run; **finished with rating-pool cap**. Its checked partial DAG was used as prior for the successful V5 resume.
- 37208:24 M138×M157 correlation screen; **finished**.
- Parent86044: M1140 base+first; **finished**. Independent base verification also finished; see report.

The intentional turn interruption during handoff did not occur inside a running compute call: only status reads and messages had just completed. Process listing from this sandbox did not show a research job, but sandbox process namespace may not expose other sessions; the artifact statuses and owners' messages are the reliable evidence. No search or certificate job was launched after the replacement request.

## Recommended immediate continuation

1. Read the proof handoff and parent restart manifest; coordinate ownership with the new proof agent. Preserve the user's arXiv ban.
2. Finish independent reference upper checks for378/628/684 using their **complete-positive pickles** and the external product checker. Do not rerun completed searches. These checks are explicitly pending, not silently assumed.
3. Start referenceΣ₃ positive-witness searches for1088 and1140 against their current allowed graphs4696/4764, using V5 and durable output directories. A pair outside a first graph is initially a guide: determine whether ordinary later expansion repairs it before calling it a counterexample.
4. Coordinate exact/lower ordinary updates and stop upper bounds for the later gates. The targeted delayed periodic rating is the new structural mechanism; full source oracles may be large, so exploit the already certified old expansion embedding and local upper languages.
5. If V5 times out, verify the positive partial DAG, export historical primitives, and resume with proof splicing. Never discard work or restart all primitive closure unnecessarily.
6. If a Found occurs, independently check the positive Σ₃ derivation, exact input aperiodicity, and the algorithm's actual stopped downset. Only then assert a genuine counterexample.
7. If later gates are negative, continue new structured mutations/correlations. The user's instruction remains to pursue completeness/proof/counterexamples, not to stop after a negative test batch.

No general completeness theorem or genuine incompleteness witness is claimed by this handoff.

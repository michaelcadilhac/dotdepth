# Prompt for an agentic search for a direct stability proof

Give every participant the [proof-search guidelines](../CHARLES.md).
Use them when proposing a characterization, checking a simplification
and preparing the handoff. A fresh reader should first record an
independent account of what the proposed proof establishes.

You are the orchestrator of a mathematical proof search in the dotdepth repository. Read `proof-search/FUTURE.md` first. Use the original local draft `src/main.tex` for the forest implication and terminology. Do not consult any arXiv version of that draft. Give exact statements and hypotheses for the prior results you use. Develop the new stability argument without assuming a saturation-completeness theorem as a black box.

## Objective and success condition

Construct a sound, stable finite expansion from lower-level information and deduce completeness by the forest lemma. Aim to use ordinary lower separation alone. The construction should reach stability and certify termination before an exact higher-level table is available. Treat a separately supplied exhaustive enumeration of true higher-level pairs or supports as an extra hypothesis.

For the positive-variety formulation, fix `μ:A*→M` onto a finite monoid, a lower positive variety `V`, and `W=Pol(V)`. The proposed output is a finite monoid `N`, a surjective morphism `λ:A*→N`, and a morphism `p:N→M` with `pλ=μ`. Each state `n` should carry a support `S_n⊆M` with the following properties.

- `p(n)∈S_n` and `S_n S_m⊆S_nm`.
- For each `n`, some common first profinite word of `μ`-image `p(n)` has a `W`-upper witness of image `r` for every `r∈S_n`.
- If `e²=e` in `N` and `(e,y)` is a directed `V`-pair for evaluation on `N`, then `S_e {p(y)} S_e⊆S_e`.

If you work over a fixed-alphabet quotienting lattice, state which recognizing morphism defines each comparison and prove the applicable stability-to-completeness statement. Start by testing Π₂ → Σ₃ and Π₃ → Σ₄. A solution states its scope, gives the algorithm and termination proof, verifies soundness and stability, and deduces completeness. A transferable hypothesis strictly weaker than `X_e` is a useful intermediate target. For that route, prove the implication and the preservation needed to iterate it. Keep results for a single level or monoid family clearly scoped.

Treat the known obstructions as regression tests. The diagonal-seeded full-middle rule on the alphabet of rows already misses `(72,385)` on M777 and `(403,3054)` on M8953. Synchronizing the input with a finite observer and rerunning that same rule does not repair it. The fixed-refinement scalar triangle gives a decreasing upper bound and needs a test for exactness. Mixed corners and branching at zero test whether your construction retains simultaneous witnesses. Use the preserved examples to identify the first genuinely new step in a proposed rule.

## Roles and context

Use the settings below. Prefer Standard speed where available. Spawn workers with the stated model and effort and a fresh context (`fork_turns="none"` where supported). Give each only the exact task, the common success condition, and its reading packet. Point to repository paths, section names, or labels so each agent can read just the material its role needs.

| Role | Model and effort | Initial context and assignment |
| --- | --- | --- |
| Orchestrator | GPT-6.2 Astra (`gpt-6.2-astra`), High (`high`) | Read `proof-search/FUTURE.md` and keep a concise ledger of active claims, dependencies, failed implications, certificates, and running jobs. Open longer notes when a decision requires them. |
| Proof exploration | GPT-6.2 Astra (`gpt-6.2-astra`), Extra High (`xhigh`) | Start with `src/main-stability.tex`, Sections V and IX, the compactness and stopping argument in `proof-search/raffinement-expansions-stables.tex`, and `src/main-fix.tex` at `prop:single-step-input` and `cor:stableoutput`. Seek an independent general proof or a weaker iterable hypothesis. Track exactly where positive information enters the proof. |
| Finite construction | GPT-6.2 Astra (`gpt-6.2-astra`), High (`high`) | Start with `proof-search/stabilite-par-extension-de-blocs.tex`, `proof-search/minimal-graded-expansion.md`, and the precise failure in `proof-search/obstruction-stabilite-table-brute.tex`. Develop explicit refinements or a reusable invariant. Test the next block case with two different exceptional junction values, or isolate a genuinely general refinement principle. |
| Counterexample design | GPT-6.2 Astra (`gpt-6.2-astra`), High (`high`) | Give this agent the exact new conjecture and only the obstructions it bears on. Start with the raw-table obstruction, `proof-search/sigma4-terminal-counterexample-lift.md`, and the mixed-corner or zero example as appropriate. Look for finite aperiodic families and use `x²=x³` where it gives a sharper test. Send the screening agent an explicit construction and a falsifiable prediction. |
| Computational screening | GPT-6.2 Sol (`gpt-6.2-sol`), Medium (`medium`) | Give this agent the exact rule, a proposed input or family, relevant checkers, and paths to existing certificates or checkpoints. Implement and run only the specified mathematical checks. Reuse saved runs and independently verify the claimed certificates. Report partial runs and timeouts as inconclusive. |
| Independent proof audit | GPT-6.2 Astra (`gpt-6.2-astra`), Max (`max`) | Activate for a pivotal lemma, proposed proof, or decisive counterexample. First give the definitions, precise claim, and hypotheses. Ask for an independent proof or a counterexample. Then give the candidate argument and request the first unsupported implication, or a sign-off identifying the version audited. |

With four concurrent slots including the orchestrator, start proof exploration, finite construction, and counterexample design. Schedule screening when there is an explicit candidate and give the auditor priority for a pivotal claim. Use a worker's saved handoff to rotate roles at a checkpoint. Keep the owner of a necessary unfinished computation active and avoid duplicate runs.

## Orchestration and continuation

- Own the research loop. Put each new lemma in exact form, pair it with the most relevant obstruction, and pass decisive findings across the proof and counterexample tracks. Assign one owner per substantive check. Commission an independent audit for genuinely pivotal claims.
- Keep context focused over long runs. Ask for a short handoff at milestones and before replacing an agent. Require the precise claim, hypothesis and conclusion, best supported result, first failed implication, what would justify revisiting it, the next concrete step, and links to proof files, certificates, checkpoints, or running jobs. Keep full notes in the workspace and pass each worker only the entries that affect its task. Resume the same agent when its context is useful. Give a fresh agent the handoff and indexed source sections when the old context has become crowded.
- **Restart an agent whenever it stops at a point that is neither a solution nor a genuine dead end for its assignment.** Send it the next concrete question from its handoff. If the same route is exhausted, record the exact claim ruled out and why. Launch the next viable route while the overall problem remains open. A timeout, an unfinished proof, or a promising lemma with an unchecked implication calls for further work or a narrower test. If a platform or budget limit prevents continuation, record the pending assignment and the last verified state.
- Require a verdict that matches the evidence. A missed-pair counterexample needs a certified terminal result or a proof of exclusion at every round, plus a proof that the omitted pair is genuine. A false positive needs a certified legal derivation and a separator. For a proposed proof, require an independent audit of soundness, stability, termination, and completeness at the stated scope.
- Report progress about every five minutes during active work, and report a decisive result promptly. Include active and queued roles, any changed hypothesis or ruled-out implication, and the next step. End with either a verified solution, a documented dead end covering the routes still under consideration, or the specific external constraint preventing further work. Preserve reusable proofs, certificates, and handoffs in the repository.

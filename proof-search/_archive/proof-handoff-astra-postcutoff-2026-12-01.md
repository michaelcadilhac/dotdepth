# Proof-search replacement handoff, 1 December 2026

Read proof-search/_archive/unified-research-handoff-2026-12-01.md first. This note covers
subsequent proof work. The original task is the all-element/full-idempotent
Π₂→Σ₃ expansion on finite aperiodic inputs. No general completeness proof
or genuinely omitted pair has been established. Do not consult the user's
arXiv version or src/main-arxiv.tex.

## Strongest new result

**No stable relational proof restricted to the input synchronized with a
finite BΣ₂ original-alphabet profile can work on every input.** This
holds even when the profile and the stable relational map may be chosen
for a single forbidden pair. The explicit test input is a finite
aperiodic partial-transformation monoid M1250, with 56 minimized states
and maximum power stabilization exponent 3. The pair (160,1194) has a
direct Σ₃ separator. For *each* BΣ₂ profile η, three independent genuine
typed comparisons give two outside entries A=322 and B=325 at one
idempotent (160,p) and a Π₂ middle C=65 at that same element. Stability
forces ACB=1194 there. The proof uses the pointwise conclusion of the
manuscript's independent stable-implies-complete lemma. It does not use
upper-level saturation or any conjecture about the ordinary expansion.
This pair is genuinely **false**, so its exclusion is required and is
not an algorithm counterexample.

Read proof-search/sigma3-lower-profile-stability-obstruction.md for the full
proof (strict profinite comparison, three-field parser, original
separator, and universal quantification over profiles).
experiments/sigma3_lower_profile_parser.py reconstructs and checks the
concrete monoid. proof-search/_archive/sigma3-lower-profile-parser-verification.json is
the checked output. An explicit Σ₃ recognizer factor remains possible;
the theorem is specific to lower-level profile factors.

## Other rigorously checked results

* proof-search/_archive/sigma3-joint-base-forest-proof.md proves the general joint-base
  filter by a direct uniform BΣ₂-profile / long-arity Simon-forest argument.
  Retaining 2^|M| outside children gives the square-pruned support. The
  replacement should audit this general argument before presenting it
  as independently reviewed. On M378 the integrated verifier passes
  1,767 joint tests without even the symmetric base upper, giving the
  1,639-pair first graph. Relevant files are
  experiments/verify_sigma3_joint_forest378.py,
  proof-search/_archive/sigma3-periodic378-base-positive.json.gz and
  proof-search/_archive/sigma3-378-joint-forest-verification.json.
* proof-search/_archive/sigma3-347-profile-obstruction.md proves three limitations.
  In M347 a common sound rating with idempotent subset
  F={28,151,160,225,250,263,305} survives in one idempotent original
  BΣ₂ profile, for *every* finite profile. The untyped support
  G(151)∩α(η⁻¹(p)) thus contains 250,305,151 and its arbitrary powers
  retain 250 and151, while 250·225·151=160 is a false target. Also
  every Σ₃ separator of (151,160) splits two BΣ₂-equivalent words
  inside the zero fiber, so none is recognized by (α,η). A separate
  delimiter construction disproves unqualified insertion between two
  different loops merely sharing an idempotent full BΣ₂ profile.
  The exact E1355 premise has a compact 26-node positive certificate:
  proof-search/_archive/sigma3-347-profile-obstruction-premise.json, checked by
  experiments/verify_sigma3_profile_obstruction347.py using
  proof-search/_archive/sigma3-347-target-base-positive.json.gz. See
  proof-search/_archive/sigma3-347-profile-obstruction-verification.json.
* On M347 itself a *relational* lower-profile upper does succeed, in
  contrast to the syntactic-recognizer obstruction there. The profile
  only tracks whether an a occurred while the half controlled by e/f
  was upper, from both possible initial halves, and the final halves.
  This eight-element BΣ₂ profile gives N634. Its stable relational map
  has exactly the true 1,131-pair graph; independent checks covered
  401,956 products and 58 idempotents, with 2,238 rating memberships.
  Files: experiments/verify_sigma3_relational_profile347.py,
  proof-search/_archive/sigma3-347-relational-profile-verification.json.
  An exploratory analogous single-trigger profile (open b, close d,
  event c) gave the exact graph on N267 over M157; the latter does not
  yet have a dedicated durable verifier. Temporary exploratory drivers:
  /tmp/agent-astra-profile-scan.py, /tmp/agent-astra-profile157.log.
* The direct M157/M347 separator certificates, primitive-defect reduction,
  and gated M1088/M1140 consequence are already in the unified handoff.
  Further identifiers are also listed in proof-search/_archive/proof-agent-supplement-2026-12-01.md;
  the present handoff supersedes that supplement's earlier speculation
  that an arbitrary BΣ₂ relational refinement might suffice generally.

## Open M1250 run and precise next checks

No long computation is still running. All jobs from this agent have
finished. No reference Σ₃ saturation for M1250 has been launched.
The counteragent was informed that this was proof-agent-owned. The
replacement owns it unless root reallocates.

The projected input Σ₂ oracle returned normally, with 48,846 pairs,
5,385 maximal ratings, 53,572 additions, and 4,085 content states.
Its positive DAG and upper list are saved, but **the base positive and
upper independent checkers have not yet been run on this input**.
Using that oracle, E₁ has 39,145 elements, seven generators, 1,679 maximal
ratings, and graph size 9,308. The two genuine pairs (160,322),(160,325)
are already present; the false pair (160,1194) is excluded. No E₁ Π₂
oracle or stop computation has been run. A complete 39,145² explicit
Python table would be expensive.

The joint filter has 25 distinct escapes in 16,541 tests, all 25 surviving
the symmetric base upper. The escape with first 160 is (160,1194).
The other 24 have first coordinates 801,870,901,928,987,1072. Two-sided
quotients of the known separator eliminate the original escape and the
six (s,941) escapes (context (103,6)). For the remaining 18 that particular
test was inconclusive; they are not established genuine pairs. A
26-state DFA for the known separator with valid complete syntax likewise
did not eliminate the other 18. The first graph may already be complete.
Potential next steps are checking direct positive witnesses or new
target-specific separators for these 18, and independent verification of
the saved lower-level base DAG/upper; if a genuine new pair is found one
still needs a terminal graph exclusion to refute the algorithm.

Durable cache: proof-search/_archive/research-cache/lower-profile-parser1250/
contains base-positive.json.gz, base.jsonl.gz, first.pkl.gz, base.log,
sep.log. Original working copies and regenerated literal table are in
/tmp/agent-astra-parser1250/. The first pickle has elements, generators,
transitions, pairs, base_rows, table; ratings are bitmasks, elements use
identity-first/sorted order. Regenerate base.in and base.projection.txt
with python experiments/sigma3_lower_profile_parser.py --export DIR.
The temporary explicit separator exploration is /tmp/agent-astra-parser-sep.py.
No files or computation in anyone else's research scope were changed.

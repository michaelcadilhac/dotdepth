# Unified research handoff: completeness of the modified expansion at Σ₃

**Integration cutoff: 1 December 2026, 11:41 UTC (12:41 Paris). Repository: `/home/micha/src/dotdepth`.** Later process changes belong in the linked live inventory.

This document is for a researcher or agent with no prior conversation context. It integrates the proof and counterexample handoffs, the earlier side investigation, and the verified results obtained after the two agents were replaced. It explains the problem, separates the algorithm variants, records positive results and refuted approaches, and gives enough computational information to continue without restarting completed searches.

**The central problem is still open in this investigation.** For the modified all-element, fully-idempotent expansion with input variety Π₂ and target Σ₃, soundness and termination are established. We have neither a general completeness proof nor a genuine omitted-pair counterexample. There are real counterexamples to earlier variants, and several strong counterexamples to proposed proof invariants. None of the latter is a counterexample to the current algorithm.

The latest substantial advances are direct completeness proofs and finite certificates for the 157- and 347-element benchmarks, exact pair certificates resolving the 1088- and 1140-element late-periodicity candidates, and a joint base-imprint filter resolving five correlated-product inputs. A new independent finite-profile proof of that filter has also been written, pending separate audit. Independent reference upper checks for inputs of sizes 628 and 684 remain pending. Research continues; job information below is a dated snapshot, not a promise that a process is still alive.

## 1. Instructions, scope, and how to use this document

The user originally supplied the repository of a paper containing a fatal flaw and asked us to find it **without consulting the arXiv version, which identifies the flawed lemma**. This prohibition remains in force: **do not read `src/main-arxiv.tex` or the user's arXiv version**. The permitted manuscript is `src/main.tex`. Other authors' papers are not covered by the prohibition.

The user subsequently clarified the computation, requested counterexamples to the full iterative construction, and then asked for a proof or counterexample for the modified algorithm targeting Σ₃. They explicitly requested a proof agent and a counterexample agent working in parallel. They want a genuine failure of pair completeness, rather than merely nontightness, a missing joint rating, or a failure of a convenient invariant. For the proof route, they want an independent argument, rather than an appeal to Place's saturation-completeness theorem as a black box. Reference saturation remains useful for finding examples and certifying individual finite cases; its role must be stated honestly.

Current agents, explicitly instantiated using `gpt-6.2-astra` at the user's request:

| Agent | Role |
|---|---|
| `/root/sigma3_completeness_astra` | Independent proof and separator constructions; M157/M347 direct proofs completed, now developing finite BΣ₂ profiles and a direct proof of the joint filter. |
| `/root/sigma3_counterexamples_astra` | Structured counterexample search, reference computations, and finite filters; currently testing return bridges on correlated products. |
| `/root` | Coordination, independent verification, shared tools, and this integrated record. |

The former agents `/root/sigma3_completeness_proof` and `/root/sigma3_counterexamples` wrote their handoffs and were replaced. Their historical process lists are superseded by Section 13 here.

All paths below are relative to the repository unless explicitly absolute. The tool working directory may start one level higher, at `/home/micha/src/dotdepth`. No applicable `AGENTS.md` was found. The manuscript has not been edited. Research artifacts are in `experiments/`, `output/`, and `/tmp`. Temporary computation files disappeared during an environment change and were recovered by the user; use them, but save important new results durably under `proof-search/_archive/research-cache/`.

This document incorporates these sources without requiring them as introductory reading:

- `proof-search/_archive/proof-handoff-main-2026-12-01.md` — original proof-agent handoff.
- `proof-search/_archive/counterexample-handoff-main-2026-12-01.md` — original counterexample-agent handoff.
- `proof-search/_archive/proof-handoff-side-2026-11-30.md` — extensive earlier independent proof investigation.
- `proof-search/_archive/sigma3-power-before-pair-lemma.tex` — current positive structural lemmas.
- `proof-search/_archive/sigma3-self-pair-invariant.tex` — self-pair investigation and refutations.
- `proof-search/_archive/pdf/modified-expansion-sigma3.tex` — soundness and the modified algorithm.

The older handoffs remain useful for provenance. Their instructions to start the 1088/1140 reference searches, and their description of the 378 upper check as pending, are now obsolete. Prefer the reconciled statuses here.

## 2. Mathematical background and conventions

### 2.1 Language classes and pairs

Fix a finite alphabet A and a surjective morphism α:A*→M into a finite monoid. The inputs of interest are **aperiodic**: for each x∈M, its powers eventually stabilize, equivalently M has no nontrivial subgroups. A uniform exponent n then satisfies xⁿ=xⁿ⁺¹ for every x.

Σₙ and Πₙ refer to the first-order alternation hierarchy over finite words with order, FO[<]. Σₙ begins existentially, Πₙ begins universally; the classes include lower levels. BΣₙ denotes Boolean closure. A positive variety is closed under the usual positive Boolean operations, quotients, and inverse morphisms. Polynomial closure Pol(V) consists of finite unions of marked products of V-languages. The steps relevant here are

    Σ₂ = Pol(Π₁) = Pol(AT),       Σ₃ = Pol(Π₂),

where AT is the Boolean algebra of alphabet-testable languages. These identities are being used with the manuscript's language conventions.

For a class C, a **C-pair** (s,t) of α means that no C-language contains the whole fiber α⁻¹(s) while avoiding α⁻¹(t). This is an oriented relation. Reversing a Σ₂-pair gives a Π₂-pair. Do not silently symmetrize it or assume it is transitive.

Equivalently, one can use profinite witnesses u≤C v with α̂(u)=s and α̂(v)=t. The preorder means that membership of u in a clopen C-language forces membership of v. An ordinary finite pair computation is a finite-image representation of this relation; it does not license pulling an inequality backwards through an arbitrary word substitution.

The symbol ω denotes an idempotent power in a finite monoid and the corresponding profinite operation when applied to profinite words. A numerical exponent sufficient for one finite monoid is not a universal logical identity. Distinguish the two uses in proofs.

### 2.2 Expansions, ratings, and downsets

An expansion is a finite submonoid

    E ⊆ M × 2^M,
    (s,F)(t,G) = (st,FG),       FG={fg:f∈F,g∈G},

with s∈F for every actual element (s,F). The first projection π:E→M is a surjective homomorphism. The set F is a **rating**, recording several possible target images with a common logical source witness. The identity is (1,{1}).

A full idempotent is an element x=(e,F) satisfying **both** e²=e and F²=F. Idempotence of the first coordinate alone is insufficient.

Order ratings at the same first coordinate by inclusion. Write

    ↓E = {(s,F): s∈F and F⊆G for some (s,G)∈E}.

An element is maximal if its rating is inclusion-maximal among elements with the same first coordinate. Equality of maximal **sets**, with first coordinates retained, is equivalent to equality of downsets. Equality of their cardinalities is not.

The graph reported by an expansion is

    Graph(E) = {(s,t): t∈F for some (s,F)∈E}.

This graph forgets whether two targets occur together in a common rating. Pair completeness is therefore strictly weaker than capturing every possible joint rating. A missing union of ratings can coexist with a complete graph.

For pairs on E, use its evaluation morphism from the full alphabet of E-elements, or a justified equivalent generating presentation. Define

    P_E(x) = {π(y): (x,y) is a Π₂-pair of E}.

The implementation obtains this by computing Σ₂-pairs (y,x) and projecting the first endpoint y. Be especially careful with the reversal and with the distinction between indices in E and indices in M.

### 2.3 Soundness has a simultaneous meaning

The useful invariant is stronger than graph soundness. For each x=(s,F) there is one profinite word u over the **original alphabet** with α̂(u)=s, and words v_t for all t∈F, such that

    u ≤Σ₃ v_t,       α̂(v_t)=t.

The same u works for all t. This permits products and controlled sandwich insertions. Separate soundness of every pair (s,t), with unrelated source witnesses, does not permit arbitrary unions or sandwich closure.

Choosing one such source for every E-letter defines a substitution τ from free E-words to original profinite words. It generally **does not factor through evaluation in E**. Equal E-products need not have equal or logically equivalent chosen original witnesses. This distinction is the recurring obstruction in the proof search.

## 3. The four computations that must not be conflated

| Computation | Rule or restriction | Established status |
|---|---|---|
| Elementary “trivial pairs” | Add (x^ω,x^ω y x^ω) for each V-pair (x,y), then close under products. | Sound. Completeness is a separate question. This is what the user meant by “computation of trivial pairs.” |
| Formal construction in the paper | Generate using updates of maximal fully-idempotent expansion elements. | Incomplete already for input Π₁, target Σ₂; explicit M138 example. |
| Printed Algorithm 1 | Update all elements but test only first-coordinate idempotence. | Unsound already for input Π₁, target Σ₂; explicit M60 example. |
| Current modified algorithm | Update all elements, requiring full idempotence. | Sound and terminating; complete for Π₁→Σ₂; completeness for Π₂→Σ₃ is open here. |

An early interpretation of “trivial pairs” was corrected by the user. Do not revive conclusions based on a broader, unsound interpretation of that elementary rule. Likewise, literal input V=Σ₁ would give Pol(Σ₁)=Σ₁; the user explicitly clarified that their intended lower step was **input Π₁, target Σ₂**.

### 3.1 Exact current algorithm

Start with all diagonals:

    E₀ = {(s,{s}):s∈M}.

At a stage E, compute P_E and update every element:

    T_E(s,F) = (s, F ∪ F P_E(s,F) F)  if s²=s and F²=F;
               (s,F)                otherwise.

Then set

    E⁺ = ⟨ T_E(E) ⟩¹.

This is **replacement followed by generation**. It is not defined as adjoining all of E to the new generators. Do not silently change it to E⁺=⟨E∪T_E(E)⟩¹. Although actual inclusion E⊆E⁺ occurs in many tested examples, only downset inclusion is automatic in general.

Stop when

    ↓E = ↓E⁺,

equivalently when their sets of maximal pointed ratings agree. Return Graph(E). An unchanged graph, unchanged element count, unchanged maximal count, or a plateau under a partial pair oracle is not a stopping certificate.

### 3.2 What went wrong in the original proof

The update is specified on letters and hence extends to a morphism on **free words**. The problematic reasoning treats that extension as if it were a well-defined homomorphism on the **evaluated finite expansion**. Fixing particular generators or maximal generators does not imply fixing their products, including hidden nonmaximal idempotents. The M138 computation makes this failure concrete: a maximal nonidempotent A is fixed while its idempotent square A² must be enlarged, so T(A²)≠T(A)².

This is separate from the valid stable-expansion completeness lemma in `src/main.tex`, labelled `lem:completeness`. The difficult and flawed step is constructing an appropriate stable, sound expansion from the iteration, not the general implication from genuine stability to completeness.

## 4. Positive results that can be reused

### 4.1 Soundness and termination of the modified algorithm

Full-idempotent updates preserve the simultaneous original-alphabet witness invariant. The polynomial-closure inequality used is

    u^(ω+1) ≤Pol(V) u^ω v u^ω       whenever u≤V v.

For all partners of a full idempotent x, combine source witnesses into one common product, with x on the outside, then make the desired insertion in one factor. Full idempotence ensures that products of old ratings retain the required outside choices. Products of updated elements preserve common witnesses. The detailed proof is in `proof-search/_archive/pdf/modified-expansion-sigma3.tex` and the stronger lemma note.

Each old element is dominated by its update, and products preserve domination. Thus ↓E⊆↓E⁺. There are finitely many pointed subsets of a finite M, so the sequence of downsets terminates. This proves termination under the actual stopping test; it says nothing by itself about completeness.

### 4.2 Independent completeness for Π₁→Σ₂

The side investigation gives a proof using scattered subwords and Simon factorization forests, independent of Place's pointed-imprint completeness theorem. This is the lower-level proof to reuse; the older `proof-search/_archive/pdf/printed-algorithm-pi1-completeness.tex` still invokes a saturation theorem and should not be described as the independent proof.

Let D be the terminal downset and track β(w)=(α(w),alph(w)). Consider triples (s,B,F) with a witnessing word over D whose evaluation dominates (s,F), and which contains the diagonal letter for every original letter in B. This family contains trivial triples and is downward and multiplicatively closed. At a full idempotent it also satisfies

    (e,B,F) ⇒ (e,B,F α(B*) F).

To prove this closure, repeat a witnessing D-word enough times to select representatives of all α(B*) as scattered subwords. Lift its letters to E-dominators and take an idempotent power. The old idempotent rating F survives. Scattered-subword comparisons give the required Π₁ partners; stopping puts the update in D. Sandwiching with the original witnessing word restores the alphabet markers.

A bounded-height Simon forest for β then gives a finite Σ₂-cover of every β-fiber with ratings in this family. At an idempotent node, there are finitely many child cover types K_i with ratings F_i. Let R be the finite semigroup of ratings generated by them. Long sequences contain short blocks with idempotent rating; a coarse bound is L=2^(3|R|)+1. Use pieces K_U of at most L child types, or K_U B* K_V where U and V have the same idempotent rating. The latter is allowed by F α(B*) F. Greedily choose the first short idempotent block and its last later matching block, swallowing the middle. Each repetition eliminates one idempotent block type from the remaining suffix, giving at most 2|R|+1 pieces. Only finitely many cover languages occur.

If (s,t) is missing from the graph, every language in the resulting cover of the s-fiber avoids the t-fiber; their finite union separates them. This proves pair completeness at this level. The proof uses all full idempotents, which explains why it does not rescue the maximal-only formal variant.

For exact-alphabet base certificates, intersect child covers with the BΣ₁ language alph(w)=B. A nonempty swallowed sequence then has exactly alphabet B; adjacent retained blocks are handled by multiplication with no middle. This justifies using α(words of exactly content B) in the finite Pol(AT) upper checker.

### 4.3 The sound power-before-pair rule

For **any** x=(s,F), not necessarily idempotent, the rating

    (s^ω, F^ω ∪ F^ω P_E(x) F^ω)

is simultaneously Σ₃-sound. This is called the strong or power-before-pair rule in the files. It does not assume E is aperiodic.

For witnesses u_y≤Π₂ v_y evaluating to x,y, use a common free-word source of the form

    B = x^ω (∏_y u_y^ω) x^ω.

After applying the original-alphabet substitution, aperiodicity of the logical class and the polynomial inequality allow the insertions. Do not replace this argument by the false claim that E itself is aperiodic.

If the middle image π(y) is already idempotent, powering the pair premise shows that ordinary update at x^ω covers the individual strong conclusion. Potentially new individual conclusions therefore need nonidempotent middle images. A strong **joint** rating can still be absent even when every one of its graph pairs is already present.

### 4.4 Strong closure gives closure on the entire downset

If all strong ratings from E are dominated in D=↓E, then every full idempotent (e,F)∈D satisfies

    (e, F∪F P_D(e,F) F)∈D.

Lift D-letters to E-dominators. The lifted source need not be idempotent, which is exactly why the strong rule is useful. Different partners can lift through different sources. The apparent union problem is resolved by multiplying the ratings F∪F r_i F: since F²=F, their product contains F and every individual sandwich. This result is useful for finite stopping certificates. It is not known to follow from ordinary stopping for all actual runs.

### 4.5 Stable local majorants at an ordinary stop

If ↓E=↓E⁺, each full idempotent q=(e,G)∈E has a full idempotent h=(e,H)∈qEq such that

    G⊆H,       GH=HG=H,       H P_E(h) H⊆H.

Choose a maximal idempotent local dominator. If its update K were strictly larger, stopping would supply an E-dominator L; (qLq)^ω would contradict maximality. If h≠q, then h is strictly below q in the J-order, because qh=hq=h and equality of their J-classes would force equality in the finite local monoid qEq.

This gives a possible induction parameter, not a cover construction. It does not give a monotone or multiplicative selection of h, preserve old P-rows, or imply scalar local units eH=He=H. Padding a pair by h changes the projected middle r to ere, which may lose precisely the information needed.

### 4.6 First-round self-pairs and a common internal witness

Define I(E) by F⊆P_E(s,F) for every (s,F)∈E. It holds throughout the first expansion E₁. If I holds at a stage, a full-idempotent update h=T_E(e,F) is itself idempotent, and eP_E(e,F)e⊆P_E⁺(h). General preservation of I is false; see M347 below.

There is a stronger first-round fact. Every (s,F)∈E₁ has one profinite **E₁-word** u evaluating to (s,F), with u≤Π₂ v_t and π(eval(v_t))=t for every t∈F. At an updated diagonal generator (e,X), multiply individual source witnesses. Its idempotence and ete=t for t∈X allow replacement of one factor by a target. Singleton generators and products preserve the property.

This is an internal Π₂ witness, different from the original-alphabet Σ₃ witness. It must not be extended to later stages without proof: later self-pair failures already rule out such a general extension.

### 4.7 Cyclic power unions

If x=(s,F) has a common internal Π₂ witness, let

    q=x^ω=(s^ω,G),       Z=⋃_{k≥0} F^(ω+k).

Then Z⊆P_E(q), and ordinary update at q contains Z. For t∈F^(ω+k), take products of n!+k target witnesses and a convergent subsequence. Π₂ aperiodicity identifies u^(ω+k) with u^ω at the logical level, even if E is periodic. Finally GZG=Z.

Consequently, a second ordinary round recovers every such cyclic union generated by a first-round element. This explains why the actual first-round periodicity in M378 is repaired.

Using the original-alphabet common Σ₃ witness instead proves that (s^ω,Z) is sound at **every** stage. Thus cyclic union remains a sound diagnostic for late periodicity, even when internal Π₂ self-pairs fail. It does not prove that the ordinary algorithm recovers the union.

### 4.8 First-round elements persist

For e²=e, the first updated diagonal generator has rating

    X_e={e}∪eP_M(e)e.

Any future partner projects into P_M(e), a subsemigroup, so this generator is permanently pointwise stable. Other original generators that remain unchanged are nonidempotent diagonals. Therefore **E₁ is contained in every later expansion**, although arbitrary E_i⊆E_i+1 is not established.

### 4.9 Genuine stability gives an independent upper bound

The manuscript's `lem:completeness` proves the following useful statement. Let N map surjectively to M by π, and assign ratings R(x) containing π(x), with

    R(x)R(y)⊆R(xy),
    R(e)π(y)R(e)⊆R(e) whenever e²=e and (e,y) is a Π₂-pair of N.

Then the projected relation contains all Σ₃-pairs of M. This follows by the profinite factorization-forest decomposition and polynomial factor-transfer lemma, labelled `forest` and `almeida` in `src/main.tex`. Leaves, binary products, and idempotent nodes are handled respectively by trivial membership, multiplicativity, and stability. This proof does not assert that the current iteration constructs such an R on its final E.

One can always compute a stable **upper** relation by starting from singleton ratings and closing these rules on a fixed monoid. It need not be sound. This is useful if the extra pairs can be excluded separately by explicit separators, as now done for M157.

### 4.10 Newly formalized primitive-defect reduction

The replacement proof agent has saved `proof-search/_archive/sigma3-primitive-defects.md`. For a reflexive multiplicative graph G⊆M², define its direct defects by

    B(G) = {(e,a r b)∉G : e²=e, (e,a),(e,b)∈G, (e,r) a Π₂-pair}.

The proposed reduction, with a proof based on the same forest and factor-transfer ingredients, says: **if G misses a genuine Σ₃-pair, B(G) contains a genuine Σ₃-pair.** Choose a first failing node of a factorization decomposition of a source witness. Binary nodes cannot fail first; at an idempotent node, the two outside comparisons are in G and the middle comparison weakens to Π₂, giving exactly a defect of the displayed form. At this level singleton languages handle the leaf cases.

Thus independently separating all direct defects would prove completeness of G. M157 has 24 distinct direct defects, all excluded by its explicit separators. The general argument is newly written by the proof agent; the root has checked its intended structure against the manuscript but has not completed a separate line-by-line audit. Keep that status distinct from the completed finite M157 verifier. This is a promising reduction of the general problem, not a proof that defects of every stopped expansion are separable.

## 5. Genuine counterexamples to earlier variants

### 5.1 M138: the formal maximal-only iteration is incomplete

Take the following partial transformations on states 0,…,9; −1 means undefined and products act left to right:

    a = (0,-1,1,2,3,5,6,7,8,9)
    b = (-1,-1,-1,0,2,5,6,8,-1,9)
    c = (5,6,7,8,9,-1,-1,-1,-1,-1)
    d = (-1,-1,-1,-1,-1,0,1,2,3,4)

These are increasing partial injections. Their monoid has 138 elements and satisfies x⁴=x⁵. Set s=α(bb)=id_{5,6,9} and t=α(bbdbc)={9→7}. The formal maximal-only construction with input Π₁ stops without this genuine Σ₂-pair.

| Stage | Expansion size | Maximal ratings | Graph pairs |
|---|---:|---:|---:|
| 0 | 138 | 138 | 138 |
| 1 | 1566 | 165 | 986 |
| 2 | 588 | 165 | 986 |

The maximal sets at stages 1 and 2 are actually equal, not merely equinumerous. The exact Σ₂ relation has 1050 pairs, so 64 are omitted.

A short positive witness avoids reliance on an oracle. Let

    E=(dca)^ω,   F=E(dac)E,
    U=(baaE)^ω, V=(baaF)^ω, W=dbca.

Alphabetic polynomial inequalities give E≤Σ₂ F, hence U≤Σ₂ V, and U≤Σ₂ UWU≤Σ₂ UWV. Their images are α̂(U)=s and α̂(UWV)=t. A hidden nonmaximal full idempotent above s is excluded by the maximal-only update; a maximal nonidempotent A is fixed although its square is not. This concretely exposes the false homomorphism step.

The printed algorithm finds all 1050 pairs on this input. The current modified algorithm has trajectory 138→1566→2094→2094 and also finds all 1050. Thus this example must not be reported as a counterexample to the current algorithm.

Artifacts: `proof-search/full-expansion-counterexample.tex` and `.pdf`; `proof-search/full-expansion-counterexample-verification.json`; `experiments/full_expansion_counterexample.py --full-oracle`.

### 5.2 M60: first-coordinate idempotence is insufficient for soundness

A separate aperiodic 60-element input makes the printed Algorithm 1 return 154 pairs when only 146 are genuine; eight are false. The modified full-idempotent algorithm has trajectory 60→136→136 and returns the correct 146. This is why the full test F²=F must remain in the current definition. Earlier scope questions about the printed algorithm have been resolved; do not merge its unsoundness with the modified algorithm's unresolved completeness.

The five generators on states 0,…,5 are

    a=(-1,0,-1,3,4,5)
    b=(-1,1,-1,2,-1,3)
    c=(3,4,5,-1,-1,-1)
    d=(-1,-1,-1,0,1,2)
    e=(-1,2,2,-1,5,-1).

Examples of falsely added pairs, written by representative words, are (bd,acd), (aba,ac), and (abc,ce). The printed trajectory is 60→136→148→148; the error first occurs in its second update. The `soundness_example` object in `proof-search/full-expansion-search-status.json` records all eight false pairs and the trajectory; recovered data are in `/tmp/dotdepth-full60-validated.pkl`.

## 6. Refuted invariants and dead ends

This section records mathematical obstructions, not just unsuccessful experiments. An incoming agent should avoid reproposing these statements without materially stronger hypotheses.

### 6.1 Generic idempotent lifting of pairs is false

A 9-element aperiodic monoid is generated by

    a=(0,2,-1), b=(0,-1,1), c=(1,-1,-1).

There is a Σ₂-pair (c,zero). A 10-element cover records the number of c's, capped at two. Its unique idempotent lift of the relevant zero image has count two, while the lift of c has count one. The language “exactly one c,” in BΣ₁, separates them. Both monoids satisfy x²=x³.

Thus a quotient pair cannot in general be lifted with a prescribed idempotent endpoint. This does not refute the actual algorithm, whose expansions have additional history and witness structure. Files: `experiments/idempotent_pair_lifting.py`, `proof-search/_archive/idempotent-pair-lifting-verification.json`.

A limited positive replacement uses bounded subword richness: for a fixed finite recognizing morphism η, sufficiently rich source words in a Π₂ comparison can force the finite-image pair (η(u)^ω,η(v)) to be a Π₂-pair. The threshold comes from finitely many Σ₂ separator ranks. This is a finite-image result, not a general profinite lifting theorem. It does not solve recombination: in matrix units one can have ab=e₁₁ but a^ω b^ω=0. Powering pieces separately destroys information.

### 6.2 Stable majorants cannot be selected monotonically

The 157-element benchmark has generators

    a=(1,1,-1,2,3,5,6,7,8,9)
    b=(-1,0,-1,-1,2,-1,6,8,9,-1)
    c=(5,6,7,8,9,-1,-1,-1,-1,-1)
    d=(-1,-1,-1,-1,-1,0,1,2,3,4).

Its first expansion E677 has exact graph size 549 and is a stopping point, although it has 24 pointwise-unstable idempotents. In its saved ordering, zero=13, e=α(bbb)=26=id_{6}, and f=α(bbdaac)=99=id_{6,7}. Actual elements include

    X=(e,{e})=E[157],
    Z=(e,{zero,e})=E[159],
    H=(e,{e,f})=E[163].

X is unstable, Z and H are stable full idempotents, and Z is maximal. The middle image α(bb) belongs to P_E(X) but not P_E(Z): passing to a stable majorant need not preserve partners.

There is an independent logical reason no sound common majorant can combine zero and f. Let

    K=(a+b+d a* c)*.

K is Π₂; its complement is a finite union of Σ₂ alphabet monomials. Explicitly, with B={a,b}, the complement is the union of B*cA*, A*dB*, A*cB*cA*, A*dB*dA*, and A*d a* b A*. K avoids the entire zero fiber and contains the entire f-fiber. Both K and its complement belong to Σ₃, so a rating containing both zero and f cannot have a common Σ₃ lower witness at any anchor.

A monotone stable-majorant selector c would satisfy c(X)⊆c(Z)=Z and c(X)⊆c(H), while c(H) contains f and cannot contain zero. This forces c(X)=X, contradicting instability. Richness does not help: explicit infinitely subword-rich source witnesses for Z and H lie on opposite sides of K. These witnesses and evaluations are in the side handoff, Section 6.4.

The three-state DFA for K, in a,b,c,d order, starts and accepts at 0:

    0: 0 0 2 1
    1: 1 2 0 2
    2: 2 2 2 2

Its product check reaches 161 states; zero is always rejecting, f always accepting, and e can be either. A 165-element synchronized refinement with this recognizer is a historical benchmark, not a tested counterexample.

### 6.3 Scalar local-unit identities fail on actual ratings

Do not infer eF=Fe=F, or even FeF=F, from full idempotence of (e,F). In E677, 66 of 144 full idempotents fail FeF=F. In E955 over M211, 72 of 136 fail it. The set-product identities GH=HG=H in the local-majorant lemma are different statements.

E677's pointed downset has 1301 elements, including 28 full idempotents absent from E itself. If empty or unanchored subsets are also counted, the size is 2602. Be explicit about this convention. Small experiments adjoining some hidden idempotents, producing monoids of sizes 693–709, found no defect but did not compute all pairs on the entire downset.

### 6.4 General self-pair preservation fails at M347

This is a fully verified failure, not an incomplete-oracle artifact. The trajectory is

    347 → 1355 → 1611 → 1611,

with graph already of size 1131 after the first round. Every one of the 256 elements newly present in the second round fails I(E); 56 of them are full idempotents. For example,

    q=E1611[98]=(28,{28,151,160}),   160∉P_E(q).

Another example is E[38]=(28,{28,61,68}) with 68 missing from its projected partner row. The final exact projected relation has 59,731 pairs and 10,431 maximal pointed ratings. Independent positive verification checked 21,443 proof nodes; the upper checker verified 108,805,761 products.

Of the 184 full idempotents of E1611, 156 are stable and 100 are both stable and self-paired. Sixty-eight have no stable+self-pair majorant even without a local-corner requirement. Thirty-two maximal elements fail I. Thus “choose a stable self-paired majorant” is also refuted.

Durable artifacts:

- `proof-search/_archive/sigma3-347-invariant-data.pkl` — input, old stages, exact E1611, projected rows, next elements.
- `proof-search/_archive/sigma3-347-input-reconstructed.pkl` — reconstruction matched the recovered original.
- `proof-search/_archive/sigma3-347-{positive.json,upper.txt,input.txt,projection.txt}.gz`.
- `proof-search/_archive/sigma3-347-stage2-{positive,upper}-verification.json`.
- `proof-search/_archive/sigma3-self-pair-stable-majorants-refutation.json`.

The original input is trial 141, default seed 584103, of `experiments/sigma3_interacting_lifts.py`. Restored temporary files include `/tmp/dotdepth-root-347-exact-next.pkl`, `/tmp/dotdepth-root-347-stage2.*`, and `/tmp/dotdepth-agent-sigma3-interacting-projected-clang/candidate-00141-347-expansion.pkl`.

### 6.5 Restricting self-pairs to powers of nonidempotents also fails

Let C={1,a,0}, a²=0. Π₂-pairs in E×C have equal C-coordinate and a Π₂-pair in the E-coordinate. Necessity follows from BΣ₁ recognition of the C-fibers; sufficiency lifts witnesses in coordinate 1 and appends the desired constant coordinate.

Whenever E⊆E⁺, the corresponding product expansion step is E×C→E⁺×C. The verified M347 trajectory is increasing, so the 1041-element product input has trajectory

    1041 → 4065 → 4833 → 4833.

The nonidempotent (q,a) has power (q,0), retaining the missing self-pair member (160,0). Thus even the weakened assertion “ratings at ω-powers of nonidempotents lie in their own P-row” is false. File: `proof-search/_archive/sigma3-product-weaker-invariant-refutation.json`. It is still not a completeness counterexample.

### 6.6 Sound ratings and downsets can be periodic

In E677 over M157,

    E[39]=(13,F5),       F5={13,65,81,91,103}.

This is a five-element Brandt semigroup with zero 13. Its subratings

    H={13,65,103},       G={13,81,91}

satisfy H²=G, G²=G, HG=GH=H, and H≠G. Since 13∈H⊆F5, the subrating (13,H) remains simultaneously sound. Adjoining it to all diagonals gives a sound surjective periodic expansion with 225 elements.

This refutes proposed routes through aperiodicity of sound downsets, or aperiodicity of powers of DA-pointlike/BΣ₂-pointlike subsets. The example is certified using just two Π₂ premises, (46,49) and (46,34), with a separately verified 20-node positive Σ₂ derivation. They give z=(46,{46,66,70}); then

    d z a z b c b d z c = (13,F5).

Files: `proof-search/_archive/sigma3-sound-periodic-subrating.{pkl,json}`, `proof-search/_archive/sigma3-sound-periodic-premises.json`, `proof-search/_archive/sigma3-sound-periodic-verification.json`, and `experiments/verify_sigma3_sound_periodic.py`.

This 225-element expansion was artificially adjoined, not an actual diagonal-start run. M378 below strengthens the obstruction by exhibiting periodicity in an actual first expansion of an aperiodic input.

### 6.7 Fixed-E stable recognition is impossible even after pruning

The first obstruction showed that no Π₂-stable rating assignment on the fixed monoid E677 could extend its current ratings while remaining within the true 549 Σ₃ pairs. Closing stability forces the false pair (66,77). The 18-step certificate and independent verifier are `proof-search/_archive/sigma3-fixed-expansion-stability-obstruction.json`, `proof-search/_archive/sigma3-fixed-expansion-stability-verification.json`, and `experiments/verify_sigma3_stability_obstruction.py`.

A stronger result starts on E677 from **only** ρ(x)={π(x)}, discarding every other old rating member. Multiplication and idempotent Π₂-sandwich stability still force the false projected pair (87,91). The derivation has 15 membership nodes and uses only Π₂ premises

    (258,191), (345,187), (435,485)

in E677. Their reversed Σ₂ pairs have a separately checked 17-node positive certificate: seven trivial nodes, seven products, three omega steps. Every initial membership was checked to be exactly the first projection. Both directions between 87 and 91 are Σ₂-pairs, so a single Σ₂ or Π₂ separator cannot explain their Σ₃ separation.

Files: `proof-search/_archive/sigma3-minimal-stability-obstruction.{json,pkl}`, `proof-search/_archive/sigma3-minimal-stability-premises.json`, and restored driver `/tmp/dotdepth-proof-minimal-stability157.py` with its log/pickle. The old agent verified all positive steps. A separate durable standalone verifier specifically for this stronger derivation has not yet been written. Exclusion of (87,91) now also has the direct separator in Section 7, independent of reference Σ₃ saturation.

Therefore a target-specific stable-recognizer proof cannot keep N=E677, even if it is allowed to prune old ratings. It must refine the recognizing monoid itself or use a different argument.

### 6.8 An arbitrary stopped expansion need not be strongly closed

The side handoff constructs a 17-element expansion over the six-element Brandt monoid with identity B₂¹, generated by diagonal a,b and x=(a,{a,b}). It is pointwise fixed by ordinary updates but lacks a strong joint rating. However its seed is **unsound**, and E is periodic. It only refutes an overly general algebraic implication from ordinary pointwise stability to strong closure. It does not refute the current sound, diagonal-start algorithm, and it does not provide an omitted individual pair.

The side handoff includes a standalone finite verification using count profiles, without a separation oracle. Do not spend more time rediscovering this example or promote it to a counterexample of the user’s requested kind.

### 6.9 Frozen auxiliary simulation loses the desired middle

An attempted simulation of reference PBPol(AT) auxiliary U-points was tested on frozen D=↓E763 over M211. A direct lift preserving the auxiliary root fails. Nevertheless all 1380 tested nontrivial whole conclusions were already covered or repaired by one ordinary update: 1252 belonged to D, and 128 were covered by an update using a possibly different middle.

Concrete configuration: x=E707=(195,{23,191,195,208}), auxiliary root 46, desired new member 135. Only E707/E709 dominate the old rating, and neither has a suitable projected partner 46. Ordinary update instead uses a partner with first image 135 (E504), or 188 (E683), and succeeds.

With original generators a,…,f and h=E23=(19,{19,23,35}), one explicit repair is

    P=(d h b f)^ω, Q=(e b c d f)^ω,
    U=P Q b Q,
    V=P (d b h f)^2 P · Q d Q b Q c Q.

Alphabetic insertions give U≤Σ₂ V, with E-evaluations E504 and E707. The frozen run had 7703 derivation nodes, 1183 maximal U entries, and 8180 idempotent subsets.

The unresolved general mixed expression is

    F=G1 H G2,       F r F=G1 H (G2 r G1) H G2.

Idempotence of an inner family does not make G1 and G2 individually idempotent. Powering G2G1 does not recover G2rG1. Replacing an arbitrary chosen inner rating by a nominal source H is unjustified. The example proves direct root-preserving simulation is too strong; it does not establish a general changed-middle simulation.

Restored files match `/tmp/dotdepth-proof-frozen-u211*`, including suffixes `-direct.pkl`, `-failure.pkl`, `-failure-small.pkl`; further files are `/tmp/dotdepth-proof-local-211-configuration.pkl`, `/tmp/dotdepth-proof-repair211.pkl`, and `/tmp/dotdepth-proof-211-repair-positive.json`.

### 6.10 The precise unresolved cover-transfer step

At a stable full idempotent h=(e,H), one can choose a Π₂ language K_h over the **expansion alphabet** containing its h-fiber and with π(K_h)⊆P_D(h). Stability then gives Hπ(K_h)H⊆H. What is missing is a valid use of this language on original words.

The diagonal embedding of an original word evaluates to a singleton rating, not to an arbitrary h. Substituting Σ₃ child-cover languages into a Π₂ language over rating letters may increase alternation; no closure theorem licenses that substitution. A cofinal stable-letter map at stopping does not solve this, because products of stable letters may be unstable. Compressing a factorization block to a stable majorant is another form of the same missing comparison-preservation claim.

A finite profile construction or target-specific refined recognizer might solve it. A proof that every optimal joint Σ₃ rating belongs to D would be stronger than needed and may be the wrong target. It is enough to build, for each absent pair, a separator; its intermediate ratings may lie outside D. The fixed-E obstruction above shows that even this route must allow refinement.

## 7. A new independent completeness proof for the M157 benchmark

This is a completed finite result obtained after the original two handoffs. It is useful both as a benchmark and as evidence that explicit separators can bypass impossible stable assignments on E677.

Let A={a,b,c,d}, B={a,c,d}, and K=(a+b+d a* c)* as above. Define

    L = K ∪ K d a* b ( B* ∪ a A* ∪ B* d a A* ).

K is Π₂, so L is Σ₃ by finite unions and marked polynomial products. It contains every word in fiber 87 and excludes every word in fiber 91. These fibers are respectively the partial transformations mapping {5,6} to 6 and mapping {9} to 9.

The proof tracks the two layers of the ten-state action. Before the first lower-layer b, the path from state 6 has local coordinate 1; that b sends it to 0. To survive another b it needs a lower-layer a first. The three suffix alternatives express this possibility. A surviving path from 9 instead goes from local coordinate 4 to 2 at the first lower-layer b and cannot survive that lower-layer a before the next b. If no further b occurs and that path survives, the path from 6 survives too. The full argument is in `proof-search/_archive/sigma3-157-target-separator.md`.

A seven-state DFA for L, in a,b,c,d order, starts at 0 and accepts {0,2,3,4,5}:

    0: 0 0 6 1
    1: 1 2 0 6
    2: 5 6 3 4
    3: 3 6 3 4
    4: 5 6 3 4
    5: 5 5 5 5
    6: 6 6 6 6

The direct product of input transformations and DFA states has 175 reachable states. Fiber 87 reaches exactly {0,5}; fiber 91 reaches {6}. The DFA transition monoid has 71 elements; its synchronized product with M157 has 434 elements.

The least stable relational hull on **M157 itself**, initialized with singletons, has 613 pairs. By the independent stable⇒complete forest argument, it is an upper bound. The first expansion graph has 549 sound pairs. Every one of the 64 surplus stable-hull pairs is excluded by a two-sided quotient of this same L. The report gives explicit contexts (a,b)∈M² for each pair (s,t), such that all words of image asb belong to L and all words of image atb avoid L. Representatives of a,b turn this into a Σ₃ separator of s from t.

The standalone verifier reconstructs M directly from the four partial transformations; it does not read a stored Σ₃ graph, reference saturation result, or temporary dataset. It verifies 617 positive base derivation nodes, 118,336 upper products and 70 upper powers, certifying 2061 Σ₂ base pairs and 344 maximal ratings. It then reconstructs E₁=677, graph 549, the stable upper 613, and all 64 separating contexts. The report's nested `matches_expected:false` only means no external expected oracle output was supplied to that positive-checker call; it is not a failed verification. The enclosing result is `verified:true`.

Reproduce from the repository:

    python experiments/verify_sigma3_target_separator157.py proof-search/_archive/sigma3-157-target-base-positive.json.gz

Artifacts: `experiments/verify_sigma3_target_separator157.py`, `proof-search/_archive/sigma3-157-target-base-positive.json.gz`, `proof-search/_archive/sigma3-157-target-verification.json`, `proof-search/_archive/sigma3-157-target-separator.md`.

There is also a general conceptual refinement construction. Given an actual separator L∈Pol(V), let η recognize it in its ordered syntactic monoid Q, and let N be the image of (α,η), or of (β,α,η) if another presentation β must be retained. With projections π to M and ν to Q, set

    R(z)={π(z'):ν(z)≤ν(z')}.

These ratings contain π(z), are multiplicative, avoid the forbidden pair, and are V-stable at idempotents by the polynomial inequality in syntactic order. The construction also works over a fixed expansion alphabet after choosing original-word representatives and pulling L back. It proves that suitable refined stable recognition exists **once a separator is available**. Deriving that finite ordered refinement from ordinary stopping, without assuming the desired separator, is the open direction.

## 8. Structured gate constructions and their outcomes

### 8.1 Construction preserving an old expansion history

Let an old monoid act by partial maps on n states. Duplicate this action on two copies and add three fresh states fixed by every old generator. Every old element then has rank at least three, including its old zero. Add rank-two gates S,T. Words containing gates have rank at most two, so the embedded old monoid N and the new ideal I=M\N are disjoint, and the old fibers consist exactly of words over the old subalphabet B.

Alphabet avoidance is BΣ₁. Consequently old Π₂-pairs are preserved exactly, and an old element cannot have a partner in the new ideal. The same guard inducts through the expansions: the entire old history embeds unchanged, old-branch ratings stay old, and ideal-branch ratings stay in the ideal. Nonidempotent diagonal gates persist. Each old rating F therefore produces the actual new rating SFT at the same stage.

Choose two edge predicates A,B on old transformations such that no old transformation satisfies both. Let S select their source positions in separate copies, and let T send the selected target positions to opposite fresh states. Then every SgT has rank at most one. Every gated word either exposes such a factor, does so after squaring, or squares to the empty map; the enlarged input is aperiodic. Two copies prevent unwanted diagonal entries in SFT. Opposite-edge predicates work because an aperiodic old transformation cannot contain a two-cycle; more general mutually exclusive edges are also useful.

This creates periodic **ratings** without periodicity of the **input**. It was designed to turn known failures of internal self-pairs into delayed cyclic unions. The first examples are now resolved as pair-complete, but their rating behavior remains informative.

### 8.2 M378: actual first-round periodicity, repaired in the next round

Use the two-copy M157 action with fresh states 20,21,22, and gates

    S:20→9,21→18;       T:8→21,19→20,

undefined elsewhere. The input has 378 elements, stabilization index three, and all 142,884 products were checked directly from transformations. Its exact base Σ₂ relation has 7498 pairs and 1199 maximal pointed ratings; independent verification checked 1952 positive proof nodes and 1,437,601 upper products.

The first expansion has 2905 elements, eight generators, and graph size 1639. It contains

    x=(22,{22,54,151}),
    x²=(22,{22,313,315}),
    x³=x≠x².

The union {22,54,151,313,315} is not dominated in E2905. Hence actual diagonal-start expansions can be periodic. However the common-internal-witness cyclic-union lemma supplies ordinary Π₂ premises at x² with middle images 54 and 151. Adding them generates a sound lower E4102 with nine generators, 441 maximal ratings, and the same graph 1639.

Independent local Π₂ upper bounds check all ordinary updates from E2905 against E4102, visiting 5,449,745 E×DFA states. A strong upper check on E4102 visits 223,914 states and succeeds. Thus its downset is the exact next downset, and the following round stops at that downset.

An earlier 90-second projected oracle was incomplete: it had 23,460 projected pairs, 48,191 maxima, 104,381 additions, and 13,932 content states. Its unchanged lower next expansion was **not a stop proof**. Ninety-two missing strong joint ratings and zero missing individual strong pairs were only diagnostics.

The independent reference Σ₃ upper check has now completed successfully, superseding the pending status in both old handoffs. It certifies exactly 1639 pairs, with 1167 S-ratings and 1378 U-ratings; the positive DAG has 23,826 nodes. The upper checker verifies 307,272 idempotent subsets, 185 nested power checks, 201,601 S-products, and 1,098,304 U-products, plus letter products. The completed upper check took about 555 seconds. This is a definitive negative for pair incompleteness.

Artifacts:

- `proof-search/_archive/sigma3-periodic-actual-gate-input.pkl` and `proof-search/_archive/sigma3-periodic-actual-first-expansion.pkl`.
- `proof-search/_archive/sigma3-periodic-actual-verification.json`.
- `proof-search/_archive/sigma3-periodic378-base-{input.txt,projection.txt,positive.json,upper.txt}.gz` and base verification reports.
- `proof-search/_archive/sigma3-378-{ordinary,strong}-upper-verification.json`.
- `proof-search/_archive/sigma3-378-upper-verification.json` — now completed.
- `proof-search/_archive/research-cache/378-gate/sigma3-complete-positive.{json,pkl}`.

An attempted shortcut requiring tightness only on the new ideal fails here: there is an escaping tuple (e,u,r,v,target)=(288,181,145,288,226). The ideal has 221 elements. Do not apply the successful 1088/1140 guarded certificate blindly to M378.

### 8.3 M1088: later periodicity over M347, but a complete first graph

Duplicate the old twelve-state M347 action and add fresh 24,25,26:

    S:24→2,25→13;       T:1→25,14→24.

The input has 1088 elements and is aperiodic. Old E1611[444] has root 28 and rating {28,151,160,225,250,263,305}. Its gated image is

    H=(15,{15,435,437}),       H²=(15,{15,845,848}),       H³=H.

The exact base has 101,852 Σ₂-pairs and 6475 maximal pointed ratings. Its independent certification is **now complete**: 10,769 positive nodes, 41,925,625 upper products, 786 omega checks, and 1,183,744 projection-product checks; the relation matches the saved first-stage input.

The first expansion has 6152 elements, nine generators, and graph 4696. Neither targeted H nor H² occurs there. Generating from the first-round generators and the embedded exact old E1611 generators yields a sound lower bound for round two: 11,842 elements, eleven generators, 1152 maximal ratings, still graph 4696. It contains H and H² but does not dominate their union. This is not a full exact second-stage calculation or a stopping certificate.

Nevertheless the guarded-ideal certificate in Section 10 proves that **the first graph already contains every Σ₃-pair**. All 27 new idempotents pass 459,669 distinct sandwich checks, and the old graph is the exact 1131-pair graph of M347. Thus no later graph can add a genuine missing pair, although joint ratings can continue changing. Its full reference saturation was deliberately stopped once this cheaper certificate was available.

Files: `proof-search/_archive/sigma3-later-periodic-cycle12-{input,first,second-lower}.pkl`; `proof-search/_archive/sigma3-1088-base-verification.json`; `proof-search/_archive/research-cache/1088-gate/guarded-ideal-verification.json`. Raw base files remain `/tmp/dotdepth-proof-cycle1088.{in,projection,jsonl}` and `/tmp/dotdepth-proof-cycle1088-positive.json`.

### 8.4 M1140: gating the exact self-pair failure, also pair-complete

Use predicates A:2→2 and B:0→2 on old M347. No old element satisfies both; B is realized only by element 160, and A includes 151. No first-round old rating at any root meets both predicates. Six second-round ratings do, all rooted at 28, including q98=(28,{28,151,160}). The gates are

    S:24→2,25→12;       T:2→25,14→24.

The gated bad rating is

    H=(15,{15,42,506}),       H²=(15,{15,731,732}),       H³=H.

The aperiodic input has 1140 elements. The exact base has 107,772 Σ₂-pairs and 8130 maximal ratings; independent certification passed 13,411 positive nodes and 66,096,900 upper products. The first expansion has 6240 elements, nine generators, 1522 maximal ratings, and graph 4764.

Again every one of the 27 ideal idempotents passes the guarded tightness test, here with 608,145 distinct sandwich checks. Together with the exact old M347 graph this certifies that 4764 is the complete Σ₃ pair graph. No exact next-source oracle is needed to rule out pair incompleteness.

The V5 reference run ended with `complete:true` but `subset_exhaustive:false`, with S=7508 and U=8253. That output alone is **not** an upper certificate. The independent guarded-ideal result supersedes it.

Files: `proof-search/_archive/sigma3-later-periodic-badq98-input.pkl`; `proof-search/_archive/research-cache/1140-gate/input.pkl`, `first.pkl`, base files and `guarded-ideal-verification.json`; `proof-search/_archive/sigma3-1140-base-verification.json`.

### 8.5 Why the late-periodicity idea was reasonable, and what it did not prove

M347 acquires joint two-cycle edge patterns at round two that no first-round rating realizes at any root. Examples of underlying state pairs are (1,2), (7,8), (3,5), (0,2), (4,5), (6,8), (10,11), (9,11). All sixteen newly relevant ratings have root zero 28 and fail self-pairs. Thus the first-round common-internal-witness repair theorem did not automatically apply to these gates.

The later gates successfully expose new cyclic joint ratings. Their failure as pair counterexamples is now certified, not merely a lack of a witness during a timeout. Any continuation should either find a genuinely new mechanism or explicitly explain why a new coupling escapes the guarded/quotient/joint filters. Repeating the same independent guarded ideal construction is unlikely to advance the pair question.

## 9. New direct Σ₃ separators for M347

During preparation of this handoff, the replacement proof agent completed a second independent finite proof. It resolves M347's graph without a reference Σ₃ saturation theorem, even though its later expansion has substantial self-pair failures.

Write a state of the twelve-state action as 3h+i, with h∈{0,1,2,3} and i∈{0,1,2}. Layers h=0,1 are lower, h=2,3 upper; the row is h modulo two. Along a surviving path, generators e,f set the half to upper/lower and preserve the row. In the lower half c,d set row 1/0; in the upper half they do nothing. These operations define a total four-state layer tracker even on words whose transformation path dies.

For each starting layer h, call an upper-half a a **lift**, and a lower-half row-1 b a **drop**. Let L_h accept words with no lift, or a drop before the first lift. A six-state total DFA tracks the layer until the first lift/drop, then enters a rejecting/accepting sink; transient states accept.

Each L_h is Σ₃ on all words. Half predicates at a marked position have both Σ₂ and Π₂ descriptions via the last e/f switch. Existence of an upper a or lower d in an interval is Σ₂, so absence is Π₂. For the drop branch, guess a lower b, and, when needed, a preceding lower c establishing row 1; exclude intervening lower d and any preceding lift. The remaining conditions are Π₂ after the existential guesses.

Every surviving path from local 0 or 1 to 2 needs a lift, and could not have survived a preceding drop, since drops are defined only at 2. Such words are rejected. Conversely, a path starting at 2 which survives a lift must first have dropped; otherwise it stays at 2 or dies, and the lift is undefined there. Thus L_h contains the required singleton-idempotent source fiber and avoids its defect target fibers.

The eight direct defects of the first graph are:

| Starting layer h | Source e | Targets |
|---|---:|---|
| 0 | 151 | 160, 225 |
| 1 | 315 | 218, 319 |
| 2 | 195 | 36, 240 |
| 3 | 331 | 233, 329 |

The primitive-defect reduction and these separators prove completeness of the first 1131-pair graph. The standalone finite verifier reconstructed the six-generator action, verified 3975 positive base nodes, 4,376,464 lower-level upper products, 266 upper powers, and 10,339 Σ₂ base pairs. It reconstructed E₁=1355 and all eight defects. The four direct DFA product checks reached 640, 658, 536, and 612 states.

Reproduce with:

    python experiments/verify_sigma3_target_separator347.py proof-search/_archive/sigma3-347-target-base-positive.json.gz

Files: `proof-search/_archive/sigma3-347-target-separators.md`, `proof-search/_archive/sigma3-347-target-base-positive.json.gz`, `proof-search/_archive/sigma3-347-target-verification.json`, and `experiments/verify_sigma3_target_separator347.py`. The finite checks have passed; the new general primitive-defect proof has the audit status stated in Section 4.10.

Old-fiber separators extend across rank-guarded gates by imposing avoidance of gate letters. The additional binding check has now passed: exact full enumeration of the primitive defects on both M1088 and M1140 gives precisely the images of these eight old pairs, with their separator layers recorded. Reports are `proof-search/_archive/research-cache/{1088,1140}-gate/old-separator-defects-verification.json`; verifier: `experiments/verify_sigma3_guarded_defects347.py`. Thus both gated conclusions now have the direct-separator/forest route as well as the earlier reference-saturation route. The reports hash-bind the guarded certificates and the old separator report.

## 10. Finite upper certificates, tightness, and the new joint filter

### 10.1 Tightness is sufficient, not necessary

For a graph R, let R(e)={t:(e,t)∈R}. The relevant tightness condition is

    R(e) r R(e)⊆R(e) whenever e²=e and (e,r) is a Π₂-pair of M.

Together with diagonal inclusion and multiplicativity, this is a cheap upper certificate by stable⇒complete. If R is sound, it proves equality with the Σ₃ relation. It does not have to hold for a complete graph: M157's exact graph is nontight. An explicit escaping tuple is (e,u,r,v,target)=(66,42,142,70,77). Nontightness therefore does not answer the user's question and is not a reason to call an input a counterexample.

### 10.2 Guarded-ideal certificate

Suppose N=α(B*) is an embedded old monoid, α⁻¹(N)=B*, and I=M\N is an ideal. Let R be sound, reflexive, multiplicative, exact on the old branch, and tight at every idempotent of I. Then R contains every Σ₃-pair. This is the certificate used for M1088/M1140.

The saved proof `proof-search/_archive/sigma3-guarded-ideal-certificate.md` uses pointed PBPol(AT) saturation as a reference completeness theorem. Its simultaneous invariant bounds S-ratings at s by R(s), and each inner rating at e of a U-point by R(e). Projecting an inner family to its roots yields a base Pol(AT) rating, hence the requisite Σ₂ premise (r,e). If the content uses a gate, e lies in I and tightness handles the PBPol sandwich. If it uses only old letters, the derivation is wholly in the old branch and its sound conclusion lies in the exact old graph. Products and nested rules preserve the invariant.

`experiments/verify_sigma3_guarded_ideal.py` checks literal transformations, table products, aperiodicity, the old embedding and generators, the rank/alphabet guard, graph reconstruction from first diagonal updates, the old graph restriction, and all required sandwiches. Separate positive and upper base certificates must also pass; they now have for both inputs. Hashes bind the tables, projections, base oracle output, and old upper certificate.

A proof using the primitive-defect reduction and direct old separators can eliminate the Σ₃ saturation theorem from this argument: every potential direct defect must be old, and those pairs are separated. Do not confuse this additional mathematical proof with the older reference-based finite certificate.

### 10.3 Quotient filtering

Any independently proved upper relation Z can filter potential tightness conclusions. Only candidates in R(e)rR(e)∩Z(e) can be genuine target pairs. Quotient maps to already solved monoids provide useful Z; so does the intersection of Σ₂ and reversed Σ₂ upper relations. An escaping unfiltered product need not survive these filters.

The first four nontight correlated M138×M157 inputs each had 24 unfiltered escaping pairs, none surviving the combination of symmetric Σ₂ and the pullback of exact M157 Σ₃ pairs. This observation motivated the stronger joint-base filter below. The latter now supplies independently checked certificates for all five inputs, so their status no longer depends on that preliminary empirical quotient screen.

### 10.4 Joint base-imprint upper filter

The new filter uses full base pointed ratings, not merely the base pair relation. Let R be a sound reflexive multiplicative graph. For every maximal pointed Pol(AT) rating (r,b,Q), and every idempotent e∈Q, start with

    K=Q∩R(e),

and repeatedly replace K by K∩KK until it stabilizes. If

    K r K⊆R(e)

in every case, R is the complete Σ₃ graph. The left side may also be intersected with an independently established upper relation. A failure of this test is only inconclusive; it is not automatically a genuine pair.

The saved proof uses the reference PBPol(AT) theorem. For an inner U-family H, the union J(H) of all inner roots and members is contained in a single base Pol(AT) rating Q at the outer root and content. Products preserve this. For a nested idempotent family, J(H)⊆J(H)², so taking an idempotent power of a base majorant retains it; the middle family has the same letter content and is covered by the alphabetic base operation. In a PBPol conclusion, an idempotent F is contained in both Q and R(e). Since F=FF, it survives all iterations K←K∩KK. Thus FrF⊆KrK⊆R(e). This establishes an upper invariant without pretending that the whole row R(e) is jointly sound.

Files: `proof-search/_archive/sigma3-joint-base-filter.md`, `experiments/verify_sigma3_joint_base.py`. The verifier checks exact base positive and upper certificates, literal transformations, first graph reconstruction, and all joint tests. This is an efficient finite certificate, not a proof of the modified algorithm's completeness for every input.

Cross-checks: the exact-but-nontight graph 549 of M157 has zero joint defects. The first graph 699 of M211 has eight joint defects, all genuine missing first-round Σ₃-pairs; its final graph 731 has zero. Reports are `proof-search/_archive/research-cache/fast-sigma3-validation/{157,211}-joint-diagnostic.json`. These are useful calibration examples.

### 10.5 Latest proof proposal: independent finite profiles justify the joint filter

At the integration cutoff, the proof agent saved `proof-search/_archive/sigma3-joint-base-forest-proof.md`. It gives a new route to the sufficient joint-base criterion **without upper-level saturation completeness**. The earlier reference-based proof and finite certificates remain valid independently. This new general proof has been read by root, but has not had a separate full audit; treat it as the latest proof proposal, not as the solution to general algorithm completeness.

Start from the independent finite Σ₂ covers for the base fibers (r,B). Choose one finite morphism η recognizing all cover languages and the alphabet. Its fibers are BΣ₂: syntactic fibers are Boolean combinations of finitely many two-sided quotients of the recognized Σ₂ languages. Therefore u≤Σ₃ v implies η(u)=η(v). For p∈η(A*), put P_p=α(η⁻¹(p)). Whenever r∈P_p, recognition of a cover piece containing a representative of (r,p) forces the whole profile image P_p into one listed base rating Q rooted at (r,B).

Run a bounded-height Simon forest on β=(α,η). Bounded arity is handled by factor transfer and multiplication. At an unbounded-arity idempotent node, retain the first and last L=2^|M| children separately and collect a nonempty middle. All factors have the same β-image (e,p), with e and p idempotent. Transfer the factorization to the target. By induction the outside target images lie in C=G(e)∩P_p, and the middle image r lies in P_p. Both G(e) and P_p are subsemigroups, so C is a subsemigroup.

Choose the cover majorant Q at (r,B). Then C⊆K₀=G(e)∩Q, and inductively C^(2^j)⊆K_j for K_j+1=K_j∩K_j²: powers of the subsemigroup C descend. The K sequence stabilizes after at most |M| strict removals, so both long outside products lie in K∞. The joint test handles their sandwich around r. If the test permits independently separated exceptions, a genuine source/target comparison cannot yield such an exception.

A refined version uses an arbitrary finite BΣ₂ profile directly and checks C^|M| r C^|M| at each idempotent (e,p), bypassing coarse base majorants. Larger profiles can strengthen the exclusions. The unknown step is still whether suitable profiles always exist for a graph produced by the modified algorithm at ordinary stopping.

The proof agent additionally reports zero filtered joint escapes for M378 in 1767 tests, using the Σ₂∩Π₂ pair upper, and zero for M157 in 758 tests. Binding the M378 diagnostic to its exact certified base was being prepared at cutoff; its established exactness already follows from the completed reference upper. M347 retains its eight exceptions even with the joint test, and uses the explicit separators of Section 9. Thus passing the bare joint criterion is not a necessary consequence of pair completeness.

## 11. Case catalog: completed negatives and outstanding checks

Here “negative” means negative for the search for incompleteness, not an unsuccessful or unverified computation. “Exact graph” can be certified before an exact final rating family is known.

| Input size | Exact/candidate pair count | Expansion information | Current evidentiary status |
|---:|---:|---|---|
| 157 | 549 | E677; stop; nontight | Exact reference certificates and independent stable-hull/direct-separator proof. |
| 211 | 731 | E763→955; graph 699→731 | Genuine iteration adds 32 pairs; final graph tight and exact. |
| 291 | 1387 | E1595→1787; graph 1259→1387 | Exact ordinary oracle repaired a false partial plateau; 306 maxima at both stages, different sets. |
| 347 | 1131 | E1355→1611→1611 | Exact; all 256 new elements fail self-pairs; now also direct-separator proof. |
| 378 | 1639 | E2905→downset represented by E4102 | Actual periodic E; ordinary/strong stop certificates and reference upper complete. |
| 394 | 1314 | E1474→1666; graph 1282→1314 | Exact, nontight; component/subalphabet and independent reference checks. |
| 396 | 1308 | E1468→1660; graph 1276→1308 | Earlier exact quotient-upper result; retain older provenance if revisiting. |
| 432 | 1346 | E1552 at stop | Exact, nontight; independent reference upper. |
| 529 | 1697 | E1941→sound lower E2153 | Certified downset/stop chain and independent reference upper. |
| 572 | 2092 | E2628→sound lower E2980 | Certified downset/stop chain and independent reference upper. |
| 619 | 2027 | E2259→sound lower E2547 | Certified downset/stop chain and independent reference upper. |
| 628 | 2104 | Certified algorithm stop chain | Complete/exhaustive reference candidate, positive DAG checked; independent reference upper pending. |
| 661 | 2945 | E4517; partial lowers E5061/E5241 | Local upper certifies stop; independent reference upper complete. |
| 677, used as input | 4501 | Already in E6297 | Independent reference upper complete. Distinguish from E677 over M157. |
| 684 | 2016 | Certified algorithm stop chain | Complete/exhaustive reference candidate, positive DAG checked; independent reference upper pending. |
| 686 | 4418 | Sound partial next E9234 | Graph tight against exact base relation, hence exact; actual full halt not computed. |
| 1088 | 4696 | E6152; later lower E11842 | Exact first graph by guarded certificate and verified base. |
| 1140 | 4764 | E6240 | Exact first graph by guarded certificate and verified base. |

For 529/572/619/628/684, `proof-search/_archive/sigma3-{n}-stop-verification.json` binds the base positive/upper, actual source presentation, positive lower premises, target generation, local ordinary upper, and local strong upper. It certifies algorithm behavior without completing the huge source pair oracle. Exact reference upper reports are `proof-search/_archive/sigma3-{n}-upper-verification.json` where completed.

For 628 and 684, completed reference results are in `proof-search/_archive/research-cache/fast-sigma3-targets/`:

- `{n}-primitive-resume.json` and `{n}-primitive-resume-log.txt` — complete/exhaustive raw V5 outputs.
- `{n}-complete-positive.json` and `.pkl` — independently checked combined proofs, 89,651 and 105,234 nodes respectively.
- S/U sizes are 2950/5913 for 628 and 2783/5171 for 684.
- `{n}.pkl`, `.in`, `.allowed`, `.seeds` provide the input and search setup.

**Do not rerun these searches.** The remaining task is an independent upper check on the completed pickle. Older `{n}-result.json` and `{n}-resume1.json` were timed out and are superseded.

M661 came from M394 with return edges a:2→12 and b:12→2. E4517 has ten generators, 935 maxima, and graph 2945. Partial next stages initially preserved those maxima without proving stop. A length-four local Π₂ upper certificate eventually checked all 636 full-idempotent updates with 282,436 E×DFA states. See `proof-search/_archive/research-cache/661-return/`, `proof-search/_archive/sigma3-661-local-stop-verification.json`, and the reference upper report. This case is resolved.

### 11.1 Correlated products and the current search family

`experiments/sigma3_correlated138_157.py` tried all 24 permutations of the four generator labels in correlated M138×M157 products, with a size cap of 2000. Five fit; the other nineteen exceeded the cap. No periodic first elements or projected offdiagonal H were found in that screen.

All five are **now independently certified pair-complete** by the joint-base filter:

| Permutation | Input size | Base Σ₂ pairs | First E | Exact Σ₃ pairs |
|---|---:|---:|---:|---:|
| 0123 | 429 | 9013 | 1433 | 1333 |
| 0132 | 1007 | 10147 | 2059 | 1931 |
| 0213 | 1330 | 8136 | 1934 | 1806 |
| 0321 | 1069 | 6364 | 1673 | 1545 |
| 1032 | 1486 | 21230 | 2446 | 2318 |

The first was already tight; the other four were nontight. Reports are under `proof-search/_archive/research-cache/correlated138-157/case-*/joint-base-verification.json`, specifically cases 00-429, 01-1007, 02-1330, 05-1069, and 07-1486. These replace the old handoffs' “unresolved” designation.

A new campaign adds bidirectional return bridges to the 429-element correlated action to evade the simple old quotient filters. Trial 48 produced an aperiodic M538 using edits letter 3:0→15 and letter 2:15→0. It too has already been resolved: exact base 23,084 pairs, E₁=2132 with six generators, exact first graph 2007; all 7099 joint tests passed along with independent base and literal-table checks. Its reference search was stopped. Candidate file: `proof-search/_archive/research-cache/correlated138-157-return429/candidate-00048-538.pkl`; certificate directory: `proof-search/_archive/research-cache/correlated138-157-return429/trial48-538/`.

An older M9-correlated family in `/tmp/dotdepth-root-correlated-products` had 49 candidates. The old counteragent screened 23 based on M157; all first expansions had size |M|+520 and aperiodicity index three, with no projected H={13,65,103}. This screen used older saved base data heuristically and is not a final independent proof for all 49 inputs. Log: `proof-search/_archive/research-cache/correlated-periodicity-screen.jsonl`.

## 12. Computational tools, certificate contracts, and reproducibility

### 12.1 Data conventions and core Python modules

Ratings are Python integer bitmasks; bit t represents member t. Original monoid identity has index 0. Partial transformations use −1 for undefined and compose left to right: compose(x,y)[i]=y[x[i]] when defined. Saved numeric indices are only meaningful with the matching enumeration; bind tables or reconstruct the specified original generators before using them.

`experiments/full_expansion_fast_search.py` supplies `monoid(generators,limit)` and `write_input`. The returned `omega` array stores idempotent **element indices**, not numerical exponents. This has been an easy source of mistaken reasoning.

`experiments/full_expansion_sigma1.py` supplies `Expansion(table)`, with `product(F,G)`, `multiply((s,F),(t,G))`, `generate(generators)`, `maximal`, and `graph`. Product closure of individual first-update graph pairs equals the graph of the generated pointed ratings; this is used by fast first-graph filters. It does not reconstruct the joint rating family.

`experiments/full_expansion_sigma3.py` contains multiplication-table/streaming writers, full and projected oracle drivers, and the all-element/full-idempotent runner. Avoid materializing enormous n² Python tables when the streaming representation suffices.

Useful saved data often include `input`, `elements`, `generators`, `transitions`, `pairs`, `base_rows`, and `base_events`; later local certificates may have a `source_oracle` entry and target elements. Inspect keys rather than assuming every pickle has one schema. The projected reader returns `array('I')` rows while some pickles store lists; normalize before equality comparisons.

### 12.2 Exact projected Σ₂ oracle for expansion premises

Only projected Π₂ partner images are needed. Instead of storing all E×E pairs, compute pointed Pol(AT) imprints with source/rating information linked by π:E→M, then reverse orientation. Finite unions of fibers are separable exactly when the corresponding finitely many individual fibers can be separated; this justifies the projected computation.

Source: `experiments/sigma2_projected_oracle.cpp`. Durable binary: `proof-search/_archive/research-cache/bin/sigma2-projected`. Its command form is

    sigma2-projected TABLE PROJECTION [POINT_CAP [POSITIVE_JSON [SECONDS]]]

TABLE stores n,k, generator indices, then the n×n multiplication table. PROJECTION stores m, n first-coordinate images, then the m×m root table. Standard output contains JSON statistics and final projected pairs/maximal pointed ratings; progress goes to stderr. A capped run is a positive lower bound only. Modern runs set `complete:false` and exit 3 when unfinished; some older successful outputs omit a `complete` field. In that case independent positive and upper certificates, not a guessed flag, establish exactness.

Independent checkers:

- `experiments/verify_projected_sigma2_positive.py TABLE PROJECTION POSITIVE_JSON --expected ORACLE_JSONL` checks every derivation node and optionally the claimed final family.
- `experiments/verify_projected_sigma2_upper.cpp`, binary `proof-search/_archive/research-cache/bin/verify-projected-upper`, takes TABLE PROJECTION UPPER_TEXT.
- UPPER_TEXT begins with a count, then rows `root content number_of_members members...`.
- The upper checker verifies trivial content states, every product, alphabetic omega operations, and hidden idempotent subsets through powers of maximal ratings.
- `experiments/sigma2_pair_certificate.cpp` and `verify_sigma2_pair_certificate.py` are useful for short targeted positive pair certificates.

The shared fast core now uses a bounded direct-mapped PairCache. Earlier unordered-map versions produced nondeterministic failures, even in diagnostic builds. Use the current binaries and independent certificates; do not treat an unverified legacy run as definitive.

### 12.3 Local Π₂ upper bounds for stopping

Often a full source-expansion oracle is unnecessary. A Π₂ language containing the entire fiber of x bounds P_E(x) by its projected image. Local factor languages constrain allowed prefixes/suffixes of length k−1 and allowed contiguous factors of length k; short words are handled explicitly. Boundary and length conditions are Δ₂, and forbidden fixed factors are Π₂. Thus the resulting language is Π₂.

Producer: `experiments/sigma3_local_factor_upper.py`, with

    refine(data, generator_indices, upper=None, lengths=(2,3), strong=False)

Independent verifier: `experiments/verify_sigma3_local_factor_stop.py`, with

    verify(data, check_first=True, target_bound=False)

The producer uses reverse Cayley reachability to propose languages; the verifier independently runs each explicit DFA against the actual source E, checks that the whole source fiber is accepted, computes its projected image, and checks domination of every required update. The `strong` mode checks power-before-pair conclusions for all source elements. Length four was enough for several hard cases where simple BΣ₁ counts or subword profiles failed.

`experiments/verify_sigma3_local_stop_chain.py` binds the entire chain: exact base positive/upper, actual source coordinates/Cayley data or full tables, lower positive premises, target generation, all ordinary upper updates, and strong closure of the target downset. This certifies the exact next downset and a subsequent stop without claiming an exact enormous P_E table. Formal note: `proof-search/_archive/sigma3-local-factor-stopping.tex`. `experiments/sigma3_profile_upper.py` provides weaker profile bounds useful for cheap first passes.

### 12.4 Reference Σ₃ saturation and what its output means

The reference calculation is pointed PBPol(AT) saturation, corresponding to Thomas Place, *Separating regular languages with two quantifier alternations*, Theorem 7.11. The source used in the research is `https://lmcs.episciences.org/4978/pdf`. This is a different author's work, not the prohibited arXiv manuscript. It uses two coupled families: S-points carry a root, exact content, and an M-rating; U-points carry a root, content, and an inner family of pointed ratings. Products, nested U operations, and PBPol idempotent sandwiches generate the relation.

Positive derivations can be checked rule by rule independently of the search. A closed finite upper family bounds all results of the reference theorem. When drawing a conclusion from reference completeness, say so; checking a finite certificate does not transform that theorem into an independent proof of the modified algorithm.

Source: `experiments/sigma3_saturation_fast.cpp`. Use binary `proof-search/_archive/research-cache/bin/sigma3-fast-v5`:

    sigma3-fast-v5 INPUT_TABLE S_SEEDS ALLOWED_PAIRS SECONDS SUBSET_CAP OUTPUT_JSON [U_SEEDS]

S seed format: count, then `s content member_count members...`. U seed format: count, then `r content inner_count`, with each inner entry `t member_count members...`. Content is a bitmask over the original alphabet. The allowed relation is the graph being tested. A discovered pair outside it is a candidate to inspect, not automatically a failure at the algorithm's final stop.

Exit statuses:

| Exit | Meaning |
|---:|---|
| 0 | Search completed; still inspect `subset_exhaustive` before treating it as an upper candidate. |
| 4 | Found a pair outside the allowed graph; verify its positive derivation. |
| 3 | Timeout, capacity, or incomplete subset coverage; only checked positive conclusions are usable. |
| 2 | Error. |

Both `complete:true` and `subset_exhaustive:true` are needed for the search's claimed complete upper candidate. An independent upper checker can separately certify any supplied candidate family, regardless of search flags, if all required rules pass. A Found from a partial run is useful after positive verification.

V2 introduced grouped canonicalization/root inclusion and reduced products. V3 removed repeated worklist operations. V4 closes on primitive generators, including historical inactive primitives from nested/PBPol rules. V5 tests candidate subset idempotence in scratch memory before interning it, avoiding a pool full of irrelevant nonidempotent subsets. The latter resolved M378's pool bottleneck without changing subset enumeration. Versions were compared on the exact M157/M394 families and independently checked. Current pools are roughly one million ratings and 500,000 proof points; caps are not negative results.

Subset cap 18 has been used. Do not silently drop idempotent powers of nonidempotent maximal inner families: an older Python solver had that bug and was fixed. An idempotent outer root with a nonidempotent maximal inner family still needs that family's idempotent power.

### 12.5 Preserve and splice completed proof work

`experiments/verify_sigma3_fast_output.py` converts raw C++ proofs into the independently checked Python representation:

    python -u experiments/verify_sigma3_fast_output.py INPUT_PICKLE RAW_JSON \
      --output REPORT_JSON [--prior CHECKED_PRIOR.pkl] \
      [--positive-only | --upper-only] [--generator-products]

`--positive-only` checks all positive rules and writes a standalone converted pickle beside the report. `--prior` splices imported seed keys into a previously checked proof DAG, including historical primitives no longer active; the combined proof is rechecked. Unresolved external seeds are not trusted. `--upper-only` is legitimate for an arbitrary candidate family because upper closure does not depend on seed provenance.

After a timeout/cap, verify the positive partial output, then export historical primitives:

    python experiments/export_sigma3_fast_checkpoint.py CHECKED.pkl PREFIX --primitives

Resume with PREFIX.S.txt and PREFIX.U.txt, and supply the checked pickle as `--prior` when verifying the resumed proof. Exporting all active points works but caused expensive redundant closure. Do not discard completed work or restart from scratch just because a raw run was interrupted.

`experiments/first_expansion_content_seeds.py` builds sound content-aware initial S-seeds from independent base proofs. A positive conclusion depending on external certified seeds still needs the seed derivations bound into its final certificate. `experiments/verify_sigma3_derivations.py` does not automatically trust a label saying `certified_seed`.

### 12.6 Independent reference upper checker

The Python API is

    from pathlib import Path
    from verify_sigma3_upper_bound import verify
    report = verify(table, generators, result,
        product_checker=Path('proof-search/_archive/research-cache/bin/verify-sigma3-upper-products'))

The result is commonly a converted complete-positive pickle, although the upper check does not need its positive proofs. `experiments/verify_sigma3_upper_bound.py` independently checks initialization, products, every required idempotent subset, and nested powers. Optional original-generator reduction checks letter products on both sides and nontrivial products.

The independent C++ product checker is in `experiments/verify_sigma3_upper_products.cpp` with Python interface `verify_sigma3_upper_products.py`. It shares no search code. It directly checks domination of uncanonicalized products, and hashes bind the exact serialized table/generators/family and executable. Python retains the non-product rules. It was validated on M157/M394 and deliberately malformed S/U certificates, and used successfully for M347/529/572/619/661/378.

The M378 Python PBPol subset enumeration was the recent bottleneck: many candidate subsets are checked even though only 307,272 idempotent ones survive. Do not confuse an empty progress log with a dead process. Caching by equal inner ratings or a separate independently justified subset checker could improve future runs, but no such optimization should be assumed implemented. Another proposed optimization factors points through nonmultiplication proof ancestors and closes only against certified primitives; that remains an idea, not a certified checker feature.

### 12.7 Minimal evidence required for a real counterexample

A credible incompleteness claim needs all of the following, with consistent tables, generators, and orientations:

1. A concrete finite aperiodic input monoid and surjective original morphism.
2. The exact modified algorithm, including all elements and the full-idempotent test.
3. An actual stopped downset, established by exact pair premises or independently sound upper/lower certificates for the iteration.
4. A pair absent from its graph, rather than only a jointly absent set.
5. A positive Σ₃ witness or independently verified derivation for that pair.

Conversely, a sound graph plus a genuine upper certificate already proves pair completeness, even if the full final rating family or stop time is not computed. This is how several large candidates were resolved efficiently.

## 13. Current work, process snapshot, and restart order

### 13.1 Prefer the live inventory for changing process state

The counterexample agent now maintains

    proof-search/_archive/research-cache/astra-counterexample-live-status.json

as the authoritative supplement for its active sessions and newly completed cases. Read it before polling or resuming anything. It is intentionally linked here instead of repeatedly copying a process list that changes while this document is being written. The current campaigns continue in parallel with preparation of this handoff.

At the last inspected snapshot, the broad return429 screen was session 94382, with log `proof-search/_archive/research-cache/correlated138-157-return429.log`. M538 graph 2007 and trial-58 M771 graph 6171 had passed exact base/joint checks. Trial-71 M785 was undergoing its corresponding check. All twelve single bridge deletions of M347 passed independent joint-base certificates under `proof-search/_archive/research-cache/347-bridge-deletions/`.

A separate campaign modifies M347's transitions specifically to break the new lift/drop separators; log `proof-search/_archive/research-cache/347-separator-mutations.log`. Eighteen in-size aperiodic cases were screened. Fifteen had no joint defect and were being independently certified; three retained 8/12/12 joint defects. M367, obtained by changing a at state 11 to 10, had a complete/exhaustive reference candidate with graph 1359, S=2211, U=2427, and 51,938 checked positive nodes; its independent upper was running. M487 and M431 had active V5 searches. **These statements are a snapshot only: consult the live JSON for completed reports and current session IDs. No genuine omitted final pair was claimed.**

The proof agent had no active long computation at its last report. Its direct M157/M347 proofs and verifiers are durable. Examining M378's 32 primitive defects (24 old, eight new ideal defects) led to the finite-profile proof proposal in Section 10.5, which may avoid handcrafted additional separators. M378 is already exact by reference certificates; this work aims at a reusable independent profile method, not rediscovery of its exact pair count. Subsequent proof developments should be read in the agent's proof artifacts rather than inferred from this cutoff snapshot.

Root sessions 19789 (M378 independent upper) and 35404 (M1088 independent base certification) finished successfully and were polled to exit 0. They are **not running**. Their reports are incorporated above. Root has not launched the remaining M628/M684 upper checks. Earlier session IDs in the old handoffs are historical and must not be resumed merely because they are listed.

### 13.2 Immediate continuation for an incoming proof agent

Read Sections 2–4 and 6 first, then the new direct-separator notes. Preserve the separation between simultaneous soundness, internal self-pairs, full rating completeness, and pair completeness.

The concrete open implication is:

    ordinary Stop for an actual sound diagonal-start expansion
      ⇒ a Σ₃ separator for each pair absent from its graph.

The primitive-defect reduction narrows this to a finite set of idempotent sandwiches. A useful next theorem would show that each direct defect of a stopped graph has a bounded Σ₂ profile explaining a Σ₃ separator. The M157 two-layer separator and M347 lift/drop separators are positive examples. The monoid may need to be refined; a stable relational map on the fixed expansion is provably impossible in some cases.

Alternative live directions include exploiting strict J-descent of local stable majorants in a context-dependent forest, or a changed-middle simulation that handles mixed nested products. Neither has a complete induction. Any new approach should explicitly address the free-word/evaluation distinction and the alternation cost of substituting child languages.

Audit the general primitive-defect argument and its factor-transfer hypotheses before treating it as an independently settled theorem in a publication. The finite certificates and explicit separator formulas are already saved; an audit does not require rerunning their searches. Avoid using reference PBPol completeness to conceal the unresolved step in a claimed general proof.

### 13.3 Immediate continuation for an incoming counterexample agent

Continue the existing targeted mutations from their saved checkpoints and live inventory. Inputs that defeat the joint-base filter are more informative than nontight inputs alone. A first-graph missing pair may be repaired by later ordinary rounds, as M211/M291 show; compute or bound those rounds before asserting failure.

Use the direct separators to guide structural mutations: make a formerly separated primitive defect genuinely Σ₃-inseparable, while checking whether the expansion also gains a new premise that repairs it. Return bridges can destroy a separator, but can also create periodic input transformations or a complete first graph, so certify aperiodicity and the exact base relation.

For completed negative cases, reuse their verified upper relations as quotient filters. Do not rerun M378/1088/1140 or the five correlated-product reference searches. Finish the pending independent upper checks for 628/684 when resources permit; their large positive proof pickles are already complete.

### 13.4 Operational cautions learned during this work

- A plateau from a partial oracle is only a lower-bound plateau. M291 and M661 were concrete traps.
- Equal graph or maximal counts are not the stopping condition; compare actual downsets/maximal sets.
- Nontightness, self-pair failure, periodic expansion elements, and missing cyclic unions are useful diagnostics but individually insufficient.
- Do not assume a rating family is aperiodic because the input monoid is aperiodic.
- Keep original alphabet, expansion alphabet, recognizing monoid, and their morphisms explicit.
- Do not make a tool path from memory when an inventory is available. Root once tried the nonexistent `fast-sigma3-v2-log.txt`; the actual file was `fast-sigma3-resume1-log.txt`. It was a failed read-only status check, not a missing computation. Use `rg --files` and the saved manifest.
- The old `proof-search/_archive/research-restart-manifest-2026-12-01.json` and `proof-search/full-expansion-search-status.json` can lag current work. In particular the former still says M378 upper is pending; this document and its completed report supersede that field.
- Save proof provenance, tables, and positive checkpoints before long searches; a log line alone is not a durable certificate.

## 14. Compact entry-point index

| Need | First artifact to read or run |
|---|---|
| Exact modified algorithm and soundness | `proof-search/_archive/pdf/modified-expansion-sigma3.tex` |
| Strong rule, local majorants, first-round and cyclic-union lemmas | `proof-search/_archive/sigma3-power-before-pair-lemma.tex` |
| Independent lower-level cover argument | Section 4.2 here; full details in Section 4 of `proof-search/_archive/proof-handoff-side-2026-11-30.md` |
| Original formal counterexample | `proof-search/full-expansion-counterexample.tex` and its verification JSON |
| General self-pair failure | `proof-search/_archive/sigma3-347-invariant-data.pkl` and final-stage positive/upper reports |
| Fixed-E obstruction | `proof-search/_archive/sigma3-minimal-stability-obstruction.json` |
| Direct M157 completeness | `proof-search/_archive/sigma3-157-target-separator.md` and `verify_sigma3_target_separator157.py` |
| Direct M347 completeness | `proof-search/_archive/sigma3-347-target-separators.md` and `verify_sigma3_target_separator347.py` |
| Primitive-defect reduction | `proof-search/_archive/sigma3-primitive-defects.md` |
| Large gate exactness | `proof-search/_archive/sigma3-guarded-ideal-certificate.md`, base reports, guarded and old-separator-defect reports |
| New quick finite upper filter | `proof-search/_archive/sigma3-joint-base-filter.md`, `experiments/verify_sigma3_joint_base.py` |
| New independent proof proposal for that filter | `proof-search/_archive/sigma3-joint-base-forest-proof.md` |
| Current counterexample processes | `proof-search/_archive/research-cache/astra-counterexample-live-status.json` |
| Pending M628/M684 upper verification | `proof-search/_archive/research-cache/fast-sigma3-targets/{628,684}-complete-positive.pkl` |

The intended endpoint remains either an independent general completeness proof for the modified Π₂→Σ₃ algorithm or a fully certified genuine missing-pair counterexample. The accumulated negative examples and structural obstructions narrow the problem substantially, but neither endpoint has been reached.

# Polynomial closure: proof development and research archive

This archive collects the results of the proof-structure discussion and the subsequent search for a simpler finite relational-expansion proof. The goal was to recover the conceptual organization of the original `main.tex`: start from a monoid, enrich its information, reach stability, and deduce completeness. The key issue is preserving requirements that must hold at a **single common source word**, including when that word is itself the target of a lower comparison.

**How to read this archive.** The nine Markdown research files at the top level are their latest versions, listed below in order of first appearance in the chat. The `history/` directory contains ten recoverable superseded snapshots; these are historical records, not alternative current proofs. The first version of `minimal-graded-expansion.md` could not be recovered separately (its final version, which adds uniqueness, is included). The original five uploaded inputs are included under `sources/` for context and notation. References in the notes to the original input filenames refer to that directory; external references in the original files are preserved unchanged.

**Grades.** These are the cleanliness and structure grades already assigned in the discussion, with the flawed original `main.tex` stipulated to be 10/10 independently of its correctness. They are not confidence scores, and no new grades have been assigned. The complete revised proof is 7/10 overall; its structural argument is about 8/10 (the initial effective argument was graded 6.5/10). The second-level specialization was graded about 8/10, the fourth-level finite-target proof about 8/10 conditional on semantic completion, and the fifth-level finite-array proof about 7/10. No separate numerical grade was assigned to the other partial results or research notes.

## Files, in chronological order of first appearance

### 1. [polynomial-closure-proof-proposal.md](polynomial-closure-proof-proposal.md) — main proof (latest v6)

**Shown:** Bounded polynomial completion of witnessed expansions starting from the diagonal, with simultaneous supports and lower-theory-preserving source replacement (Theorem A). Its relative form supports an exact effective induction (Lemma 4 and Theorem B) for finite bases, the stated group bases, and their finite enrichments. The final revision uses a direct insertion graph to compute the next stage, and no separate required/permitted source or target systems are needed. The proof includes a concept audit.

**Missing / limitation:** The effective theorem does not recover the broader implication from an ordinary lower-pair oracle alone, nor the more general patterned matching extension of the supplied full proof. It still needs a uniform operation preserving further comparisons to constrained compact targets.

**Next:** Replace the uniform constrained-comparison induction by a finite stability theorem, if possible; otherwise retain this proof, with the effective lemma and its local common-source realization made explicit. **Grade: 7/10 overall; structural part about 8/10.** This is the current best complete proof within the stated scope and the principal dependency for the specialized semantic-stage computations.

### 2. [localized-simplification-search.md](localized-simplification-search.md) — research note (latest v2)

**Shown:** A short substitution proof of sound finite enrichment in the original variety setting, avoiding burst and lift. The stationary-maximal-record argument is disproved by a four-element monoid; retaining all old records yields a sound, computable saturation. A clopen cut-compatible replacement cannot reproduce the nontrivial compact stages in general. Later sections trace the genuine fourth-level returning queries and the finite-target simplification.

**Missing:** Completeness of the smaller saturation in `M × 2^M`; abstract lower pairs need not lift a comparison involving the particular source carrying the boundary record.

**Next:** Pursue the finite stability/realization theorem in files 5 and 7. **Dependency:** supplies the finite soundness argument and obstructions for the candidate proof; §9 points to file 4 rather than replacing it. The all-level grade remains **7/10**; no separate grade for this note.

### 3. [finite-expansion-second-level.md](finite-expansion-second-level.md) — complete special case (latest v1)

**Shown:** In pure order at Σ₂, a finite record saturation is exact. With lower class co-Σ₁, the pairs are computed by match/delete generators; cuts give a downward-subword path language and hence lift the necessary insertion to a finite lower pair. Also gives the obstruction to requiring exact support multiplication in every correct stable expansion.

**Missing:** This subword mechanism does not extend directly to higher levels, where nonempty compact cones can contain no finite words. It is not a test of the general nested-witness problem.

**Next:** No next step is needed for the proved Σ₂ statement. Treat it as a special case, not evidence for general simplicity. **Dependency:** uses the structural completion and cut results in file 1. **Grade: about 8/10** for the specialized presentation.

### 4. [sigma4-finite-target-proof.md](sigma4-finite-target-proof.md) — complete fourth-level finite evaluation

**Shown:** For the specified closed, cut-compatible finite-record targets, the entire Σ₂ lower cone is determined by the occupied finite table (with the fixed recognizer recording content and isolating literals). A relative content saturation computes the required decorated observations. At Σ₄, two finite comparison steps, with each returning call decreasing the outer stage, compute the actual semantic stages. The additional requirements remain at the same witness. Appendix C disproves the unrestricted analogous Σ₃ target-invariance theorem, even after an arbitrary fixed finite refinement of the recognizer.

**Missing:** The smaller finite saturation in `M × 2^M` is not proved complete; finite target data do not by themselves supply an all-level theorem.

**Next:** Seek an intrinsic refinement/expansion supporting lower-pair transport at Σ₄ and beyond. **Dependency:** retains relative semantic completion from file 1; its finite-target theorem is used in files 5 and 6. **Grade: about 8/10**, conditional on semantic completion.

### 5. [finite-expansion-continuation.md](finite-expansion-continuation.md) — algebraic candidate and source obstruction (latest v1)

**Shown:** Soundness of full-middle enrichment, compatibility of the finite saturation with quotients, flattening of nested tables, greatest absorbing extensions and a canonical blowup of regular records. The terminal table provides local stability at the enlarged idempotents. A finite product-flow construction supplies structural relational supports. The greatest-realization construction is characterized, but the parity example disproves its use as a source reconstruction on actual generated stages (including a query needed at Σ₄).

**Missing:** The old lower-pair stability condition for the finite expansion. **Correction:** the original tagged-singleton exact-transition-fiber candidate is false, as established in file 7; the current revision flags this. The quotient/flattening identities do not imply completeness.

**Next:** Use source-containing record inputs rather than singleton tagged inputs, as in file 7; prove stability for the revised construction or find a genuine counterexample. **Dependency:** the full-middle saturation and absorbing-extension lemmas are algebraic inputs to file 7. No standalone grade; records the general **7/10**, fourth-level **8/10**, and fifth-level **7/10** assessments.

### 6. [fifth-level-finite-observations.md](fifth-level-finite-observations.md) — complete fifth-level finite-array companion

**Shown:** A bounded array of simultaneous Σ₂ observations suffices for relative third-level closed generation; explicit bounds make the fifth-level computation finite, with no procedure-valued target input. The recursive stages preserve exactness. Two obstructions explain why unrestricted finite catalogues cannot simply be closed under decoration or determine actual Σ₃ cones.

**Missing:** No simplification of the all-level induction follows. The array retains nested comparisons and multiple completion levels.

**Next:** Use its finite-array lemma only where independently useful; do not make the arrays the conceptual center of the proof. **Dependency:** uses file 4's second-level target invariance and file 1's relative completion. **Grade: about 7/10**, as a specialized finite-data proof.

### 7. [fourth-level-expansion-test.md](fourth-level-expansion-test.md) — revised finite-expansion candidate

**Shown:** An actual fourth-level block-monoid counterexample (with a 31-element syntactic quotient) refutes the previous tagged-fiber extraction, although the complete table is obtained in one round and a simple stable expansion exists. Proves that requiring every record to contain its source loses no saturation information, round by round. The revised product flow takes these source-containing records themselves as inputs; pooling exact transition-fiber supports gives a finite relational expansion with a well-defined surjection, sound supports, and submultiplicative support multiplication. It recovers the entire correct stable expansion in the counterexample. The contextual-order repair is an alternative, kept in an appendix.

**Missing:** General lower-pair stability of the revised flow, even at Σ₄. Repairing a test example and proving the structural support theorem do not prove this condition.

**Next:** Establish the stability implication stated at the end of this README, or identify the information needed to replace this flow by a direct finite cover. **Dependency:** uses the algebraic saturation/blowup results of file 5. This is the central current candidate, not a completed general proof. No separate grade was assigned; the complete proof remains **7/10** and the fourth-level finite-target specialization **8/10**.

### 8. [minimal-graded-expansion.md](minimal-graded-expansion.md) — complete special-family expansion (latest v1)

**Shown:** For the graded matrix monoids `M_Q`, parametrized by a finite equality-ordered Σ₄ recognition monoid `Q`, the simultaneous table is explicit and is computed in one round. A direct stable expansion `N_Q` restores the grade lost on multiplication to zero. Stability follows through the ordinary grade morphism, and the minimum number of states is `2 + 5|Q|` (against `3 + 4|Q|` in the source). The minimum-size expansion is unique up to source- and support-preserving isomorphism. This identifies the necessary added information, rather than merely specifying an implementation.

**Missing:** A construction of the analogous invariant for arbitrary monoids or a theorem identifying how to recover it from the finite saturation.

**Next:** Seek a general counterpart of the grade projection; use this family to test claims of minimality or source-only stability. **Dependency/example:** illustrates the mathematical goal of file 7; no dependency on the product-flow construction is needed for its direct proof. No independent numerical grade was assigned (general proof still **7/10**).

### 9. [flow-boundary-obstructions.md](flow-boundary-obstructions.md) — supporting lemmas and negative tests

**Shown:** A Green-relation lemma for regular, blowup-fixed boundary records with an actual lifted lower pair; also a sufficient source-local case. An explicit idempotent transition can have nonidempotent support, and the nominal-record sandwich identity fails. The graded example shows that a pair in the original source monoid need not be compatible with a fixed boundary support.

**Missing:** The lifted comparison required by the regular-boundary lemma is not supplied by the general revised flow; arbitrary stability is unresolved. The counterexamples refute proof shortcuts, not the entire revised candidate.

**Next:** Prove the actual lifted comparison, with both boundary supports retained, or use a different finite invariant that yields stability directly. **Dependency/research companion:** uses files 5, 7 and 8 and is intended to constrain the proof of file 7, not to add machinery to file 1. No independent grade assigned.

## Original inputs (dependencies, not chat-generated outputs)

| File | Role |
|---|---|
| [main-fix.pdf](sources/main-fix.pdf) | Corrected manuscript initially reviewed; source of the semantic saturation theorem and the original compact-product organization. |
| [Rapport-burst-lift-stabilite.md](sources/Rapport-burst-lift-stabilite.md) | Original French research note on stability, separators against sound tables, and distance-automaton limitedness; the existence of a successful bounded observation was left open there. |
| [main.tex](sources/main.tex) | Original flawed manuscript, used for definitions, notation and the desired expansion/stability architecture. **10/10** stipulated cleanliness, not correctness. Its old stabilization claim must not be used. |
| [main-fix.tex](sources/main-fix.tex) | TeX counterpart of the corrected manuscript; source of the stronger-record rank invariant and decreasing-compact-intersection argument. |
| [positive-level-propagation-complete.md](sources/positive-level-propagation-complete.md) | Full earlier corrected proof with effective matching, required/permitted programs and a patterned extension; dependency for the joint-comparison argument specialized in file 1. Broader in scope than the new complete proposal. |

The original inputs appear in upload order. Their original internal cross-references are preserved; this archive is not an export of the external project directories or the full bibliography referenced by those inputs.

## Revision history, in chronological order

The top-level files are authoritative for the current state. The table below records recoverable older file versions and the changes leading to the latest files (v0 denotes the first Library version). Their main conclusions and remaining problems are described in the corresponding entries above; a historical snapshot may contain an assertion subsequently refuted.

| Order | Snapshot / file | Change or result at that point |
|---:|---|---|
| 1 | [proposal v0](history/polynomial-closure-proof-proposal.v0.md) | Initial two-theorem proof, with paired bounds in its effective induction; 7/10 overall. |
| 2 | [proposal v1](history/polynomial-closure-proof-proposal.v1.md) | Stronger local realization eliminates paired bounds; exact observations of actual stages. |
| 3 | [localized search v0](history/localized-simplification-search.v0.md) | Short substitution soundness; maximal-record stationarity obstruction; finite completeness open. |
| 4 | [proposal v2](history/polynomial-closure-proof-proposal.v2.md) | Removes unnecessary empty-top-family branch. |
| 5 | [second-level v0](history/finite-expansion-second-level.v0.md) | Exact finite Σ₂ saturation via cuts and subword paths. |
| 6 | [proposal v3](history/polynomial-closure-proof-proposal.v3.md) | Shorter dual-lattice insertion normalization; records Σ₂ special case. |
| 7 | [localized search v1](history/localized-simplification-search.v1.md) | Traces Σ₄ returning comparisons; regular Σ₁ versus nonclopen Σ₂ conditions. |
| 8 | [proposal v4](history/polynomial-closure-proof-proposal.v4.md), [second-level v1](finite-expansion-second-level.md) | Corrects the benchmark to Σ₄ and limits the interpretation of the Σ₂ proof. |
| 9 | [Σ₄ finite-target proof](sigma4-finite-target-proof.md) | Exact finite-target recurrence and the Σ₃ obstruction. |
| 10 | [proposal v5](history/polynomial-closure-proof-proposal.v5.md), [localized search v2](localized-simplification-search.md) | Records the Σ₄ result and distinguishes it from the smaller-saturation completeness problem. |
| 11 | [finite expansion continuation v0](history/finite-expansion-continuation.v0.md), [fifth-level finite observations](fifth-level-finite-observations.md) | Canonical blowup, quotient/flattening and source-reconstruction obstruction; finite-array extension through Σ₅. The tagged-fiber candidate in v0 is subsequently refuted. |
| 12 | [fourth-level expansion test](fourth-level-expansion-test.md), [finite expansion continuation v1](finite-expansion-continuation.md) | Disproves previous extraction, gives the revised source-containing flow, corrects the earlier note. Stability remains open. |
| 13 | Graded expansion v0 (not separately recoverable), [flow boundary obstructions](flow-boundary-obstructions.md) | Direct minimal graded expansion and regular-boundary/negative tests. |
| 14 | [proposal v6](polynomial-closure-proof-proposal.md) | Direct insertion graph removes the padded-generator estimates. This is the best complete proof. |
| 15 | [graded expansion v1](minimal-graded-expansion.md) | Adds uniqueness of the minimum-size expansion. |

## Current best complete proof

**Read [polynomial-closure-proof-proposal.md](polynomial-closure-proof-proposal.md), latest v6. Grade: 7/10 overall, about 8/10 for the structural theorem.** The old manuscript is the stipulated 10/10 benchmark for structure, disregarding its flaw. This is the complete argument identified in the discussion, within the scope of its Theorem B (not a claimed independent verification of every mathematical detail or of the broader patterned theorem).

The high-level proof has three boxes:

1. **Bounded completion of witnessed expansions (Theorem A, §§1–4).** Start with the diagonal of `μ : A* → M`. A record `(s,F)` belongs to an identified profinite source `u`, so all upper images in `F` have that common source. Enrich at an idempotent source by the sandwich rule, then take closed products and weakening. Insertion gives soundness; a Green-ideal rank gives a uniform bound. Finite relaxations, compactness and factorization-forest compression prove completeness, with replacement preserving the source's finite image and lower-level theory. The finite projection is exactly the true simultaneous-profile table. The relative form allows constrained targets and generators.
2. **Common-source insertion realization (§5.4).** A successful reverse lower comparison `z ≤ h` can be localized at `x = h^ω` using `h^(ω−1) z x`. The selected full idempotent decorated record survives powering. The lower comparison and insertion yield the new polynomial comparison, and the flank witnesses produce genuine original insertion middles. Their additions all occur at one source; multiplying them preserves the attached requirements. This avoids burst and the previous approximate required/permitted relations.
3. **Exact generation and iteration (Lemma 4, §§5.2–5.7).** The input computes observations after decoration then closed generation; the output computes the corresponding observations after closed generation then decoration. A direct graph uses old-row observations and successful insertion labels. Its path products give exact observations of the actual next generated stage, so the lower-order operation can be applied. Literal initialization, the base group-identity/finite-lattice tests, and the bounded rounds prove termination and effective iteration. §6 reads separation, covering, and membership from the simultaneous records.

The effective scope is the pure-order hierarchy and positive levels over a Boolean quotienting class of group languages with the stated singleton-versus-regular separation hypothesis, optionally enriched by a given finite quotienting lattice. The semantic theorem has the broader arbitrary-quotienting-lattice scope. No decision procedure for all intervening Boolean levels or a propagation theorem based solely on ordinary lower separation is asserted. The main remaining cost is the uniform constrained-comparison interface; it is a substantive induction invariant, not a proof gap in the stated proposal.

For complete **specialized** alternatives, [finite-expansion-second-level.md](finite-expansion-second-level.md) gives the Σ₂ finite saturation (8/10); [sigma4-finite-target-proof.md](sigma4-finite-target-proof.md) gives the Σ₄ finite-target recurrence (8/10 conditional on semantic completion); [fifth-level-finite-observations.md](fifth-level-finite-observations.md) gives a finite-array calculation through Σ₅ (7/10). These rely on the semantic completion theorem and do not replace the all-level proof. The wider original effective-matching and patterned-extension results are in [the supplied full Markdown proof](sources/positive-level-propagation-complete.md), not claimed by the streamlined proposal.

## Current best candidate proof

**Aim:** recover the old finite architecture in the original variety setting: a sound finite saturation, a finite stable relational expansion, and the old forest implication from stability to simultaneous completeness. The candidate has no assigned independent numerical cleanliness grade, since its central stability theorem is unproved. The last grades of the *complete* and *fourth-level finite-target* proofs remain 7/10 and about 8/10 respectively; the candidate must not inherit the original's 10/10 merely by resembling its architecture.

**Proved ingredients:**

1. Saturate source-containing simultaneous records `(s,F)` in `M × 2^M` under full-middle enrichment `F → F ∪ F ρ(r) F` at an idempotent lower-pair boundary. Retain previous records, close under products and source-containing weakening. This is finite, computable from the lower-pair oracle, and sound by substitution of chosen common witnesses; ordinary weakening at readout loses nothing. See [localized-simplification-search.md](localized-simplification-search.md), [finite-expansion-continuation.md](finite-expansion-continuation.md) §I, and [fourth-level-expansion-test.md](fourth-level-expansion-test.md) §5.
2. Obtain greatest absorbing extensions, canonical blowup and local terminal stability. Construct a finite flow **over the source-containing records themselves**, not the refuted tagged-singleton alphabet. Pool the supports of the records evaluated by words in each exact transition fiber. The resulting finite monoid `N` has a surjection `η_N : N → M`; its supports contain their source, lie in the sound table, and satisfy `ρ_N(n)ρ_N(m) ⊆ ρ_N(nm)`. See [finite-expansion-continuation.md](finite-expansion-continuation.md) §I and [fourth-level-expansion-test.md](fourth-level-expansion-test.md) §6.
3. If `N` is stable, the factorization-forest implication gives a single lifted source record bounding every true simultaneous profile, so the terminal finite table is complete. The sufficiency of stability for the simultaneous readout is explained in [finite-expansion-continuation.md](finite-expansion-continuation.md) §II. This implication is conditional on the missing statement below.

**Missing statement (first test at the genuine fourth level).** For the revised finite expansion, prove that for all `n,m ∈ N`,

$$
n^2=n,\quad (n,m)\text{ a }\mathcal V\text{-pair of }N
\quad\Longrightarrow\quad
\rho_N(n)\{\eta_N(m)\}\rho_N(n)\subseteq\rho_N(n).
$$

In the pure-order fourth-level test, `V = co-Σ₃[<]`. For a general propagation theorem this condition must be established in the relevant variety setting. One route is to construct a different finite expansion with the same sound-table bound but a genuine comparison-preserving invariant. The regular-boundary lemma in [flow-boundary-obstructions.md](flow-boundary-obstructions.md) only applies once the particular lifted comparison is available; the source-only pair is insufficient. The unique minimal graded expansion in [minimal-graded-expansion.md](minimal-graded-expansion.md) demonstrates what a direct invariant can achieve: the grade projection transports the lower comparisons and restores exactly the information lost at zero. No general grade-like invariant has yet been constructed.

**Trustworthiness:** The finite soundness, structural expansion conditions, source-containment reduction, and special-family theorems are proved in the notes and were subjected to the independent checks recorded there. The revised flow passes the entire explicit fourth-level block-monoid counterexample that invalidates the earlier extraction. However, passing that family is not a proof of general stability. Several tempting routes to stability are known to fail (stationary maximal records, exact tagged fibers, greatest realization, idempotent boundary support, nominal-record sandwich, and source-only lower-pair transport). The revised stability implication is neither proved nor refuted in the supplied work. It is a concrete, motivated research conjecture, not a result to rely on. Its general truth is uncertain; there is no established numerical confidence estimate. Until that implication or an alternative finite realization theorem is proved, retain the complete witnessed-expansion proof above.

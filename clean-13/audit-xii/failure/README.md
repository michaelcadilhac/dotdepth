# Paperman XII · Failure of attachment

[TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Patch](paperman-xii.diff) · [Frozen TeX](baseline.tex) · [Frozen PDF](baseline.pdf)

[Project brief](PROJECT-BRIEF.md) · [Approved passage](approved-passage.tex) · [Inventory update](inventory.md) · [Scientific record](science.md) · [Preceding review](../modular/README.md)

## Scope and procedure

This is a local integration in the expert note under TCS-writer `32a693f`. The frozen TeX has SHA-256 `44a0c7bfc14bb79479ca4cd631336a540a41590096d4a9d0db188e13cca6aacd` and the PDF has SHA-256 `2ab5f1924abcb2ab9deacedc58e7a9574c9215482ee6f36a970bb952bd74260b`. The earlier review remains attached to those files.

The preceding proof search compared the integrated proof, the separate growth and doubling statements, the universal formulation and the two alternatives for failure at a fixed tree. Its argument reader and student preferred the last formulation for mathematical decomposition. The author selected it together with the choice of one finite projection for both purposes and the stabilization of the entire list of split triples. The scientist verified that argument before the writer started. The final maximum varies the counterexample triple, keeping the new shape and the set of root shapes fixed.

The auditor independently received only the new claims and the preceding definitions and results through the derived merge and the three toolbox statements and generator lemma. Before seeing the proposed proof the auditor reconstructed the alternatives via the closed failure set, repeated ends, a subsequence fixing finite sets of labels and simultaneous merges at one limiting idempotent. For the numerical consequence the auditor independently used the remaining multiplicities and maximum cardinality of a setwise factor. The manuscript uses a maximum over root children instead.

## Integrated revision

[Source](../../paperman-xii.tex) SHA-256 `48c7b757c80c625042303792d8fc011a38ac4b350c9dc44081c90867ebd2c936`  
[PDF](../../paperman-xii.pdf) SHA-256 `7028109aefbe6c1cee687a66457bf945e08eb7c2f6d8ac1e42169013f5733036`  
[Patch](paperman-xii.diff) SHA-256 `e53b1f07ed183855f5e9f7f8e28d54421b99fc9dfa2562d8f8b161128284ed7c`

* **Source and inventory.** The writer traced definitions, terminology and proof witnesses through all six sections. The source outside the passage after Lemma 3.4 and before the proof of Theorem 2.12 matches the baseline byte for byte. See the [inventory changes](inventory.md).
* **Scientific check.** The scientist verified the edited §3 against the approved argument with the explicit triple. The one-copy rule, reduced completeness, actual comparisons and both uses in compression retain the same scope. The new choices are proof witnesses. The scientist found no change to the two algorithms or their termination arguments. See the [continuation](science.md).
* **Independent proof audit.** After the initial attempt the auditor checked the revised text and diff. The projection excludes the failed list and all additional labels over the original class. The generator case uses the derived merge even when the enlarged labelling is no longer idempotent. Otherwise all split triples are fixed on the same subsequence. One failing index works for every setwise factorization. Both branches preserve the set of root shapes and add children within their bounds. The auditor found no missing argument, including in the affected downstream uses.
* **Build.** Two passes of `pdflatex -interaction=nonstopmode -halt-on-error paperman-xii.tex` in a separate directory produced nine pages with no final errors, warnings or box diagnostics. All 76 references resolve among 45 labels. Applying the diff with `git apply` to a copy of the baseline reproduced the reviewed TeX byte for byte. The coordinator inspected the reflow on pp. 4–9. Both lemmas and the proof of Theorem 2.12 fit on p. 5.

| TeXcount measure | Frozen | Integrated |
| --- | ---: | ---: |
| Prose words, whole note | 5,177 | 5,144 |
| Prose words, passage after Lemma 3.4 through the proof of Theorem 2.12 | 464 | 431 |
| Inline formulas in the passage | 91 | 85 |
| Displays in the passage | 4 | 4 |

## Review scope

The installed profiles instantiated in this revision were `tcs_scientist`, `tcs_writer`, `tcs_auditor`, `tcs_build` and `tcs_student`, with no substitutions. The progression comparison was reused from the proof search. The review concerns an expert note.

### Independent student reading

A fresh student received the complete integrated TeX and PDF, the expert prerequisites, general writing instructions and the student brief. No previous versions, assessments, inventories or explanations were provided.

* On pp. 1–2 the student reconstructed the use of the extra coordinate and identified the input and the semantic witnesses. For an ordinary path of levels 2 then 1 the reader checked how moving the restored edge preserves the required comparison.
* On p. 5 the student recovered the two uses of the projection, the fixed split triples and the merge at a common idempotent. At a failing index, membership outside the failure set forces a missing entry. Multiplying out the union gives the values at the original and shortened profinite words. The student recovered the bound in both alternatives of Lemma 3.5 and the maximum in Lemma 3.6.
* On pp. 5–7 the student reconstructed regular substitution and the radius test before their correctness arguments. For radius one the query runs on the initial set. The recursive threshold is introduced inside the proof of Lemma 4.8. The student recovered it there, including the one-vertex value 1. Before the ordinary decision proof the student identified the identity-map threshold plus one.
* For pp. 8–9 the student reconstructed the enlarged dependencies and the successive-radius search. If the test passes at the prescribed round but fails at stabilization, the search increases the radius. None of the profinite or compression witnesses is an additional input.

**Verdict.** The student read all nine rendered pages and checked the corresponding source. The final decision proofs confirmed the pre-proof accounts. The student found the note acceptable for the stated expert reader and requested no repairs. The reading did not include independent verification of external sources. No review objection remains in scope.

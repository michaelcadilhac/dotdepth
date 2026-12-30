# Paperman XII · Structured expert note

[Author's changes](EXPERT-NOTE.md) · [Frozen source](baseline.tex) · [Original PDF](baseline.pdf) · [Previous review](../option-d/README.md) · [Scientific record](science.md) · [Revised note](../../paperman-xii.pdf) · [TeX](../../paperman-xii.tex) · [Changes](paperman-xii.diff)

## Brief

Apply the updated note to the latest Paperman XII, especially the toolbox and three specified inductions. Structure the six sections through theorem, lemma, definition and proof environments. Keep the specialist format and length. The audience knows algebraic language theory, finite monoids, classical factorization forests, polynomial closure, separation and elementary profinite arguments by finite coordinates.

The attachment identifies the current source (MD5 `7b426272348cc01b1d109bbf9d9c7023`) for replacement of §3. Preserve later corrections elsewhere. The baseline PDF (MD5 `06f92da04b288819eef338dfe1efe600`) occupies nine pages. TeXcount gives 4,940 prose words.

## Initial reconstruction

From statements and definitions alone, the architecture reviewer recovered the projected-realizations problem, separation criterion and two algorithms. Normalization preserves realizations under restriction. Deleting identical labelled copies preserves existence by duplication. Each list needs a common source, the source may depend on the list, and strict rank decrease pays for doubling the length. Generator cases may use unrestricted derivations as premises. The compression bound is existential. Explicitly distinguish the fixed-base coordinate, lifts to the augmented image and two stopping conditions.

## Before integration

The scientist and sole writer received the complete attachment. The scientist checked its arguments against the frozen manuscript and prior records. One argument reader reconstructed the dependencies from setup and statements alone. Two fresh proof auditors received the same proof-free extract. Both sent their independent attempts before either received the proposed arguments.

* One auditor reconstructed equal ends by cutting at the last matching finite image with a nonempty interior, using at most two pieces per image. The other tested equal ends by finite refinements and tried simultaneous limits of failed approximate merges. Both recovered the reductions and the final induction. Both then checked the supplied minimum-piece proof, separation on pairs, rank calculation and three inductions. Failures may range over all word factors of the chosen word. Extraction of the repeated pair must take place in the graph before projection to words.
* A fresh student and a separate argument reader independently compared the proposal with the latest XII. Both favored the three inductions. Both emphasized one witness per list, the exact simultaneous conclusion at the smaller rank and the graph generation identity for every singleton root block. Both proposed indicating the purpose of the equal ends lemma and proving the product inclusion directly, avoiding an extra kind of partial relation and a forward reference to the unit case.
* XII uses a countable separating family. We keep this scope for the toolbox to use the sequence and closure conventions of the note. This covers the graph, the monoid of profinite words and its square. The unqualified profinite formulation in the attachment would require interpreting closure beyond sequences. The [finite theorem with the stated height bound](https://arxiv.org/pdf/0710.5130#page=2) uses height zero for leaves.

## Integration

The mathematical division of labor is the one in §4 of the [supplied note](EXPERT-NOTE.md).

* Finite separation, profinite factorization forests and equal ends concern a profinite monoid with a countable separating family. The two limits in equal ends first produce a bounded decomposition with endpoints agreeing at fixed precision, then force identical endpoints. These results are independent of generation.
* The graph of generation and the precise meaning of simultaneous attachment belong to the application. Here we also need exact attachment from finite tests, the uniform approximate merge and the strict rank decrease.
* The first induction is on decomposition depth. It isolates a failure at a repeated factor of a generated pair. The second fixes the old tree and inducts on the rank of the set of labellings generated above the word. It proves insertion, using exact attachment at doubled length only at a smaller rank. The third inducts on unused copies of shapes at the old root to discharge the generator hypothesis. Detachment and reattachment recover the original one-copy rule.
* The generation relation applies to one family of normalized trees. Pairs give the labelling first. Assembly is the only concluding rule for a nonsingleton root block. The text distinguishes counts of shapes from removal of equally labelled copies. The two decision procedures retain their different stopping tests.

The first build of the structured source (`2690dbcf`) ran to ten pages. Reading the statements without proofs exposed a definition needed in §6 that appeared only inside a proof in §4. The initial typeset version also stranded the §3 heading. We asked the writer to resolve both issues, preserve the explicit notation for generation above a word and retain the distinction between relational morphisms and powerset morphisms.

## Review of the structured draft

The full source `ffef8337eb7f357f32d271642d97abba` and rendered PDF `a740d2b3dcc1e12f1cfa4eef560605c0` are the reference for these readings. The three numerical bounds concern different objects. The input restriction uses at most \(N\) equally shaped children. The construction allows \(N2^N\), while the induction admits lengths satisfying (1). All three use the augmented monoid.

* **Architecture.** The same architecture reader inspected the revised statements with proof environments removed before being given the proofs. The chain of implications and both algorithms were recoverable. The proof of normalization supplies a zero root, preserves ordinary trees, and extends by copying words. All three guarantees belong in the lemma. The reader confirmed the rank decrease and its preservation in §6 after receiving the proofs.
* **Progression.** The independent argument reviewer read the TeX and ten pages. He recovered the three inductions and both stopping conditions. He proposed identifying the need for twice as many flanks just before (1), explaining before replacement that a comparison can contain the entire premise, and spelling out the stabilized query.
* **Auditor of the toolbox and generation.** The full integrated proof passed. This reader verified in particular the projection after factorization in the graph, the class cut, the shared refinement and the two uses of attachment in compression. The audit assumed the cited background.
* **Auditor of the quantifiers and algorithms.** The second full check confirmed the strict rank step, the order of choices of refinements, one exact witness per list of flanks, and applicability of the smaller-rank induction to every finite morphism. It also checked the two oracle cases, the costs for separate source subtrees, compression, the finite family and stabilization. This reader recommended referring directly to the primitive merge rule when specifying generators and making the root convention for maps explicit.
* **Scientist.** The [scientific record](science.md) details the check of all six sections and two necessary qualifications. The morphism refining the attachment test needs a finite target so that its product with the old labelling is a finite image for Simon's theorem. A statement only assuming continuity for finite targets would leave other refinements in play. Also, the bounded family of actual merges in §4 concerns whole trees. Allowing arbitrary positive-level roots there would admit unbounded bidirected root blocks, even with a bound on the sizes of ordinary subtrees. Compression still uses maps between specified positive roots.
* **Fresh student.** A separate student read all ten pages in order without the proposal, baseline or prior reviews. The student could reconstruct the doubled lists, the rank decrease for both recursive maps and the finite set obtained by compression. The only requests were to recall what the first finite coordinates mean in splitting and what the base quotient denotes in soundness. Both are local reminders.

## Delivery

The [revised source](../../paperman-xii.tex) has MD5 `ad97b7db4a82dbe9edcbbf9901ec11bb`. The [PDF](../../paperman-xii.pdf) has MD5 `ed1b6e04c65c7f6d9f5d1efcb8e6ae8e`. The [unified diff](paperman-xii.diff) applies to [the frozen baseline](baseline.tex) and reproduced the delivered source byte for byte. Its reverse application also passed a dry run.

The final pass stated the normalization guarantees in Lemma 2.3 and made the finite-target and whole-tree conventions explicit at the start of the toolbox and §4. Lemma 3.4 refers to the primitive rule of Definition 2.4. The rank bound now mentions the doubled flanks. The reason for replacing the comparison precedes Definition 6.2. The final test states acceptance by nonemptiness at the stable index. The splitting proof names the first coordinates directly, and Lemma 4.8 recalls the base quotient.

Both argument reviewers accepted the clarifications. The scientist and the auditor of quantifiers checked the final changes against their full readings, including the effects of the scope corrections. The student checked the edited passages and shifted page breaks against the independent complete reading. Both reminders were resolved. No scientific or reading issue remains at this stage.

The layout retains the 11-point A4 design, margins and diagram. TeXcount gives 4,940 prose words in the baseline and 5,184 in the revision, an increase of 244 (4.9%). The extra room goes to statements with explicit hypotheses, separate proofs and their references. The new text reaches about halfway down page ten. There are 10 definitions, 5 theorems, 26 lemmas, 2 corollaries and 33 proofs. All 51 labels are unique and all references resolve.

The build used `latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex` from `clean-13/`, followed by copying the PDF from `build/`. The two PDF files matched. The final log reports no errors, warnings or box diagnostics, and `qpdf --check` passed. The coordinator checked rendered page breaks. This was a structured expert-note assignment, with no full-paper referee or separate typesetting review.

## Assignments

TCS-writer revision `ec9c2aa`. The coordinator used the installed profiles without substitutions.

| Profile | Assignment |
| --- | --- |
| `tcs_scientist` | Continuous scientific record and verification of the actual revision |
| `tcs_writer` | Sole editor of the manuscript |
| `tcs_argument` | Two separate contexts for reconstruction from statements and for progression |
| `tcs_auditor` | Two independent proof attempts, then verification of the supplied proofs and revised manuscript |
| `tcs_student` | Independent comparison of proposals and a fresh, separate full reading of the structured note |
| `tcs_build` | Compilation, log and PDF checks |

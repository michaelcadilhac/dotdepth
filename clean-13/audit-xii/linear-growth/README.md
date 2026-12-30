# Paperman XII · A linear bound for attachment

[TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Frozen TeX](baseline.tex) · [Frozen PDF](baseline.pdf)

[Brief](PROJECT-BRIEF.md) · [Scientific record](science.md) · [Notation and definitions](inventory.md) · [Previous review](../failure/README.md)

## What changed

The manuscript changes are confined to Multiplicity in §2 and the proof of Attachment in §3. For a shape with $N$ possible labellings, reduction still leaves at most $N$ copies at one parent. Generation and both algorithms allow $2N$ instead of $N2^N$ copies, including in premises. Theorem 2.12 still allows every other shape to be at its own bound. The algorithms compute the same projected realizations. Their intermediate sets can change.

* Corollary 3.3 supplies a repeated end with one piece per merge. Absorbing the remainder into the last full block keeps block lengths between $n$ and $2n-1$.
* Lemma 3.4, Growth under insertion, isolates the algebraic step. Exact multiplication lets a setwise factor $Z$ grow to $Z\cup ZYR(z)XZ$ under the two hypotheses. The growth applies to every such factor. The cardinality of the whole image need not increase.
* Lemma 3.5 gives the generators of the graph. In Lemma 3.6 a failure persists after duplicating one child. In the case of $S$, row $k$ uses both occurrences of $a_k$ in column $k$. The other rows need one entry there each. Thus $n+1$ entries per column suffice. One merge per column and the ordered product recover all rows. The strict growth is proved for the whole end $p$ and inherited at the failing factor $a_k$.
* Lemma 3.7 uses $n+|Z|\le C$ for every setwise factor. Both failure cases add one child and preserve the root shapes. The proof of Theorem 2.12 detaches the old copies of $S$ and restores them together with the new one.

## Alternatives and length

The diff starts from the actual prior manuscript, which matches A in the earlier comparison. B and C were alternative drafts. We included both B and the prior manuscript when comparing with C. Each proof was supplied with its matching rendering.

| Proof | Distinguishing step | §3 height in lines | §3 prose words | Whole note prose words | Pages |
|---|---|---:|---:|---:|---:|
| [Prior manuscript, A](baseline.tex) | One projection in Failure, doubling | 82.62 | 882 | 5,144 | 9 |
| [B](comparison-b.tex) | Finite generators followed by uniform replacement, doubling | 86.51 | 950 | 5,212 | 9 |
| [C](comparison-c.tex) | Fix the required projection first and obtain a missing generator in the limit, doubling | 83.51 | 906 | 5,168 | 9 |
| [Linear](../../paperman-xii.tex) | One projection in Failure, grouped ends, separate growth lemma | 82.43 | 854 | 5,109 | 9 |

The height is the natural TeX height of the whole section at manuscript width, divided by the normal baseline distance, including headings, statements, proofs and displays. TeXcount prose totals exclude formula contents. The small height differences indicate comparable space. The [first integration](first-integration.diff) measured 87.43 lines and put two lines on page 10. Editing the prose of §3 saved five lines with the same mathematics, margins, font and spacing. The improvement in the bound does not by itself shorten the proof.

## Procedure and checks

The installed TCS-writer revision was `32a693f`. The profiles actually used were `tcs_scientist`, `tcs_writer`, `tcs_auditor`, `tcs_student`, `tcs_argument` in progression mode and `tcs_build`. There were no substitutions. This was an integration and comparison at the expert-note stage.

The scientist checked the approved argument, its integration and the downstream uses. The writer was responsible for the TeX and inventory. The independent auditor received the statements and prior results before seeing the proof. The comparison copies were labelled bay (A), reed (B), elm (C) and lime (linear). The readers received no other verdicts or indication of authorial preference.

**Proof auditor.** The independent attempt recovered the growth step using exact set multiplication alone. The auditor distinguished exact attachment at each $a_k$ from existence somewhere in the finite class of $p$, which suffices to prove growth. One late index works for every column and every middle. The auditor found all four alternatives valid in scope and preferred the linear proof for both stages. For a full paper, the auditor would say explicitly that column $k$ uses the first occurrence for rows $j>k$, the second for rows $j<k$ and both for $j=k$.

**Student.** The complete, isolated reading of all nine pages at the [reading revision](reading.diff), SHA-256 `cca56c45d2a86522f9d1d705ca64f39206b7462432060fbc3694204b3551598d`, preceded the comparison. The student recovered the column counts, transfer of growth, rank decrease, uses of compression and both stopping rules. A was easiest on first encounter. C was preferred to B among the generator proofs. The student chose the linear proof for both stages. Growth separates the role of contextual inclusion from that of local noninclusion. For a full paper the student would show the two-row case before the general calculation.

**Argument reviewer.** A has the easiest first reading. C gives an independent graph theorem and avoids B's simultaneous replacement of arbitrarily many factors. Its application requires the reader to track two graphs. The reviewer preferred the linear proof at both stages and found each lemma independently useful. For the expert note the reviewer suggested telling the reader earlier why the equal ends need pieces and what setwise growth bounds.

**Resolution.** The opening of §3 now gives the local target of $n+1$ copies per merge premise. The global bound is $2N$. The purpose of setwise factors moved to their definition. These edits affect only lines 221, 256 and 275 of the reading draft. The student and argument reviewer checked the revised passages in context on pages 4–5 and accepted them. The auditor rechecked the three lines and the published diff. No proof repair was needed. See the [final scientific check](science.md#scientific-check-of-the-published-revision).

## Reproduction

Two pdfLaTeX passes produced nine A4 pages with no unresolved references, warnings or box diagnostics on the last pass. There are 46 distinct labels and all 75 references resolve. Applying the unified diff with `git apply` to the frozen manuscript at its repository path reproduces the final TeX byte for byte. The two intermediate patches in this record also start at the frozen manuscript.

| Artifact | SHA-256 |
|---|---|
| Frozen source | `48c7b757c80c625042303792d8fc011a38ac4b350c9dc44081c90867ebd2c936` |
| Frozen PDF | `7028109aefbe6c1cee687a66457bf945e08eb7c2f6d8ac1e42169013f5733036` |
| Final source | `50f0db3482a2f321a1675d70f86e32ed9729f3f7eaf147442410ca8cf3d0a530` |
| Final PDF | `0223ced1844aed2f73835b2bbb2e5f0cef1867f0e1384f3c43bd13ea0ad2231c` |
| Unified diff | `a1dc4d3e898c7a70ee86cff10a1222281d19a4c9e4acbfd538e6cd3ff3d4de44` |

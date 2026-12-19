# Complete-proof readings of v17

[Source, SHA-256 prefix a1f8713e6015](../../versions/v17/complete.tex) · [PDF, f7770ca89cbb](../../versions/v17/complete.pdf) · [Stage record](README.md) · [Checks before implementation](before-v17.md)

The reports below summarize separate readings under the installed profiles. The new mathematical argument required a fresh student and adversarial reading. Both were isolated from drafting history. The two narrative readers worked independently. None of these four readers saw another's findings before reporting. All four read the complete 1,523-line source and all 15 pages for a researcher in algebraic language theory new to the proof. Verification of the [external inputs](sources-v17.md) was a separate task.

## Scientific checks

**Continuing scientist.** The [complete implementation check](../../science/complete-v17.md) passes, covering both changed statements, their uses, the whole manuscript and the rendered pages. The scientist flagged a wording issue on p. 8 about the input to (2).

**Independent proof auditor.** After the [first challenge](before-v17.md), the same auditor checked the actual changes in the frozen source. The common premise in [Lemma 2.5](../../versions/v17/complete.tex#L456-L473) justifies the appended root. Both comparisons and the order of the multiplications in [Lemma 3.7](../../versions/v17/complete.tex#L668-L747) are correct. At [pp. 8–9](../../versions/v17/complete.tex#L769-L859) the proof uses only coverage and (2) on independently chosen neighborhoods. The displayed equality for \(\pi(v_j)\) applies to merges. Letters are left unchanged. Both rotations, right absorption and the product \(xwEw^\omega y\) are correct. Compactness gives the asserted inclusion, including empty cases. The finite/cofinite example still works. The auditor found no unsupported step.

**Architect.** The comparison of v17 against the initial reconstruction passes. The two comparisons use the necessary shared witnesses. The power calculation belongs after recovering the roots and before making replacements in the product. The architect would retain it inside the proof and leave the matrix-unit example to the record. The one precision suggestion at line 761 agrees with the scientist's.

## Developmental comparison with v16

**Adopt the revised formulation.** The returning reader compared the two complete manuscripts, with particular attention to pp. 5–9. They found the new version genuinely more natural. The guarantee matches what the first-level test consumes, and the appending lemma computes the ordinary image of \(vh\) directly. The inclusions before substitution explain why restricting the set loses no genuine root. Idempotence is easier to follow because \(p^2=p\) gives \(\mu(w)=p_0\) idempotent at exactly the factors needing replacement.

The reader found the rotation calculation correctly placed between the displayed equality for the reconstructed factor and the replacements. The page turn leads to the conclusion, compactness and the finite/cofinite example. No additional example was needed. The reader also suggested specifying the premise at line 761.

## Fresh independent student

The student read the manuscript in order with only the fixed files, student instructions, stage criteria, writing standards and agreed prerequisites. The mathematical route was verifiable. The student withheld approval until the following two passages were repaired and checked in context.

1. At [p. 5, lines 451–454](../../versions/v17/complete.tex#L451-L454) the quotient \(\pi\) returns after more than a full page. Its reminder follows the first use. Move the reminder ahead of that use.
2. At [p. 8, lines 758–765](../../versions/v17/complete.tex#L758-L765), “individual factors” can denote the output symbols \(g_j\). The recursive result used here is for the premise \(p\) on \(T^+\). Name it explicitly. Also recall the finite morphism \(\mu\) recording \(\delta\) after its absence since Example 3.4.

The student additionally suggested giving the target of the reduction for MOD on p. 14.

| Pages | Reading record |
| --- | --- |
| 1–4 | A single edge yields the ordered pairs. In the trivial base the unfolded tree permits different children at one common parent. The reader checked that deleting a merge drops both flanks, retaining it keeps the two positions, and marked cuts in either copy give the two uses of \(Lg=g=gR\). |
| 5–9 | Example 3.4 distinguishes a doubled edge from two separate edges. The reader followed erasure of level-one decrements, conversion of a level-two attachment to descent and finite branching. For one mark at least one of two interior copies is untouched. Changing the middle to \(emf\) preserves the output from the same premise. The intersection supplies idempotence, and right absorption and compactness give the result. Example 3.8 separates \(a\) from the root \(ah\). |
| 9–13 | A content example splits a move from \(\varnothing\) to \(\{a\}\) into two identity steps around \(\{a\}\). The no-shortcut condition bounds length. The student distinguished the original class-wide exclusions from exact induction at \(v\) for an expanded list. Piece assignments \(U,V,U,W,W,V\) yield three blocks \(UVU\), \(WW\), \(V\). The idempotent locating a neighborhood can differ from its center. |
| 13–15 | The fixed and varying data and the exact-count test are distinguished. The reader checked the unit extension, the atomwise tests, the quotient of the pattern \(abc\) by \(axb\), and the star of the linear set with base \((1,0)\) and period \((0,1)\). |

## Adversarial reviewer

The reviewer found the internal proof complete, including termination with duplication, the changed middle, the order of both rotations, the two inductions in attainment, the examples and the reductions. The reviewer independently flagged the description at line 761. At a leaf a product of two letter images need not itself be a letter image. The direct substitution for that symbol could be empty even though the tuple has a generating root.

## Narrative readings

**Argument.** The full route passes. The reader suggested explaining why prescribed cuts are needed before [Lemma 2.4](../../versions/v17/complete.tex#L386-L402). Splitting at \(h=hh\) allows a merge even when a tuple is not idempotent. Marked splitting later handles products. The reader also suggested anticipating the bounded block decomposition when [Lemma 4.8](../../versions/v17/complete.tex#L1174-L1192) first studies products whose ends lie in the same piece. The actual cut after the last occurrence belongs where it stands. The tree diagram, separate middle, two examples and derivation of the simultaneous equations work well.

**Precision.** The reader found no failed implication. For the issue at line 761 the reader gave a particularly useful test. Use the trivial base, a one-letter alphabet and a generator \(s=\mu(a)\) of the cyclic group of order three. On one edge to a leaf the tuple \(g=(s^2,s^2)\) is generated at \(a^2\). Its direct substitution is empty since it is neither a letter diagonal nor a merge with idempotent root entry. The product of two diagonals supplies \(a^2\). Thus the recursive equality is about the merge premise. The proof already uses it correctly at lines 811–820.

## Language

The editor worked in a fresh context after the scientific and narrative checks and read the complete manuscript and all 15 pages. The language verdict was positive. The editor independently identified the premise wording at p. 8 and made two further recommendations. At p. 3 the product forming the injection is the product of the syntactic morphisms. At p. 15 invariance of a commutative language refers to permutations of positions in a word. Both should be explicit. The editor recommended keeping the separate questions in §4.2, which motivate the simultaneous equations and the split, and the distinction between the proposed middle and the witnessing middle.

## Disposition

The coordinator sent the local issues to the single writer together after collecting the reports. The scientist confirmed the intended scope of splitting and the decomposition into blocks, including singletons. The [source check](sources-v17.md) confirms the reduction from MOD-covering to AMT-covering. The [stage record](README.md) links the focused checks of the next version. The observations call for no change in mathematics or proof order.

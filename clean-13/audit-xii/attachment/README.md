# Paperman XII · Attachment on comparison trees

[Revised source](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Frozen baseline](baseline/paperman-xii.tex) · [Baseline PDF](baseline/paperman-xii.pdf) · [Brief](brief.md) · [Author's notes](EXPERT-NOTE.md) · [Scientific record](science.md)

This expert-note revision of `ba2e75dd` uses one family of generation rules on normalized trees. A nonsingleton root block is assembled at the given root word, with independent equivalent representatives at the other vertices. The two cut-lifting statements separate a single representative from an entire equivalence class. The proof derives detachment, splitting and merge with an arbitrary premise at an idempotent word before stating attachment and its consequence for reduced labellings.

Section 3 keeps finite transfer and profinite factorization. The implication proved for generators and propagated to all generated pairs is now about simultaneous attachment on trees. The auxiliary relations indexed by length have disappeared. The condition on every setwise factorization, the common witness for all lists, the fixed transfer precision, the varying factorization precision and the cap $N2^N$ are unchanged. The decision procedures and theorem retain their scope.

## Checks of the proposal and first rendering

The installed `tcs_scientist` checked the definitions, proof order, witness choices and downstream arguments before integration. See the [mathematical details](science.md). The `tcs_writer` was the only manuscript editor. The first rendering of source `67f40138` had nine pages.

The `tcs_auditor` independently derived the class-lifting result before inspecting the proposed maximizing argument. During extraction of the tree statements the auditor saw the hint about projecting the premise and comparing cuts at the square. The audit of splitting therefore checked a supplied argument. The auditor then verified the actual proof, including the order of the two transfers, the use of both outer factors in the numerical bound, the order of the flank pairs and the ability to merge after joint idempotence has been lost. The formal tests still require an idempotent premise.

The `tcs_argument` reader assessed progression independently on all nine pages. The reader recovered the proof and both decision procedures, and asked for a reason for allowing extra copies and an explicit scope for attachment. We kept the author's order of the derived rules and added the reason for extra copies at the definition of the bound.

Both the scientific check and the independent audit identified a scope issue in the first rendering. Defining generation for arbitrary detached trees makes the whole-tree convention important outside the definition of the spelling languages. At positive root level a bidirected path of unbounded length could survive deletion of every ordinary root branch. The rank at level one also needs the root at level zero. The revision makes the whole-tree convention explicit for §§4–6, retaining the separate branch maps and unrestricted multiplicities on ordinary source trees. The attachment notation applies to singleton root blocks. The comparison and compression arguments use this rule within a component or at a singleton.

## Verification and length

The scientist and auditor cleared the revised mathematics in `5b3a40a3`, PDF `6e113f70`. The argument reviewer rechecked the scoped attachment rule, the reason for the cap, the two decreases in the factorization theorem and the page breaks. A last change kept “pointwise on $S$ by” together in the TeX. The argument reviewer checked the resulting page 2. At a rendering height of 1,100 pixels all eight other pages matched the previous rendering pixel for pixel.

The `tcs_build` profile used the [project command](../README.md#final-revision-and-build). The final log had no warnings, unresolved references or box diagnostics. The PDF passed `qpdf --check`. Applying the unified patch to the frozen source reproduced the revised TeX byte for byte. The coordinator checked the rendered pages and the notation, including labelling-first pairs, classes, root levels and cross-references.

| TeXcount and PDF | Original | Revised |
|---|---:|---:|
| A4 pages | 9 | 9 |
| Text words | 4,578 | 4,793 |
| Text words, §§2–3 together | 1,756 | 1,858 |
| Inline formulas | 814 | 815 |
| Displayed formulas | 26 | 29 |

The word count grew by 4.7%. The additional text specifies the tree and rule conventions in §§1–3 and the scope of the later decision arguments. The section boundary moved, so the joint count for §§2–3 is the useful comparison. The preamble, margins, font sizes and display spacing are unchanged.

* Final TeX SHA-256 `78d0f2811a832cceef7a3de64c2b91ac0b4b2ad3301d081c374844b413916e0b`
* Final PDF SHA-256 `51cead1d7d0c9b3685dd1bcc113ffee8a740e8427158e58845a76f3245d6a2cb`

## Independent reader

The fresh `tcs_student` read all nine pages of `6e113f70` in sequence and checked the matching source `5b3a40a3`. Before the correctness arguments the reader reconstructed the finite tests and the ordinary threshold plus one. For arbitrary trees the reader anticipated seeking a finite set passing its own tests and recovered the implementation by stabilization on successive dependency neighborhoods on page 9. In particular, failure at round $n$ and a later failure at the same radius lead to different actions. The reader could reconstruct the common witness, the bound for doubling, the assembly of the common root and the role of compression in termination. A focused reading of final page 2 in `68ff3d6e` confirmed the line-break correction. The expert-note verdict was acceptance with no further hint needed.

All six assignments used the named installed profiles without substitution. No unresolved objection remains at the expert-note stage.

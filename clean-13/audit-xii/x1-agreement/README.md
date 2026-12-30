# Paperman XII · Factorization and agreement

[Revised TeX](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Unified diff](paperman-xii.diff) · [Brief](PROJECT-BRIEF.md) · [Notation and definitions](inventory.md) · [Scientific checks](science.md)

The author approved [X1](../X1.md) and agreement on the base languages throughout the expert note. The input, conclusions, multiplicity bounds and both decision procedures are unchanged.

| Version | TeX SHA-256 prefix | PDF SHA-256 prefix | Pages | TeXcount text words |
| --- | --- | --- | ---: | ---: |
| [Baseline](baseline/paperman-xii.tex) and [PDF](baseline/paperman-xii.pdf) | ea7453e3 | b16cf090 | 11 | 5,801 |
| Revised | 02f387d6 | b969f23c | 11 | 5,990 |

## Mathematical scope

The old and new base hypotheses are equivalent. If a word agrees with its square, it agrees with every positive power and hence with its idempotent power. The number of classes among idempotent words therefore counts exactly the idempotents of the former quotient. Lifting and the common-root calculation now use agreement directly. For varying bases, taking idempotent powers gives a surjection from these classes onto the idempotents of each eligible finite image. This is why the exact count suffices with base separation.

The toolbox specializes the ambient monoid to the product of profinite words and a finite monoid. The maps in Corollary 5.1 are defined on the full product. Arbitrary factors there may lie outside the generated submonoid. Depth applies to limits of products of generators, and the corollary returns the repeated end and the intervening factor in this same submonoid. Lemma 5.3 identifies it with the graph of generation. Lemma 5.4 then keeps the old tree value at the repeated end. These distinctions account for part of the additional text, along with the graph definition and the explicit enumeration argument.

## Review at the expert-note stage

The installed TCS-writer revision was 32a693f. All assignments used the named profiles without substitutions. This review covers the revision and affected dependencies.

- The continuing **tcs_scientist** checked the proposal before writing and verified the actual proof and downstream algorithms on 02f387d6. See the [scientific continuation](science.md).
- **tcs_auditor** independently derived the two-map result and the exact-count construction before receiving X1 and the previous proof. The auditor then checked the proposal and the revised source against its diff. The two domains in the corollary, both alternatives of Failure, the level-one calculations and the fixed and varying base qualifications passed the check.
- The first **tcs_student** and **tcs_argument** in progression mode independently compared the proposals with the baseline. Both preferred agreement and asked to keep the argument for the surjection on idempotents and the reason that attachment retains the old value.
- The sole **tcs_writer** updated the note and [working inventory](inventory.md). The returning **tcs_argument** read 02f387d6 in full. Definition 2.1 briefly interrupts the path from preorders to Pairs. The reviewer saw another introductory sentence as optional since Factors explains the role of the two coordinates. We kept the concise opening.

- A fresh **tcs_student** read all 11 pages of b969f23c in order, without earlier material. The reader recovered the simultaneous choices, the decrease for doubling, the common-root argument, the stopping rules for both algorithms and the separation and covering applications. The return of \(\tau_a,\tau_b\) on page 10 prompted a pause, resolved by the description of the restrictions in the same sentence. No repair was needed.

No objection to this integration remains open. These readings assume the stated specialist background and retain the note’s cited results as dependencies.

## Build and artifact checks

The **tcs_build** profile ran the following from the directory of the note, then copied the checked PDF to the source directory.

```sh
latexmk -norc -pdf -outdir=build/x1-agreement -interaction=nonstopmode -halt-on-error -file-line-error paperman-xii.tex
qpdf --check build/x1-agreement/paperman-xii.pdf
```

The final LaTeX pass has no warnings, undefined references or box diagnostics. The PDF matches the build byte for byte. The coordinator inspected the rendered pages, checked all 84 internal links, verified that the 50 source labels and three external URLs were preserved and applied the diff in both directions with zero fuzz. The two additional references point to Lemma 5.3 and the condition on powers in §6. The layout settings are unchanged.

# Paperman XII · Revision C

[Manuscript](../../paperman-xii.tex) · [PDF](../../paperman-xii.pdf) · [Change from the linear proof](paperman-xii.diff) · [Previous TeX](baseline.tex) · [Previous PDF](baseline.pdf)

[Project brief](PROJECT-BRIEF.md) · [Notation and dependencies](inventory.md) · [Scientific record](science.md) · [Earlier review](../linear-growth/README.md) · [Proposed C](../linear-growth/comparison-c.tex)

## Choice of proof

The author chose the single cut in C after comparing it to the linear proof. One list of $n$ labels splits over $p_j,z_j,p_j$. At the common limiting idempotent the two ends supply $2n$ flanks jointly, and the middle supplies the $n$ entries around which to merge. This removes the separate cut for each entry, the arrangement into columns and the product of the results of those columns. The same late $p_j$ gives failure and strict growth. The simpler proof gives a larger computable bound.

The profinite corollary handles the projections. To obtain a missing generator, fix the finite observation $\lambda_k$ first and let the finer index $j$ increase. This distinction does not enter the proof of Failure of attachment. The application still uses that a closed graph with finite output can acquire labels at a limit.

Reduction still leaves at most $N=|K_S|$ copies per parent for each shape $S$. With $C=N2^N$ the inequality $n2^{|Z|}\le C$ allows every $n\le N$. If the number of copies doubles, the strict inclusion from Growth under insertion pays for that doubling. If an old branch is duplicated, factorization preserves the inequality. Either change strictly increases the number of children while keeping the set of shapes fixed.

The revised bound changes which premises and intermediate trees the algorithms may consider. The thresholds for ordinary trees use the new bound. The proof for arbitrary trees still uses finiteness for fixed size and the same stabilization test. Neither procedure computes the profinite factors or the setwise factors used in the proof. The theorem on projected realizations, the assumptions on the base and the separation and covering consequences retain their scope.

## Review

The installed TCS-writer framework was at `32a693f`. There were no profile substitutions. The preceding proof comparison supplied the options. Fresh readers assessed the actual text separately, without the earlier explanations or verdicts.

* **Scientist** (`tcs_scientist`, Astra 6.3 Max). Established C before editing and checked the integrated proof, the revised bound, the downstream uses and the final diff. The [record](science.md) gives the arguments and inherits the earlier checks of unchanged external results.
* **Writer** (`tcs_writer`, Astra 6.3 Extra High). Removed the unused notation for finite preimage classes in §1, changed the generation cap in §2 and integrated the approved argument in §3, retaining Growth under insertion. Updated the [inventory](inventory.md). The final proof of Attachment and §§4–6 remain unchanged.
* **Proof auditor** (`tcs_auditor`, Astra 6.3 Max). Reconstructed the claims from the statements before receiving the draft. Checked the fixed observation, choice of one missing label, the two graphs, successive merges at the same idempotent, strict growth at the failing factor and effectivity of the changed bound. Accepted the argument. Verified that the reflow preserves the mathematical text.
* **Student** (`tcs_student`, Astra 6.3 Extra High). Independently read all nine pages of the reading PDF. Recovered the roles of the two finite observations, the joint flanks, contextual inclusion and the two cases of the numerical argument. Distinguished the computable radius for ordinary trees from the bounds used only in the existence proof for arbitrary trees. Accepted the text for the expert reader without a required repair. Rechecked the reflow on pages 3–6 of the final PDF and found no new ambiguity.
* **Argument reviewer** (`tcs_argument`, Astra 6.3 Extra High, progression). Accepted the whole argument. The need for more copies is apparent in §2 and Lemmas 3.6–3.7 explain the exponent. Moving the simultaneous-attachment display to the start of §3 was optional. We kept the setup next to its use. The reviewer also confirmed the final page transitions.

## Build and length

| Measure | Linear proof | Integrated C |
|---|---:|---:|
| Pages | 9 | 9 |
| §3, baseline distances | 82.43 | 81.45 |
| Failure, baseline distances | 24.97 | 17.46 |
| §3, prose words | 854 | 884 |
| Failure, prose words | 282 | 230 |
| Manuscript, prose words | 5,109 | 5,136 |

Heights use natural TeX boxes at manuscript width including statements, proofs and displays. Prose totals use TeXcount excluding formulas. Removing the display for the cuts saves height even though the longer corollary adds prose.

The [reading diff](reading.diff) reproduces the first reviewed version from the frozen source. The [final diff](paperman-xii.diff) uses the same starting point and additionally keeps the statement of Attachment together and Growth under insertion with its proof. The four added lines between these versions delimit two LaTeX `samepage` environments. Font, spacing and margins are unchanged.

The build profile (`tcs_build`, GPT-6.2 Sol Medium) used two pdfLaTeX passes from `clean-13` with an isolated output directory. The final pass had no errors, unresolved references, warnings or box diagnostics. All 77 reference uses resolve among 46 distinct labels. Applying the final diff to a copy of the frozen source at its repository path reproduced the final source byte for byte.

| File | SHA-256 |
|---|---|
| Frozen source | `50f0db3482a2f321a1675d70f86e32ed9729f3f7eaf147442410ca8cf3d0a530` |
| Frozen PDF | `0223ced1844aed2f73835b2bbb2e5f0cef1867f0e1384f3c43bd13ea0ad2231c` |
| Reading source | `f0d6f61ab6ad85934574a6bfaf6906476061f2300fa4ba3121cce9422469803c` |
| Reading PDF | `0f65645a6707000560af1ad5cc3e95e9c8654882a9ba169b40240b17f0a3a208` |
| Final source | `41aad033ce9a27ebd2160ab1dd7beaaad2739a05bf526e3efda99c31e20aec3d` |
| Final PDF | `20bad64f176562aa8f38c66ef8b26f68e16c7a099a508ada5757552de6a157bb` |
| Final diff | `e0027a8a3b9da3b08de00e1686529ce8da2a0e1e8b789a1b1fa719ef525c89f2` |

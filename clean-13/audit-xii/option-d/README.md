# Paperman XII · Finite transfer in the factorization lemma

[Expert note](../../paperman-xii.pdf) · [TeX](../../paperman-xii.tex) · [Brief](../README.md#brief) · [Prior scientific record](../doubling/integration/science.md) · [Frozen source](baseline.tex) · [Local diff](paperman-xii.diff)

## Scope and mathematical check

The author selected option D with transfer on whole classes. This revision concerns only the statement and proof of profinite factorization and the divisibility sentence in doubling. The preceding source has MD5 `535d8665d7e0fb8f0211649e360fdf69` and the preceding PDF has MD5 `af7907985489c18482e7c34c426432d4`.

The former proof gave $d\mid y\mid x$ by choosing the end with larger value. The revised conclusion only requires $d\mid x$ and $y\mid x$. The stronger conclusion remains true. The choice of $d$ may now depend on a class containing both end limits, without requiring $d$ itself to belong to that class.

Before editing, the scientist checked the whole-class argument. For fixed $j$, the products of the rows tend to a factor of $x$ outside $B$. Each limit of individual children in successively later rows divides that factor by extraction of the two contexts. Minimal height puts each such limit in $B$. No closure of $B$ is needed.

The finite transfer assertion has the following quantifiers. Some $i\ge j$ and row threshold work for every $\lambda_i$-class meeting a row beyond that threshold. For each such class one child limit $d$ suffices for all its members. If this fails, take an offending child at precision $i$ in a row later than all previous choices. Extract a subsequence tending to $d$. For the transfer precision at $d$, eventually both the chosen child and its entire class agree with $d$ at that precision. This makes $d$ a witness for every one of those late classes, a contradiction.

The partition therefore uses ordinary finite images. The bounded number of pieces permits simultaneous limits. For the piece outside $B$ both ends have their values contained in $R(d_j)$ for one child limit $d_j$ of the common idempotent $\lambda_j$-image. Passing to a subsequence as $j$ increases gives one idempotent $h$ before $q$ is chosen.

Rank uses $x=adb$. In doubling the factor $p$ of $u$ carries the new failure. Agreement with $w$ under $\eta_q$ transfers a single whole list of $2n$ flanks from $p$ to $w$. Agreement of $p,v,w$ under $\eta_m$ is what permits the comparison with the missing list at $v$. No subsequent step uses $p\mid v$. The cap, permitted branch types, effective input and decision procedures are unchanged.

## Written revision

The writer changed the conclusion at line 197, the argument at lines 208–218 and the divisibility sentence at line 269. The scientist checked the revised proof and its dependent uses in §§4–6. The argument reviewer in progression mode could reconstruct why the flanks require a common witness, why the rank maximizes a middle factor and why the second transfer precision depends on the idempotent. The reviewer considered an extra reminder before the definition of $B$ optional. The text already specifies the common source for each list, so the local revision leaves that passage intact.

The [project build](../README.md#final-revision-and-build) used latexmk and pdfLaTeX from `clean-13/`. The PDF passed `qpdf --check`. The final log contains no LaTeX errors, unresolved references or box warnings. Before and after, the note occupies nine A4 pages. TeXcount gives 4,947 and 4,940 prose words, respectively. The replaced passage goes from 162 to 157 prose words. Comparing the rendered pages at 100 dpi found differences only on pages 4 and 5. Both were inspected at a larger scale. The patch applied to the frozen source reproduces the revised TeX byte for byte, and the reverse check also passed.

## Independent checks

The proof auditor worked from the statements alone first, obtaining a proof via finitely many transfer classes of child limits. After this report the auditor received the revised note and the patch. The auditor verified the written argument in §§2–3 and the affected uses through §§4–6. In particular the row threshold is common to all classes at the chosen precision, the interior has the required coarser idempotent image, and the substitution of $dhd$ in $x=adb$ gives the strict rank decrease. The order of choosing $m,h,q$ allows the transfer of all flanks at once. The auditor found no missing argument. Spelling out the row threshold separately was optional.

The fresh student read all nine rendered pages in order in an isolated context, resuming in that context after an interrupted session. The student reconstructed the class witness, the common source for the doubled list and the strict rank decrease. The uses in the comparison construction on page 6 and in compression on page 9 were clear. The student accepted the expert note. No required repair remains in this review.

The installed profiles were `tcs_scientist`, `tcs_writer`, `tcs_auditor`, `tcs_argument` in progression mode, `tcs_student` and `tcs_build`. There were no substitutions. Only the writer edited the manuscript.

| Artifact | SHA-256 |
| --- | --- |
| [Baseline](baseline.tex) | `7aead4d18e4044cd93cddfed265b6824a4e5063a58c3b036cd86e847a3059396` |
| [Revised source](../../paperman-xii.tex) | `788a71a5636a75c8083cbab8b3e2fadc0e5e2416813e168e0558293709d772b2` |
| [PDF](../../paperman-xii.pdf) | `024886a7c05330d7094401fc1a7b3c1c8394e85ddb1f231eb3c0490bddb6b375` |
| [Patch](paperman-xii.diff) | `b296fda1774e68fc4cc1ef5446b967510873861c90ce4c862877ab200545155a` |

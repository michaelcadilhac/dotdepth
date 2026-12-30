# Independent proof check of Paperman VIII

The six checkers saw only the [frozen source](baseline/paperman-viii.tex) and [PDF](baseline/paperman-viii.pdf) and the general expert-note review standards. The [SHA-256 manifest](baseline.sha256) identifies the read-only baseline. Each checker used a fresh GPT-6.3 Astra context at Max effort. They returned their findings before learning of one another’s conclusions. The following summaries use baseline line numbers.

The five categories were false statement, missing mathematical argument, insufficient expert-level justification, routine omitted step, and stylistic preference. The check covered the manuscript’s arguments. The standard background theorems and known group-language separation result are premises. There was no external literature review.

## Independent findings

No checker found a false statement or a step requiring a new mathematical argument. The only request for a fuller expert-level justification concerned the closure property used in §1. The report distinguishes this from the routine inferences the reviewers reconstructed.

**A — Algebra, generation and attainment (§§1–3).** No false statement or new mathematical argument needed. One category 3 request at lines 30–34, 45–49 and 203–207 was to state that polynomial closure preserves quotienting lattices. Finite intersections are needed for the Boolean-level identification and the cuts. Interleave two lists of marks. For each intervening factor of a witness intersect all two-sided quotients of the original component languages containing the factor. Regularity gives only finitely many quotients. Replacing factors one at a time preserves both products. Splitting off the last letter handles unmarked concatenation. Lines 51–55 routinely use a single finite prefix of the language list, giving at most \(2^n\) intersections. Lifting, simultaneous cuts, strict decreases, both extractions and the fixed-base qualification checked out.

**B — Attainment (§3).** No finding in categories 1–3. At fixed \(m,\ell\), pass to a subsequence fixing the number of pieces and the remainder length. The lengths of the pieces need not stabilize. Extract the contexts, the children of the first block, the intervening product and the last block together. As \(\ell\) grows, retain the contexts or use a diagonal subsequence matching \(\eta_\ell\) and \(s\). Thus \(vzv\) still divides the target in the graph. With \(v=LdR\), the central factor is \(dyd\) for \(y=RzL\). These are routine uses of lines 263–264 and 280–281. The second Simon tree, on \(2^H+1\) permission sets, gives an idempotent \(F=R(d)\). Only afterwards does \(m\) vary. The factor estimate with \(U=C\) proves the induction decrease. No uniform height in \(m\) is needed.

**C — Tests and compression (§§4–5).** No finding in categories 1–3. At lines 303–312 and 440–447, first match a generated tuple and its source under \(\eta_n\) by one product. Match every premise in that product under the same morphism by induction on weight. This works for unbounded product lengths. At lines 335–361 a branch keeps the map chosen for its labelling, so weak descent and reuse suffice. At lines 390–437 a forest working at the limit of increasing failures would work at late classes below it. The cut subtrees map independently. A replaced edge strictly decreases the first cost component regardless of the appended set. At lines 449–460 the chosen representative retains the subtree witnesses, lower equivalence permits the node represented by \(h\), and successive attainments retain all prior coordinates. The level-one construction only selects subtrees and attachments of the original forests.

**D — Tests and soundness (§§4 and 6).** No finding in categories 1–3. At lines 494–519, keep one factorization throughout a branch at the same level. Closing under both factors of each reading of the fixed premise tree makes the roots of the joined visit closed under products. Each path outside the shared root comes from one old path. Downward induction bounds the higher ranks at the shared root before the edge cost drops. At the comparison the middle loses one term, and one or two strictly smaller terms replace the old initial term one level down. For flank children \(b,b'\), compatibility gives \(x\le_j l z_a r\le_j b z_a b'\). In the base quotient \((yd)^\omega h=(ydh)^\omega h=(ydh)^\omega\) since \(h^2=h\) there. A simultaneous limit preserves the equality for each fixed context. These omissions are routine.

**E — Realizability and decision (§§5–7).** No finding in categories 1–3. Each unmatched subtree is permitted at its chosen representative. The two possible limit classes exhaust the cases. The product closure of joined visits and the strict decrease hold for the comparisons. In §7 each of the first \(n\) membership bits changes at most once in \(n+1\) traversals, and the retained coordinates form a fixed finite family. Finite dependence gives agreement on \(B_{n-r}\) and passage to the unrestricted intersection. For covering, failure gives one \(w_n\in X_0\) whose finite intersection meets every \(X_a\), since otherwise the finitely many intersections cover \(X_0\). Choose the witnesses jointly and extract limits. This is routine.

**F — Entire note.** No finding in categories 1–3. The fixed-\(m\) limits preserve graph factors before \(m\) grows. The finite basis is used only for existence. Joined visits preserve the path bounds and the equality in contexts, so the justification argument applies even to infinite sets. The traversal, extension query, restart rule and applications fit together. Uniformity is in \(k\) for a fixed base, with lines 63–71 covering varying bases. Lines 32–34 and 203–207 use the standard closure theorem for polynomial closure of a quotienting lattice. For ordinary products, split off the last letter of a nonempty left factor and treat the empty word separately. The application to groups invokes the known base separation result.

## Adjudication

**Polynomial closure.** A and F located the same dependency and differed on how much to spell out. Closure under finite intersections really is used. For example, the marked product in the lifting of a cut has, on each side, an intersection of finitely many languages. The standard preservation theorem applies first to the Boolean base and then to the complements of the preceding quotienting lattice. The interleaving argument in A’s report explains why it applies to intersections. The elementary identity \(XY=\bigcup_{b\in A}(X/b)bY\) for \(\varepsilon\notin X\), with the extra summand \(Y\) otherwise, gives the unmarked product. Here \(X/b=\{w:wb\in X\}\). We made the preservation theorem explicit in §1, leaving its standard proof outside the note.

**Limits and strict inequalities.** For a fixed morphism, extract both surrounding factors as well as the selected piece. Multiplication preserves limits and the graph contains those limits. Repeating this for the second extraction preserves divisibility of the resulting bad product. The estimate for \(C\) uses \(R(u)=R(l)CR(r)\) for its contexts, so \(\rho(C)\le\rho(R(u))\) by divisibility. Strictness comes from \(F\subsetneq C=FCF\). No monotonicity of \(\rho\) under arbitrary inclusion is assumed.

**Visits.** A continuation at the same level must keep its chosen labelling. Factoring that labelling once for the entire branch ensures this. The product of two roots of the joined visit realizes each included reading by using its two included factors. At a shared root each path still uses just one branch. This justifies the maximum in §6. For the converse in §7 the chosen traversal precedes the child branches, so transitivity preserves the required child comparisons even when intervening occurrences are discarded.

**Decidability.** A fixed base permits hard-coding the finite coordinate which separates its idempotents. The parameter of uniformity is the level. When the base varies, §1 specifies the extra data, with the exact count sufficient given base separation. The nonconstructive basis in §5 witnesses the existence of a finite justification. The search in §7 uses only the finite test dependencies.


## Editorial changes

- §1 states the preservation theorem and identifies the finite family used for the separator.
- §2 identifies the factor preorder in the power monoid as Green’s \(\mathcal J\)-preorder. The strict increase proof is unchanged.
- §3 marks the choice of minimal height at fixed \(m\), the passage to identical ends as \(\ell\) increases and the common idempotent as \(m\) increases.
- §7 names the realizability theorem. A generated extension supplies all visits by transfer and §§5–6. Conversely the existing traversal argument gives a generated extension.

The power-monoid weight, statement and proof of attainment, comparison and compression, closure of premise visits, sorted ranks and finite approximations to deletion are unchanged mathematically. The terminology distinguishes shapes, tuples and labelled forests consistently. No additional mathematical construction was needed.

| Check | Frozen | Revised |
|---|---:|---:|
| A4 pages | 7 | 7 |
| TeXcount text words | 3,964 | 3,999 |
| Displayed formulas | 15 | 15 |

The [unified diff](paperman-viii.diff) applied to a copy of the frozen source reproduces the [revised source](../paperman-viii.tex) byte for byte. The preamble, font settings, spacing and margins are unchanged. The [revised PDF](../paperman-viii.pdf) compiled with latexmk and pdfLaTeX without warnings or bad boxes. Visual inspection of all seven pages confirmed the same section breaks.

## Final verification

The revised TeX, PDF and diff have SHA-256 prefixes 32db5c15, 9c858b70 and 528fcb18, respectively.

A seventh independent checker read the complete revised source and inspected the seven rendered pages before consulting the baseline, diff and report. The checker confirmed the two cut cases, divisibility through the two limits, both directions of the realizability theorem and its use in the extension query. They verified the diff, build record and references. The revision passed at the expert-note stage with no outstanding substantive objection.

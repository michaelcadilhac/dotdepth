# Paperman IX · Expert note review

[Source](../paperman-ix.tex) · [PDF](../paperman-ix.pdf)

## 13 · Direct notation for continuations

[Source](../paperman-ix-archive/13/paperman-ix.tex) · [PDF](../paperman-ix-archive/13/paperman-ix.pdf)

Only §3 changed from 12. Equality after multiplication by $x$ motivates the equations directly. The pair condition uses $D_S(\uparrow_i u)$ and the last application writes the factors at $d,h,d$ explicitly. The two variables $F,B$ in the general split allow both the unit and the common idempotent as instances. The class union $R_\alpha$ retains its distinct role.

The scientist checked the hypotheses of the split in both applications, the transfer and the bound. The student and precision reviewer found that the explicit product made the two identical ends and the choice of middle easier to follow. These were focused checks of the changes. The final build matched the reviewed rendering in text and page images, with eight pages, 4,117 text words overall and 1,109 in §3.

The role instructions were supplied directly as in 12. The precision review used the instructions of `tcs_precision` with GPT-6.3 Astra Extra High.

| File | SHA-256 |
| --- | --- |
| TeX | `6a79a5b84c6c9c773a604f1bb6895792fa238edf614e96a43af7c7946b97ee94` |
| PDF | `bfd496e70209cbcc2e2984507bf8ab2dabac73688c68b162e48ab429d11ed611` |

## 12 · Groups of equations and the union over a finite morphism class

[Source](../paperman-ix-archive/12/paperman-ix.tex) · [PDF](../paperman-ix-archive/12/paperman-ix.pdf)

Starting with 09, §3 imports the union $R_\alpha(v)$ from 11. Each equation must be solvable in $D_S(\uparrow_i v)$. Within each fixed group the pair condition is checked in the union. The answer must solve all groups simultaneously at a single $w$ with $\alpha(w)=\alpha(v)$. At the prescribed source $u$ the transfer inclusion gives $R_\alpha(u)=D_S(\uparrow_i u)$.

The scientist checked the fixed groups, the product inclusion with right context $z_j\operatorname{diag}_S(c)$, the exact induction at $d$ after a split and the transfer of the enlarged tuple to $h$. The proof retains $n\le rN\le N^2$ and the trees, attainment theorem and algorithm of 09. The auxiliary generation bounds of 11 do not enter the argument. The reminders about $\eta_n$, $\pi$ and the augmentation of $\mu$ come from 10.

The student and argument reviewer accepted the expert note. The student read pages 1–7 of the first rendering and page 8 after the first reminder was added, then rechecked the changed passages. The argument reviewer read the entire first rendering and rechecked the two local changes. Page 6 recalls what remains after $r$ deletion rounds. Page 8 specifies both properties of the finite set $F$ used in the termination argument. Only pages 6 and 8 changed in the rendered output. The scientist confirmed the threshold in §6 remains uniform in the initial finite set and the labelling.

In a full paper the readers would motivate the extra coordinate of $\mu$ earlier, explain the role of identical ends when introducing $FBF$, and show how the map in §6 replaces one term of the rank by two smaller terms. These suggestions do not change the expert note.

In a separate [blind comparison of 07–12](../paperman-ix-archive/README.md#blind-comparison-of-0712), a fresh student and argument reviewer both recommended 12 for the full paper. Their judgments concern the exposition. The scientific check above concerns the mathematics.

The agent interface accepted the installed role instructions, models and efforts directly. It did not load named profiles automatically. The writer, student and argument assignments used the instructions of `tcs_writer`, `tcs_student` and `tcs_argument` with GPT-6.3 Astra Extra High. The scientist used `tcs_scientist` with GPT-6.3 Astra Max. The build used `tcs_build` with GPT-6.2 Sol Medium.

TeXcount reports 4,158 text words, of which 1,150 are in §3. The PDF has eight pages. The final LaTeX log has no warnings or box diagnostics. The integrity check passed, and the separate builds match in extracted text and rendered pages.

| File | SHA-256 |
| --- | --- |
| TeX | `4418ef6a90bba11cc990a374742876d4ddb57e98931a21501b7909df98c67b6a` |
| PDF | `8c7df10371dc66c620002c3a57774065b6d4522b09bc4ebdc8837f19a5982168` |

## 11 · Appending one copy under a larger bound

[Source](../paperman-ix-archive/11/paperman-ix.tex) · [PDF](../paperman-ix-archive/11/paperman-ix.pdf)

This comparison candidate was built separately from 09. Section 3 restricts generation to $rN$ copies of $S$ at the whole-tree root, retaining the full sets for detached middles. Appending one permitted label raises the bound to $(r+1)N$. Deleting the old copies and restoring their labels one at a time recovers attainment with the original $N^2$ bound.

At a cut the pair condition is tested in the union $R_\alpha(v)$ over all representatives of the finite image of $v$. The scientist identified a missing diagonal factor in the draft. The final version uses $z_j\operatorname{diag}_S(c)$ as the left context for the right factor. The scientist verified the corrected argument, induction and downstream uses. Sections 4–7 match 09 exactly.

The blind comparison of 07–11 gave the student and argument reviewer different orders. The student selected 10 for a full paper and the argument reviewer selected 09. Both valued the product inclusion for $R_\alpha$, and both found the distinction between two bounds and unrestricted detached middles costly.

TeXcount gives 4,195 text words, including 1,230 in §3. The eight-page PDF passed the integrity check. An independent rebuild reproduced its text and rendered pages.

| File | SHA-256 |
| --- | --- |
| TeX | `adb7f158308ab8c81a1a573764c14f91e09bc82e91518c7292d8ef3a1aec3905` |
| PDF | `911478ed0e12fc611fb6cbaff94af86cfd779f41d911c51f2a3857eafb8ff50b` |

## Attainment at an unused level

Relative to TeX `2c3077ec…` below, §2 distributes ordinary siblings of the same level along a bidirected path of copies of their parent. A realization extends by copying the parent word and restricts by transitivity. The prepared input has at most one outgoing ordinary branch per level at each vertex. Generation and the tests still allow every normalized tree with up to $N=|K_S|$ copies per type $S$ per parent. The new paths can increase $|K_S|$.

Attainment appends one branch at an unused root level. Section 3 starts from $1p=m$ and checks the pair condition on every pair of distinct equations, separately at each word in the finite class. Distinct targets give $n\le N$. An old merge premise keeps the level free. The stronger statement about appending at an occupied level is no longer required.

Section 4 applies the same construction at the root of $q$ to moved branches at repeated levels below $j-1$. In §5 the representative $z$ supplies every new path vertex. Each receives one branch by attainment, and the block formula permits the combined branch. In §6 the source arrows can follow the longer paths without adding source vertices. The nonroot images keep their higher costs and the root path list decreases before the changed lower cost matters. Section 7 tests copied labellings and returns the original coordinates.

The scientist verified the change before integration and followed it through §7. The independent student and the adversarial proof reviewer read all eight pages of PDF `7a36452d…` and checked the revised passages in `da3c9d6f…` and the final PDF. The student requested reminders of $\eta_n$, the base quotient $\pi$ and the augmentation of $\mu$. The reviewer asked for the exact location of the new path in $q$. Pages 3, 4, 6 and 7 contain those clarifications. All three readers accepted the revised expert note.

TeXcount reports 1,086 text words in §3, previously 1,143, and 4,158 overall, previously 4,107. The PDF remains eight pages with the same typography. It passed the integrity check with no box or reference warnings in the build.

| File | SHA-256 |
| --- | --- |
| TeX | `80ce3837bb5eac9631d401b276851a9b3eed036c6e3ebcc706c4e1eb3e92981d`
| PDF | `c179c9e84cf09b9c2a55749f370bf27fee1516d28031f42fbdf9328788d0ad39` |

## Groups of equations in the proof of attainment

Only §3 changed relative to TeX `242e0c87…`. Each original request starts a group. Splitting keeps both equations in that group. Within a group two distinct equations cannot each reach the other's target, so individual solvability forces distinct targets. This bounds the number of equations by $rN$. All groups must be solved jointly. The trees, generation rules and algorithm are unchanged.

The proof auditor checked both sides of a cut, the two cases after splitting, the induction and the transfer to a common idempotent. At each word of the finite class the pair condition is checked separately with the grouping fixed. Both cross-memberships must hold at the same word for a violation. The student preferred the grouped argument and suggested introducing $n$ before the joint solution. Both reviewers accepted the resulting text. A fresh student read the eight pages in order and rechecked the revised pages 3–4.

The PDF passed the integrity check. There were no box or reference warnings. The note remains eight pages. TeXcount reports 4,107 text words, previously 4,065.

| File | SHA-256 |
| --- | --- |
| TeX | `2c3077ecf91d11c584fc2b659bc3154ac212e2a7f224fd459b1c03bd7ce21815` |
| PDF | `a3ca8ccd2a16bfaf294d9aeec204e1915f1d0f0f0a37a64305c4b41b7259f705` |

## Local compression by a single language

Relative to TeX `fac2af6d…` below, only §5 changed. For each profinite word $u$, one branch permitted at $u$ receives all branches permitted at any $v\in\overline H$, for some $H\in W_i$ with $u\in\overline H$. The proof retains the maximal failing word. The intersections $H_n$ impose just the memberships needed to deduce $u\le_i x$.

The proof auditor verified the limit argument, including persistence of membership along the increasing sequence, and checked the uniform size bound and its uses through §7. The student who compared the alternatives checked the revised pages and their dependencies. A fresh student read the eight pages in order. Both accepted the text at expert-note level. No objections remain.

The PDF passed the integrity check, with no box or reference warnings. The rendered text changed only on pages 5–6. TeXcount reports 4,065 text words, previously 4,028.

| File | SHA-256 |
| --- | --- |
| TeX | `242e0c879ef96c3d0468609bf65a232dd1d7a318d677e7c7f45bcce189d557cb` |
| PDF | `e9e2479769c79a133638b09f97c4b226e6b9c3d5a1f162d2d7eab0fe2289bcef` |

## Normalization, contextual projections and compression

The baseline is the comparison-tree revision below (TeX `aeb85154…`, PDF `32a6db21…`). The revised note normalizes by the least edge level and keeps each bidirected block intact. In §3 the original number of copies $r$ stays fixed. A set of indices on which each context reaches each target has at most $r$ members. Grouping equal targets bounds the number of simultaneous equations by $rN$. The induction still checks the bound separately at each word with the prescribed finite image.

Section 5 chooses a profinite word where local compression fails and every failure above it is equivalent to it. One list of generated trees supplies the block. Taking a smallest branch that fails to map into it ensures all its immediate ordinary continuations at the same level already map there. The uniform bound on replacement branch sizes is existential. The effective search still uses the cost inequalities.

The scientist and proof auditor checked the mathematical changes, their use in §§4–7 and the final corrections. The auditor independently reconstructed the claims before examining the revision. The student read all eight pages of PDF `bfd6f3b1…` (TeX `c8e69fae…`) and rechecked pages 2, 3, 5 and 6 of the final PDF. The final text specifies closure membership in the choice of failures, restricts both limit cases to the extracted subsequence and leaves the level-zero root untouched in the traversal. All three readers accepted the revision for the expert-note audience.

TeXcount went from 3,972 to 4,028 text words. Section 7 starts on page eight. Typography and margins are unchanged. The PDF passed the integrity check and the build had no box or reference warnings.

| File | SHA-256 |
| --- | --- |
| TeX | `fac2af6df4c94e2dfeaafa0fe3775a8cb20f51e3944b7f1691534de1434ffaf8` |
| PDF | `0425d917e3658b56432acfaf17bab1721dece33e1397bf679559a717bc66abc3` |

## Projected realizations of comparison trees

The baseline is the notation revision below (TeX `d23ba5fa…`, PDF `853a2027…`). The main theorem in §2 computes all projected realizations of an arbitrary comparison tree. Normalization begins its proof. Section 7 tests each original labelling over the augmented image and projects the accepted labellings back to the given monoid. The two single-edge queries are parallel corollaries. The covering queries use stars.

The student reconstructed the theorem from the opening, read all seven pages across revisions and checked the revised passages. The expert independently reviewed the full draft and the changes. Both accepted the articulation after the text clarified the one-edge application of attainment, the premise language in §4 and the reverse comparison for lifting.

The scientific auditor checked the scope of the new statement against the existing proof, including nonsurjective morphisms, normalization, duplicate removal, termination, projection and the corollaries. The expert and auditor requested explicit standing assumptions on the separation procedure and normalized trees. Both are now stated. The fixed-base uniformity and the extra data for varying bases remain in §1. All three reviewers checked the final §4 wording. No objections remain within this review.

The proof architecture and typesetting parameters are unchanged. TeXcount went from 3,963 to 3,972 text words. The seven-page PDF passed the integrity check. The build log had no box or reference warnings.

| File | SHA-256 |
| --- | --- |
| TeX | `aeb85154065ac3d7faeec615c73ad58fcace35011e9191035737f293dbc0370b` |
| PDF | `32a6db21ea77fac046603711a199866e01ab852c370ff4e593006de0fb5fef06` |

## Notation and aliases

The on-disk TeX initially matched the pre-integration source `363eda09…`, while the PDF matched the integrated version. The saved review files recovered the exact integrated source. Both baseline hashes match the preceding review below.

- For sets of labellings $X^r$ is Cartesian, including the empty tuple at $r=0$. Setwise products use juxtaposition. Splitting $h=hh$ gives both $D_{T^+}(h)=D_{T^+}(h)D_{T^+}(h)$ and $BB=B$ for $B=D_S(\uparrow_i h)$. Powers of individual labellings and profinite words retain their usual meaning.
- The text uses $v^{\omega-1}$ and $K_S$ directly. It drops the name of the common finite image in the limit argument, the shorthand for root cost, the repeated name for the merge output in §6 and the names of the two outside factors in the common-root calculation. The label $g$ remains in §§2–3 for the absorption identities.
- The recurring $N$ controls multiplicities. The sets $F,B$ in §3 distinguish available outside factors and permitted middles. The fixed morphism $\alpha$ must stay fixed as the refinements vary. The higher labelling $\tau_v$ and the branch $m[v]$ have different domains. The ranks $R_i$ are distinct from the round number $r$.

The student and expert independently read the baseline and compared the revised text and all seven rendered pages. Both accepted the notation. The scientific auditor checked the types, products, substitutions and affected arguments against the integrated source. The final clarification on p. 3 identifies the branches deleted at the root and the subsequence used to take limits of witnesses. All three rechecked those passages. No issue remains within this focused review.

TeXcount went from 3,944 to 3,963 text words. The layout and preamble are unchanged. The seven-page build has no box or reference warnings and passed the PDF integrity check.

| File | SHA-256 |
| --- | --- |
| TeX | `d23ba5fa0e811b15adbc47896a9315aff3c7fe366cd0c2feb8849b43fb4da523` |
| PDF | `853a2027d993425d9b41868da57ea34b18dd1b8972d888e86781675baf53b084` |

## General normalization and indexed equations

The [integration plan](../paperman-ix-integration-plan.md) was applied to TeX `363eda09…` and PDF `fc4c9f9f…`. The input may now have arbitrary sequences of levels and bidirected edges. Normalization preserves the restrictions of realizations to the original vertices. Removing identical labelled copies preserves existence for the prescribed labelling. Section 7 uses a single bidirected edge for the Boolean query.

The scientist and independent proof auditor checked the integrated revision and rechecked the corrections. The student read all seven rendered pages, reviewed the changed passages and their dependencies, and accepted the result as an expert note. The auditor and student checked the two final wording changes on pp. 3–4. No substantive objection remains open from this review.

- In §3 only immediate branches at the root have their labels in $D_S(\uparrow_i u)$ at the root word $u$. For instance, over the trivial base, $\varepsilon\le_1 a\le_2 a$ need not give $\varepsilon\le_2 a$. Recursing at the chosen parent words supplies the generated continuations used twice in §5.
- The splitting formulas distinguish a prescribed root from a detached branch with several equivalent representatives. The proof derives single attachment from simultaneous attainment. Indexed equations preserve the quadratic cap. At a cut the equations on each side are solved jointly. The merge at $h$ permits any middle in $B$, whereas transfer only gives $D_S(\uparrow_i w)\subseteq B$.
- The square bound applies to generation and the finite algorithm. Ordinary source trees in §6 retain unrestricted multiplicities. Only identically labelled repetitions among the moved branches are removed, which permits redirection of the map.

Both versions have seven A4 pages with the same preamble and merge diagram. TeXcount went from 3,987 to 3,944 text words. The final pdfLaTeX log has no box or reference warnings. The PDF passed `qpdf --check`.

| File | SHA-256 |
| --- | --- |
| TeX | `01d7091a765197fc53fe11621920c40ea20942cb15eefc72aed653ca7e434a77` |
| PDF | `341fbc82c16852c29028a61c9fb2ba10e2d2ad6bcd1e9c6f0ed0672e16743c58` |

## Lists of equations and reattachment

The [concept inventory](../paperman-ix-concepts.md) follows this revision. The [linear multiplicity bound](../paperman-ix-linear-bound.md) is a separate, independently checked alternative. Paperman IX retains the quadratic cap and the sorted path rank.

The scientific auditor checked the changes against the preceding source and verified the final clarifications. The developmental student compared all seven rendered pages of PDF `f808719a…` against the earlier version and preferred the revised arguments. An independent student read all seven pages, then checked the changes on pages 1–3, 5 and 6 of `a6a29ac6…`. Both accepted the exposition for specialists.

- Each equation must be individually solvable. Shortcuts are excluded only inside each list. The solution is joint across all lists, including singleton lists.
- Reattachment removes repeated target branches only among the moved branches. The map keeps every source copy and redirects the affected images to their retained copies.
- The theorem explicitly derives both separation and covering from either separation oracle. Section 7 is unchanged.
- The separate proof states the capacity hypothesis for its additional copy and keeps the source of the extracted bad pair a factor of the original source.

The final pdfLaTeX build produced seven A4 pages without box warnings or unresolved references. No review objection remains open.

| File | SHA-256 |
| --- | --- |
| TeX | `70bca63522f013605a9228f29c8e7a7260628c95ba0096f23e7fd8de6ebb833a` |
| PDF | `a6a29ac6d0d3609204cd055c8378d0cdd022137d5cc3c1b83d9c439cd7247932` |

## Refined hybrid

[Concept inventory](../paperman-ix-concepts.md)

The scientific reviewer checked the revised §§4–7 against the initial Paperman IX and rechecked the final changes. The student read all seven pages of PDF `5576c8cd…`, then accepted the revised passages and their uses on pages 4–7 of `abd75cf4…`. No unresolved objections remained in this review.

- The cost takes the largest branch size first. With this size fixed, the multiplicity bound leaves finitely many possible branch counts. A duplication lowers the second component. The sorted path induction is retained.
- The finite set in §5 depends on a size bound for the given labelling and the finite basis. The algorithm never computes this bound.
- The deletion threshold in §6 is uniform in the initial set and labelling for each **fixed** map. For round $r+1$ the query is tested on $E_r$. Dependencies include all candidate replacements.
- The student asked to specify that truncation keeps entire root branches and to identify the first unmatched block in each path of the initial run. Both passages were clarified.
- Sections 1–3 and the applications from “Half-levels” to the end, including the Boolean corollary, were checked against the preceding source and are unchanged. The build produced seven A4 pages without box warnings or unresolved references.

| File | SHA-256 |
| --- | --- |
| TeX | `cb8172b1314b67d10d85e2fc798fc6c50d4e02918c978ffc78f61911dcf23b67` |
| PDF | `abd75cf4ccb8be05499d38d1642c8fc6595fbaf50d23e5c82dcc40e3ab2690d0` |

## Initial Paperman IX

The supplied `paperman-trees.tex` (SHA-256 `92cab10602ae3f26c7d7af10142902a603e91973fda449d6f44dfd8a1e5c0433`) provided the baseline. The attainment proof was retained.

The auditor reconstructed the map criterion and rank descent independently, then checked the implementation in §§4–7 against §2. No unresolved implication was found in that scope.

- Only rooted queries have the stated finite enumeration of replacements. A detached branch can map into arbitrarily long chains. Between branches of the same level the parent is omitted and vertex levels are inherited.
- In §6 paths lie in the ordinary source tree and costs are evaluated at their images. The root contributes a term before sorting. The ordinary source can have arbitrary multiplicities because generation and spelling are evaluated only on the target.
- The Boolean corollary uses the same decision procedure for trees. Project away the auxiliary source, including for covering. This makes no claim of an oracle reduction to half-level separation alone.

The independent student read all seven pages of PDF `69216e09…`, then checked the clarifications in `df11276e…`. Both readers requested explicit scope for the finite search and arbitrary right contexts in §6. The student checked the final deletion rule on page 7 and accepted the note for the expert audience.

The final pdfLaTeX build produced seven A4 pages without unresolved references or box warnings.

| Final file | SHA-256 |
| --- | --- |
| TeX | `e7e38f7b3c28bb2f3c3cbdc316e52587de5f1b7783d4c2c23ad4a095dc78af85` |
| PDF | `52c889fd776f93717fab83da030adbab74cd84df55b0a53021f69a44a28cbb64` |

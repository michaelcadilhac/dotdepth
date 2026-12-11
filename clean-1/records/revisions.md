# Revisions and review

The source for the rewrite is the clarified Markdown from dotdepth commit `d9c43b4`. The [earlier audit](audit.md) identifies its own inputs by hash. It predates those clarifications and the rewrite. The [project brief](../brief.md) specifies the writing and review process.

## Inputs

    d70cce0c2db6395aff08df4b07b9787d1a4190f63af4504b126200f7fe260e89  records/insertion-quotient-proof.md
    43df34e5655036d2863cc53764fab95da9ffb8d0ca14e1db4b4acb88bf9d52bd  ../src/main.tex

## Revision 1

The [source](v1/main.tex) and [PDF](v1/main.pdf) are identified by [SHA-256 checksums](v1/SHA256SUMS). The 13-page file compiled with pdfLaTeX and Biber. The coordinator inspected the rendered pages and checked cross-references. The scientist checked the source against the continuing record. The reviewer and fresh student received the same frozen manuscript independently. The student had no earlier drafts, discussion or project notes.

The [student](../reviews/student-v1.md) and [referee](../reviews/reviewer-v1.md) both requested revision. The [scientist](science.md) identified the same missing premise at the insertion step. The original v1 PDF is retained with its two malformed DOI links for reproducibility.

The coordinator checked the numerical level conventions against [Place, Theorem 3.7 and Corollaries 3.9 and 3.11](https://lmcs.episciences.org/4978/pdf) and [Place and Zeitoun, Theorem 8](https://www.labri.fr/perso/zeitoun/research/pdf/2019_sep_group_hierarchies.pdf). These results concern both covering and separation. The manuscript's main assertion concerns separation. The finite forest bound is stated by [Kufleitner](https://arxiv.org/abs/0710.5130).

## Revision 2

The [source](v2/main.tex) and [PDF](v2/main.pdf) are identified by [SHA-256 checksums](v2/SHA256SUMS). The build produced 14 pages without unresolved references, missing characters or overfull boxes. The coordinator checked the rendered pages and PDF link destinations. The [scientist](science.md) checked the complete revision and found no remaining scientific objection.

### Issues raised on revision 1

The first two reports give the precise original passages and counterexamples. Locations below are in revision 2.

| Objection | Implemented change |
| --- | --- |
| Student 1–2, referee 1–2. The abstract assumes the reader knows the base, the operation and the order, and leaves out empty blocks. | Lines 40–65 give the quantifier convention, construction of each class, and eventual truth of tests. |
| Student 3, referee 2. The overview lacked an insertion and an explanation of what is counted. | Lines 161–250 use a unary parity example, count distinguishable products and explain how a fixed finite observation survives a change of source. |
| Referee 3. Complementation and Boolean closure were conflated. | Lines 252–272 distinguish agreement from reversal and retain the original base comparison. |
| Student 4, referee 4, scientist S13. A witness choice assumed soundness without stating it. | Lines 754–758 make the choice conditional on soundness. |
| Referee 5. The finite family alone was an insufficient account of the contribution. | Lines 274–302 distinguish earlier covering results, the separation conclusion, and the common-source construction. |
| Referee local comments on unused terminology and the change of alphabet. | Section III gives the coordinate description. Section VIII states the conditional application under inverse morphisms. |
| Referee local comments on types, certificates and initial relations. | Sections IV–V specify the generated entries, products of individual blocks, what a certificate certifies and the common literal table in the parity example. |
| Referee local comments on projected traces and scope. | Sections VII–IX test identity in the projection and restrict simultaneous separation to recognized inputs. |
| Scientist and referee on the concluding question. | Section X distinguishes the finite list from the unbounded search and asks about the size of the ordered recognizing monoid. |
| Referee on malformed DOI targets. | The local bibliography now stores bare DOIs. The rendered links have a single DOI resolver prefix. |

The [referee](../reviews/reviewer-v2.md) approved revision 2, closing the revision 1 objections. The [fresh student](../reviews/student-v2.md) could follow the formal proof and requested three further explanations in the opening. In particular, a finite state need not recover the exact upper images of an individual representative. The distinction must be made at the first description of the output.

## Revision 3

The [source](v3/main.tex) and [PDF](v3/main.pdf) are identified by [SHA-256 checksums](v3/SHA256SUMS). The build produced 15 pages. All rendered pages were inspected. The [scientist](science.md) checked the changes against revision 2.

| Revision 2 student objection | Revision 3 implementation |
| --- | --- |
| 1. What does a group recognize, and which images does the finite output give? | The abstract describes the accepting subset, the extra tests and the existential question for each original value and set of original values. The introduction defines the morphism, its extension and regular tests. |
| 2. What do the initial records contain and why does a cover suffice? | Lines 238–312 give the initial pairs and their product, the inclusions linking upper images to the covering language and the record, and the limit argument recovering that record at the specified source. The overview also explains rebuilding after growth. |
| 3. Which source keeps which requirement as the comparison reverses? | Lines 314–352 distinguish the level of the comparison from that of the requested record, then explain the repeated request and the separate powering step. |

The wording in the parity example and the observer indices in the first-level test were also clarified. The mathematical construction is unchanged.

The [referee](../reviews/reviewer-v3.md) rechecked the changes and affected dependencies against the complete review of revision 2 and approved them. The [new student](../reviews/student-v3.md) read revision 3 from the beginning in isolation and found no unresolved barrier. The referee noted that Theorem 2 crosses a page boundary. No copy-editor pass was requested. The delivered source and PDF match revision 3. The review records document independent readings, not external peer review or formal verification.

## Reorganization after revision 3

The previous manuscript and its acceptance reports are preserved above. The author requested a complete argument for the logical hierarchy before the extension to groups. The scientist approved a direct table of realized observer values and labels for the trivial base. The finite calculation must use a joint observer for the rejection test. For the extended case the comparison and the rejection test both require the identity projection. The [scientific record](science.md) documents the corresponding proofs.

## Revision 4

The [source](v4/main.tex) and [PDF](v4/main.pdf) match the [revision 4 checksums](v4/SHA256SUMS). The complete manuscript builds to 17 pages. The coordinator inspected the page renderings and the final compilation log. As a dependency check, the coordinator separately compiled just Sections I–IX followed by the bibliography. The 14-page test build had no unresolved references. No label from Sections X–XI is referenced in the preceding proof.

The [scientist](science.md) checked the complete revision against the arguments in S18 and approved the implementation in S19. Section VII evaluates terms by finite occurrence tables, Section VIII constructs the quotient, and Section IX completes the proof for quantifier alternation. Section X introduces group languages, proves the enlarged comparison and gap tests, and explains exactly where they replace the earlier steps.

The [independent referee](../reviews/reviewer-v4.md) approved the complete revision, and a [new student](../reviews/student-v4.md) found no unresolved barriers in a sequential reading. There are no blocking objections. The referee suggested two optional wording refinements and observed that the last page holds two references. The student suggested announcing the group result earlier. We retained the requested separation of topics and signposted the extension in the README. The review covers the full manuscript. The separate logic-only PDF is an extract compiled from the identical source through Section IX with the bibliography appended.

## Revision 5

The [source](v5/main.tex), [article](v5/main.pdf) and [logical proof](v5/logic-only.pdf) match the [frozen files](v5/SHA256SUMS). The scientist verified the six changes in S20 and S22 of the [continuing record](science.md). The two starting cases remain explicit.

| Location | What changed |
| --- | --- |
| Introduction, III–V | A label has a source. Its occurrence after a given number of rounds is a separate assertion. The enlarged set is identified by its coordinate. |
| IV–V | The product equality for downsets expresses multiplication and cuts. The ordinary relational image replaces the rating. The initial inclusions explain exactly what the cover must achieve. |
| VI | The finite descriptions used by the algorithm now start at a morphism. Its codomain need not be its image. The proof for general generating relations is retained. |
| VI–VII | Finite expressions and the cut-preservation proof follow the semantic theorem. The extra morphism coordinate is attached where the comparison reverses. |
| VII, X | The reverse query uses the principal downset of the full observed label. Only the new coordinate is weakened. |
| X | The automaton retains old edges and adds empty-word edges. The proof uses all finite joint projections. Each comparison still uses the complete prefix. |

Both builds passed without unresolved references or overfull boxes. The logical extract matches Sections I–IX. The coordinator checked the rendered pages of both builds.

The [referee](../reviews/reviewer-v5.md) approved the complete text. The [fresh student](../reviews/student-v5.md) identified a single reading barrier in the overview. Lines 306–308 changed a middle image into a pair without showing what the second coordinate represented. Revision 6 addresses that transition directly.

## Revision 6

The [article](v6/main.pdf), [logical proof](v6/logic-only.pdf) and [source](v6/main.tex) are identified by the [checksums](v6/SHA256SUMS). The [scientific record](science.md) gives the arguments in S21 and checks the implementation and its dependencies in S23.

| Location | Revision and check |
| --- | --- |
| Introduction | The image of the middle word stays fixed. Each member of the new set must occur at some word above that same middle word. A subsequent comparison can ask for the entire label. The text distinguishes the two idempotent values used in powering. |
| IV, depth | Left multiplication maps the old set of right products onto the new one. Equality of their sizes would give a permutation with a strictly increasing orbit. |
| V, finite cover | Choose a deeper interval whose right endpoint is as early as possible. Its certificate must have the original product of first coordinates. A single tree handles the preceding prefix. This is an existence argument, so the algorithm need not recognize certificates. |
| VII, termination | One predicate on rounds replaces the indexed predicates on lists. A lexicographic induction counts only the outer rounds of a list with a fixed bound on outer indices. Structural induction then proves the premise for every finite expression. |
| X, termination | The trace procedure uses the same moves. Its proof now invokes the new termination lemma directly. |

The coordinator checked the page renderings, references and exact agreement between the standalone source and Sections I–IX. The complete article is 17 pages and the standalone proof is 14. The revisions reduce the vocabulary and the number of proof cases. They do not reduce the page count.

The [independent referee](../reviews/reviewer-v6.md) approved the complete revision and both builds. A [new student](../reviews/student-v6.md) read the full text sequentially and found no unresolved barriers. The student suggested an optional reminder about combining several middle images in the overview. The body supplies the argument. Neither assessment required another change.

### Articulation grades

The same four graders independently compared the actual sources of the three frozen revisions. Scores are out of ten and concern exposition only.

| Grader | v4 | v5 | v6 |
| --- | ---: | ---: | ---: |
| next_round_architect | 9.5 | 9.8 | 10 |
| ten_point_architect | 10 | 10 | 10 |
| essence_assessment | 9.7 | 9.9 | 10 |
| next_essence | 9.8 | 9.9 | 10 |

All four judged that both passes preserved or improved the exposition. Two optional suggestions concerned the forest argument. One was to repeat the finite pair used for the tree, the other to repeat that the proof chooses an interval existentially. The proof and algorithm already give those details separately. The graded source is unchanged.

## Revision 7

The [source](v7/main.tex), [article](v7/main.pdf) and [logical proof](v7/logic-only.pdf) are identified by the [checksums](v7/SHA256SUMS). Section V assigns height to a construction of a language. Section VI proves that the relations obtained by iterated insertion are effectively closed under the operation of adjoining sets of labels available above the same word. The input includes the starting morphisms and the nested sequences of rounds. The enumeration arguments in Sections VIII and X construct automata by the operations defining the hierarchy. These were the three meanings formerly assigned to “expression.” The title and structure of the main result are unchanged.

The previous reviews missed this ambiguity. The next pass explicitly checks whether a word changes meaning, whether a single object has acquired several names and whether eliminating an intermediate object would shorten the argument. Fresh student reviews stay isolated from this discussion.

The [scientist](science.md#s25--frozen-implementation-v7) checked the revised argument. The [student](../reviews/student-v7.md) read the complete manuscript and reported no unresolved difficulty. The [referee](../reviews/reviewer-v7.md) approved the changes and pointed out an ambiguous reference to “their table” in Section VII. The occurrence table belongs to the resulting relation. The complete and standalone PDFs have 17 and 14 pages respectively.

## Revision 8

The [source](v8/main.tex), [article](v8/main.pdf) and [standalone proof](v8/logic-only.pdf) are identified by the [checksums](v8/SHA256SUMS). The writer and proof reviewers used the three meanings of “expression” as a concrete example of what earlier reviews had missed. The new student received the manuscript without that briefing.

| Where | What changed |
| --- | --- |
| Throughout | A finite morphism and its fibres no longer acquire the additional names “observer” and “cell.” The text distinguishes pairs in a relation from entries in a finite table, and insertions from pairs already present. Section VII specifies whose table to compute after reversing a request. |
| V and VIII | A single compact set of words with prescribed finite data suffices. Powering a witness realizes a strict enlargement. Different witnesses can be multiplied because the common finite value is idempotent. The algorithm checks containment at depth \(d\) and, for a strict enlargement, occurrence of the combined label at depth \(d+1\). This can require the table of \(Q_b\) on the first backwards step. |
| VI | A cut of a finite product falls in a factor. Cutting an insertion leaves one copy intact. Passing to limits gives the general case without defining an auxiliary submonoid. |
| X | Each regular language \(B_{c,r}\) meets the same group languages as the corresponding compact set of witnesses, interpreted in the profinite space. The proof fixes one language and uses its syntactic group. This removes the compact group construction and the name “trace.” Agreement with the empty word is checked inside this computation. The algorithm of Section VIII then applies unchanged. |

The separate checks of the gap argument and of the group invariant both passed. The latter uses inseparability from the empty word. It does not assume that the representing regular language contains a finite word agreeing with the empty word on every group language. The complete PDF has 17 pages and the standalone PDF has 14. The coordinator checked page renderings, build logs, checksums, agreement of Sections I–IX in both sources and the absence of references from these sections into the extension.

The [scientist](science.md#s27--frozen-implementation-v8), [referee](../reviews/reviewer-v8.md) and [new student](../reviews/student-v8.md) accepted the revision. The referee and graders identified further local changes, especially the reuse of “insertion” in the argument about lists. The previous [choice of gap languages](v7/main.tex) remains available for comparison. It can avoid computing the terminal occurrence table when constructing the expansion. No running-time improvement is claimed for the uniform procedure.

## Revision 9

The final pass reserves “insertion” for the mathematical operation. In the termination proof one adds rounds to a list. The candidate recognizer is now \(\kappa\), leaving \(\alpha\) for the initialization of the algorithm. At the first readout in Section VII the text states that the expansion may use that same terminal table. The proof of cuts explicitly keeps both factors when weakening the label, and identifies the approximating products as products of generating pairs. The unused conclusion about marked cuts has been removed. The argument for marked concatenation remains in Section II.

In Section X compact separation now applies directly to the empty word and the compact witness set. The computation still preserves intersections with every group language, as required for products. There is no need to deduce a statement about every equivalence class first.

The [source](v9/main.tex), [article](v9/main.pdf) and [standalone proof](v9/logic-only.pdf) are identified by the [checksums](v9/SHA256SUMS). Both builds completed without warnings. The page counts remain 17 and 14. The coordinator checked the rendered pages and verified that the standalone source agrees with the first nine sections and contains no cross-references to the extension.

The [scientist](science.md#s28--frozen-implementation-v9) and [referee](../reviews/reviewer-v9.md) checked the changes and their consequences. Both approved. The [fresh student](../reviews/student-v9.md) read the complete manuscript sequentially and found no unresolved barrier.

### Articulation grades after the terminology review

The four graders reread v6 after the author pointed out the ambiguity of “expression.” Their reassessments of v6 are lower than the original grades recorded above. Each grader compared the actual v6, v7 and v8 manuscripts, then graded the final changes from v8 to v9. These scores assess exposition. The scientific review is separate.

| Grader | v6 reassessed | v7 | v8 | v9 |
| --- | ---: | ---: | ---: | ---: |
| next_round_architect | 9.3 | 9.6 | 9.8 | 10 |
| ten_point_architect | 9.0 | 9.5 | 9.5 | 10 |
| essence_assessment | 9.4 | 9.7 | 9.8 | 10 |
| next_essence | 9.6 | 9.8 | 9.9 | 10 |

All four identified the two uses of “insertion” in v8. All four agreed that the final revision addressed their objections. The earlier procedure for avoiding the terminal table remains in [revision 7](v7/main.pdf).

## Revision 10

The [source](v10/main.tex) uses “preimage” throughout, giving the inverse-image notation where needed. Both [PDFs](v10/SHA256SUMS) were rebuilt and checked. The independent grades above apply to revision 9.

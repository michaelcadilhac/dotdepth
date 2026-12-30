# Full-paper assessment of v42

[Fixed PDF](../../versions/v42/paper.pdf) · [Source](../../versions/v42/paper.tex) · [Structure and rationale](structure-v42.md) · [Numbering and length](references-v42.md) · [Scientific assessment](../../science/check-v42.md)

The [previous full paper](../../versions/v41/) retains its PDF, source, brief, scientific notes and reviews. The architect first reconstructed the argument from the statements, then compared it with the proofs. The scientist and simplifier checked the dependency changes. One writer implemented them.

## Science and independent review

The scientist compared the entire revision with v41 and checked the six appendix sections against the uses in §§2–7. The mathematics passed. Two clarifications concern the scope of Corollary 4.3 on p. 8 and which part of the proof of Lemma 5.5 is needed on p. 19.

The independent adversarial reviewer read the 3,122 source lines and inspected the 32 pages, including Appendix A. No missing proof step or blocking citation problem was found. Theorem 4.12 is completed by Proposition 6.3 on p. 26 independently of the computation in §5. Lemmas 6.7 and 6.8 use the smaller induction parameter and the zero case is covered. The reviewer checked all 34 formal results, four definitions and three examples and suggested specifying the closure conditions on the base in the abstract. The reviewer worked from the fixed text. Earlier drafts, prior assessments and external publications were outside this independent reading.

## Build and navigation

The full latexmk build has 32 pages. The separate builds starting at the Introduction and Preliminaries have 31 and 27 pages. All three final logs are clear of warnings, undefined references and bad boxes. The coordinator checked the first page at reading size and the layout of the full set of page renderings. A provisional build placed the References link one page early. The frozen copy has all 34 printed contents entries on p. 1 and each printed heading matches its link and page number. The six individual parts of Appendix A have PDF bookmarks and direct links from §2.

All 40 bookmarks match their pages. All 41 statement headings match their PDF destinations. The 66 labels have distinct targets and all 235 source references resolve, including 175 references to formal statements. The checks include 21 citation uses, 13 bibliography entries, text extraction and the PDF structure. The source and PDF for v13 and v27 match their archived counterparts. All v41 labels are retained.

## Independent student

The student received only the fixed manuscript, the audience and the reading instructions. The reading followed the single column from p. 1 through p. 32 using the source to check formulas. The student raised the first two questions before consulting the scientist. The response arrived after p. 7. The student kept those questions open and checked the written explanations in the later sections.

The initial verdict was **revision needed**. The base of dot-depth could not be inferred from the name on p. 1. On p. 5 the word “available” left open which of two requirements on the child tuple had to hold. The student also asked how a single attachment gives an equation and what stops a split from introducing a possible step to a later target. The proof itself supplied the explanations on pp. 21–23. They need to be intelligible on first reading the overview.

The student's examples and checks in order were as follows.

* On pp. 1–5, inserting a letter in \(a\) rules out existential separation in one direction. The two ways of ending the word give the two marked products. The even and odd examples pass the same base tests in the limit. The words \(ab,ba\) have matching finite images yet the two order tests rule out a common witness. Repetition leaves an interior copy unmarked.
* On pp. 6–11, a singleton rejects the tail of the factorial sequence. Finite lists of coordinates, regular tests and their preimages lead to simultaneous extraction. The student followed the distinction between a doubled edge and separate edges and the treatment of empty words in the comparison with Place.
* On pp. 11–16, the student identified the role of the two flanks in splitting, reconstructed why one doubled edge cannot give the same tuple as two single edges in Example 4.14, and located the outstanding inclusion of Theorem 4.12.
* On pp. 16–21, the student tracked the two recursive outputs, the decrease in levels, the changed middle with the same premise, the rotation in the power calculation and the unreplaced suffix. Example 5.6 distinguishes membership in the recognizable set from exact realization. Forgetting the extra component recovers the required separation test.
* On pp. 21–26, taking the outer set to be the unit alone explains why a nonunit middle can require two copies. The finite and cofinite example motivates precision. The smaller-sum induction justifies the step for \(r>n\). The student checked the decomposition into boundedly many blocks, the use of the coarser quotient for idempotents, the return to the prescribed root and the single-equation conclusion.
* On pp. 26–32, the student followed idempotent lifting, exact counting, group bases, separation on atoms, the content argument and the semilinear representation. Appendix A supplies the preliminary proofs without assuming topology.

The reader requested reminders for the half-level notation on pp. 8, 20 and 24 and the merge position on p. 17. Other suggestions concerned the descriptions of the two further bases on p. 3, the base quotient and enlarged morphism on pp. 16–19, and the scope of the power identities on p. 32. The last sentence should specify continuity and commutation with morphisms for the successor power. No assumption of idempotence for that power is justified in general.

## Language review

After the scientific and student readings, a language editor with a fresh context checked the complete source and the text of all 32 pages. The editor used the authors' presentation of the opening question and the passage on convergence as samples of their voice. The questions introducing the two-block description and the factorial limit invite the reader to work out a useful step. Keep both.

The editor found no blocking idiom issue. Five local changes were recommended. Ask whether some sentence exists, put the universal quantifiers before the syntactic equivalence, identify the two images in Example 3.3, display the extra power as a factor of the base image, and allow the distinguishing word context in Proposition 7.2 to depend on the other syntactic value. The last point agrees with A.5. None of these changes requires a new mathematical input.

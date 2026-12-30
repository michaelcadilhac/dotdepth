# The introduction and algorithms in v67

[Paper](../../versions/v67/paper.pdf) · [Source](../../versions/v67/paper.tex) · [Architecture](architecture-v66.md) · [Review of v66](algorithms-v66.md) · [Scientific recheck](../../science/algorithms-v67.md) · [Length and references](references-v67.md#length)

## Scope and changes

Version 67 keeps the mathematical results, hypotheses, proof order and both algorithms of v66. We checked the original [v65 archive](../../versions/v65/) by hash. The two former introductory subsections now make up §2, “Overview of the proof”. Their titles give the two tasks, passing from pairs to trees and generating tuples by merging copies of a subtree. Theorem 1.1 is in §1. Consequences and Related work follow as separate paragraphs. Section 3 starts the definitions afresh. The proof of Theorem 1.1 in §4.3 still uses the single edge of Theorem 4.4.

* The abstract identifies the quantifier alternation hierarchy. The finite-index hypothesis has a link to §1. The authors’ [abstract convention](../../PROJECT-BRIEF.md#voice-of-the-paper) puts the definition in the body.
* The introduction explains why the distinguishing languages can be fixed and specifies separation by the trivial base. For Place’s trees it explains the depth bound and why a set of labelled child subtrees suffices. It distinguishes the observation preceding [§IV.A](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=5) from the example of a common witness in [Figure 6](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=6).
* Section 2.2 explains how the products \(rvh\) and \(rzh\) recover the merge, and connects the finite generation of the image to the substitution for a requested tuple. It now specifies which multiplicities are fixed and how the induction on the height of Simon’s bracketings applies to a long product. One idempotent works for the entire class, with equality required only in the coarser quotient. The finite number of pieces bounds the number of blocks before passing to a limit.
* Section 6.2 constructs \(S'\) before explaining the order of the pair. Algorithm 1 appears on p. 19 just before the termination argument. Algorithm 2 on p. 24 ends the application to automata. The loop over pairs \((p,m)\), with \(p^2=p\), saves one level of indentation. The return value in Trace uses a regular expression for sequences with product \(t\), including the empty sequence for the identity. Local variables stay in the pseudocode.

## Rechecks and decisions

The architect verified the link between Theorems 1.1 and 4.4, both parts of the overview and the proof of termination including Merges on the same tree. The two algorithms make it possible to find the recursive computation and then see how it decides the input problem. One suggested improvement was to announce the bound on the number of copies on p. 6, before justifying it on p. 7.

The developmental student found all three concerns from v66 resolved. The finite choice of languages, finiteness of the candidate trees and construction of \(S'\) are explained where needed. Both printed algorithms have clear loop scope, inputs and outputs, including the projection in Algorithm 2. Pages 18, 20 and 22–23 identify both assertions of the joint induction and its conclusion.

The scientist found no new proof obligation. The simplifier checked the two sections of the overview and the algorithm section against v65. One could compute the image by constructing all traces and testing emptiness. Direct generation of the submonoid avoids this expense for an image call. Distinct premises for one output must survive. A middle and position witnessing a triple can be recovered existentially in the proof. We will replace the implicit projection in Image by “the first entries of the triples” and allow any contributing letter or merge at each occurrence in the overview.

The adversarial reviewer checked the complete source diff and every change and dependency against the full reading of v66, and inspected all 37 pages and their transitions. The objections concerning the attribution and factorization were resolved. The reviewer recommended keeping the third condition of Corollary 5.3 with the first two.

The language editor checked the changes and rendered pp. 1–7, 10–11, 18–24 and 32–34. The introduction, recovery of a merge, two algorithms and §4.1 restatement now read coherently. The editor recommended distinguishing the factors from their roots when forming pieces in §2.2. With independent choices of words at different occurrences of a tuple, the resulting concatenations themselves form the trace.

## Independent student

A fresh student read the fixed v67 source and all 37 rendered pages in order, including both appendices, with only the audience and the three writing and reading guides. The reader could follow the finite-coordinate arguments with no prior topology, the two-position example, the strict inclusion of the set of roots in its approximation, the pseudocode, termination, §6.4 and the applications. The student found three barriers and withheld approval pending a local check.

1. Page 1 gives the name of the finiteness hypothesis without an instance. Section 1 defines it and was clear in the reading. Given the authors’ preference to leave the definition there, the student agreed that naming all finite bases as a special case in the abstract would suffice.
2. Page 6 asks for one quotient working for finitely many multiplicities without first stating why that range is finite. Announce the bound by the number of child tuples before the argument on p. 7. Also recall closure under quotients when replacing a copy inside one factor.
3. Page 7 excludes \(x_i p=y_j\) throughout a quotient class. After splitting an equation only the corresponding exclusion in \(F\) survives. The student located the exact distinction in the proof of Lemma 7.8. The outer induction gives Proposition 7.3 at the single root \(v\). Name that proposition and state the scope at the split. The scientist confirmed these implications before the edit.

These changes explain the same implications in their original order. A focused rendered recheck by the same reader is appropriate.

## Typesetting and verification

Both algorithms use the same type size as the surrounding argument. The functions are separated by white space, and the indentation shows which returns leave a loop and which operations are conditional. We checked the two pages at reading size and the reflow across all 37 pages. Lemma 6.5 now fits on p. 21. The conclusion ends in one paragraph above the references on p. 33. Appendix A starts on p. 34.

The latexmk build produced no unresolved references, missing glyphs or box warnings. The PDF passed qpdf. All 35 printed contents entries led to the matching headings. The PDF has all 41 section and subsection bookmarks, including the six additional ones in Appendix A. There are 73 labels, 303 uses of references and 34 citation occurrences for 18 bibliography entries. All 41 formal statements and both algorithms have references. We also built a copy without the abstract, then one starting at Preliminaries using only the printed number of Theorem 1.1 in place of links to the removed theorem. No earlier section was otherwise needed to resolve a reference. These build checks supplement the readings.

At the same page size and typesetting, v65 has 35 pages and v67 has 37. The [comparison](references-v67.md#length) counts whitespace-separated source fields, including mathematics and markup. The introduction and overview together grew by 534 fields. The algorithm section grew by 291 fields, including 315 in the two algorithm environments.

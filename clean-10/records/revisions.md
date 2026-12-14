# Revisions of the two arguments

These patches compare expanded LaTeX sources. For each paper, expand the lines of the form `\input{common/...}` by the contents of the corresponding TeX file, leaving the input of `define.orgtex` alone. The numbered reviews start with the two manuscripts at A. The later readings check changes in context under the [student scope rule](../harness/STUDENT.md). Each student's first reading was independent and covered one entire manuscript. The mathematical referee, James and the joint Blondin–Pérez reader each read both manuscripts. There was no separate typesetting pass.

## A · Two complete manuscripts

[Counter](a-counter.patch) and [upper/lower](a-upper-lower.patch) relative to clean-9 E. The upper/lower version dropped the conditional for the abridged edition. The counter version replaces the upper computation and convergence argument with the intrinsic stopping rule, its proof and its adaptation to neutral witnesses. The deletion proof and the greatest-set theorem are shared. The first draft of the cyclic example attempted to illustrate a return at a cutoff where no first choice remained.

## B · Which inputs remain possible?

[Counter](b-counter.patch) and [upper/lower](b-upper-lower.patch) relative to A. Both papers state what a single witness gives, explain the role of a set of tuples in the reversed comparison and restore notation on returning to the general theorem and the group extension. The overview now specifies where to search for the last short interval in the forest argument. The introduction points to the full proof of the correspondence with sentences under the paper's convention for the empty word.

The counter proof distinguishes a decreasing number of right products from the actual count of distinct unresolved input sets. In Example 14 all nonidentity powers can be inserted at the unit at depth three. Multiplying on both sides by the available idempotent gives its required output, so the example ends there. Example 22 displays the return to a saved row in the letter-set monoid. The cost bound specifies the tables charged for the stopping test. The proof for group languages states the stronger requirement about transitions.

The upper/lower proof spells out projection from a single refined image, simultaneous exclusion of all false pairs, and the dependence of the witnessing tuple on the comparison.

## C · Reminders at first use

[Counter](c-counter.patch) and [upper/lower](c-upper-lower.patch) relative to B. The abstract names insertion at its first occurrence. Section 3 recalls the two components of the desired pair in the sentence that reintroduces it. The counter version recalls which set is enlarged in the cyclic example and how the pairs and the projection are read in Section 7. The proofs and order of presentation are unchanged from B.

## D · Final abstracts

[Counter](d-counter.patch) and [upper/lower](d-upper-lower.patch) relative to C. In the shared abstract the variable for a member of the set is now \(r\). The image to insert is \(m\). James and Blondin–Pérez independently suggested this distinction. The extracted text in both PDFs agrees with C apart from these two occurrences in the abstract.

The [file checksums](current.sha256) cover both delivered manuscripts, their shared sources and build inputs. The preceding manifests record each edition at the time of review. Replaying the patches from clean-9 E reproduces both final expanded sources.

## E · Explicit algorithms and a separate cost analysis

[Counter](e-counter.patch) and [upper/lower](e-upper-lower.patch) relative to D. Algorithm 1 appears on page 15 of the counter paper and page 16 of the upper/lower paper. Lines 1–15 come from [one shared source](../common/table-steps.tex). In particular, above level one the same tuple supplies both the middle and the idempotent input. The latter need not have been obtained separately. The finite tables retain their depth superscripts throughout.

In the counter version the search restores the row for the middle and retains the decremented row for use in later calls. The output takes subsets separately for each depth-one tuple. Appendix A on pages 34–35 contains the optional level-one check, the example showing its effect, the adaptation to group languages and the cost of one stopping test. In the other version the algorithm takes all the images above one refined image before projecting. It returns when the two bounds agree.

I checked both algorithms against the rules in the text, compared theorem, lemma, proposition, example and proof counts with D, replayed both patches and ran the two finite example scripts. Both PDFs passed qpdf checks and have resolved references. The independent assessments in the review folder apply through D. No new independent reading was commissioned for E.

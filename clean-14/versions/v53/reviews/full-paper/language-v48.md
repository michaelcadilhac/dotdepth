# Wording in v48

[PDF](../../versions/v48/paper.pdf) · [LaTeX](../../versions/v48/paper.tex) · [Authorial convention](../../PROJECT-BRIEF.md#notation-and-diction) · [v47 archive](../../versions/v47/) · [Previous scientific check](../../science/overview-v47.md)

The authors asked to remove “prescribed” and all derivatives of “prescribe” throughout the paper. The v47 source contained the adjective 23 times and the verb once. Two headings also appeared in the table of contents, giving 26 occurrences in the PDF.

## Revisions in context

- The abstract explains the order of the two operations. Section 1.1 asks whether a given sequence of letters occurs in a word, possibly with gaps. In §1.2 the product of the two witnesses can have the same image as \(h\) without equalling \(h\). In §1.3 the factorization witnesses membership in the marked product.
- In Lemma 3.7 the image at each vertex is fixed before the quantifier over ranks. The same images must occur in the realization.
- Section 4 and §4.5 use “at a fixed root”, as do the titles of Definition 4.4 and Lemma 4.5. This distinguishes the task from finding the image over all roots in §5.1. Section 4.4 makes clear that any cut of the limit can be approximated along a subsequence.
- Section 6.2 explains how fixing the product can leave a choice of entry. At each use of the split, the proof identifies the middle chosen for that split. Section 6.3 refers directly to the root \(u\) to which the solution transfers.
- In the proof of Proposition 7.2, the local letter \(c\) names the value of the syntactic coordinate whose preimage is under consideration.

## Language editor’s verdict

**Approved.** An independent TCS-writing language editor compared the 19 groups of changes with v47 and read them in context on pp. 1, 3–5, 11–13, 15–16, 22–26 and 28. The editor used the authors’ introduction and preliminary material as voice samples. The editor recommended one further change. In the abstract, the proximity of “alternate … with” and “between … and” made it easy to group the operations incorrectly. The writer adopted the revised sentence.

> We take finite unions of concatenations with specified letters between successive factors, then Boolean combinations, and repeat.

The editor rechecked the final abstract in the source and on p. 1. Pages 2–33 retained the same text as the reviewed copy. No wording or mathematical-meaning objection remains in the changed passages. This was a focused language review. No new scientific audit or full student reading was undertaken.

## Checks

Both versions have 33 pages under identical formatting. The source, extracted PDF text, contents, bookmarks and metadata are free of all three excluded word families. The environment sequence, 58 unnumbered displays, labels, citation and reference sequences, and bibliography agree with v47. All 41 numbered statements have references. All 34 printed contents entries fit on page one and their links reach the matching headings. The 40 bookmarks retain their destinations. The full latexmk build and the builds omitting the abstract and the entire introduction respectively passed without warnings. The PDF passed qpdf.

The archived v47 source, PDF, brief, science and reviews were checked against the 182 file hashes taken before editing. The final v48 source and PDF match the copies checked by the editor.

- Source SHA-256 `c52b5c078ceb0a121580f08f18c811f2da7d8f24a207ad8146c18ae841d542f0`
- PDF SHA-256 `26e60ff9f29fff7fa54daf42670816025ba47abc66912486518d4fede32ac2be`

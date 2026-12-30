# Reading the paper from its contents

[Previous source](../../versions/v37/paper.tex) · [Previous PDF](../../versions/v37/paper.pdf) · [Previous full-paper readings](readings-v37.md) · [Scientific check](../../science/check-v37.md)

The author requested a first-page table of contents immediately after the abstract and asked which paragraph headings should carry more of the mathematical structure. The author also asked for a substantially less technical abstract. The previous manuscript had no printed contents. The v37 title, section, subsection and paragraph headings were extracted in order, with source line numbers. A fresh architect, simplifier and developmental student each reported on this list in isolation before consulting the text. None received prior assessments.

## Findings from titles alone

* **Architect.** It was possible to infer the route from pairs to trees, generation, computation and applications. The direction of the transfer, the answer certified by the witnesses, what is shared and what is attained remained unclear. The proof of attainment first appeared in a heading after the algorithm seemed to have finished.
* **Simplifier.** The transition from §2 to §3 did not say why the union over all roots matters. The recursive calls and merge outputs named the operations but omitted the goal of the comparison. The last heading of §4 obscured the use of factorization forests.
* **Developmental student.** The reader could not tell which problem transfers between which levels. The four appearances of merges seemed to separate parts of one idea arbitrarily. The three application families did not appear at subsection depth.

## Comparison with the paper

All three independently proposed moving the opening of §2 to the first construction of a merge at v37 line 997, and the opening of §3 to the computation at line 1501. The scientist verified that these changes preserve the order of claims. The generation rules now accompany the theorem that permits attachment at a fixed root and the input-tree consequence. The example of two copies on one edge explains the restriction to input trees. The algorithm needs the union of the generated tuples on every admissible tree. It invokes the attachment theorem on the tree with a reversed comparison. The independent proof of attachment still follows it, and can reuse the example illustrating finite precision.

The architect wanted the contents to show the statement and later proof of attachment, how the comparison is checked, and the applications. The simplifier proposed a section-only list for economy. We chose two levels because the reader should be able to locate the proof ideas, applications and final separation algorithm on the first page. The student also recommended promoting the three families of applications, and the writer was asked to remove the redundant heading above them. The preliminaries retain run-in definitions.

## Abstract and entry points

The decision problem can be stated by saying which words the separating sentence must accept and reject. The alternation level belongs to the input. The side of the alternation hierarchy matters, so a bare bound without an existential convention or the name of the fragment would be ambiguous. The abstract can give the general transfer under a finiteness hypothesis, including both possible starting levels, without defining that hypothesis there. The introduction supplies the word formulation and the body gives its equivalence with the algebraic hypothesis. The result for the hierarchy over all languages recognized by finite groups does not assume decidability for every possible subclass of group languages.

The source, PDF and then-current project records of [v37](../../versions/v37/) were preserved before editing. A new full reading is required because the opening and mathematical section boundaries have changed.

## Check of the actual first page

The architect compared the first page against the printed §1–§5 sequence, including the statement and later proof about attachment. The new contents led from the transfer and the shared witnesses through generation and computation to the deferred proof and the applications. The meeting between the structural result and the algorithm on p. 16 is now explicit. Moving further statements would not help. Three headings could still be improved for a reader who has seen only the contents.

* The supersets mentioned in §3.4 have no earlier name on p. 1. Specify that the regular substitution approximates the sets of roots.
* In §4.1 it is the arbitrary tuple that need not be idempotent. The actual merge premise remains idempotent, as does its root.
* In §4.3 it is the root that varies in a finite quotient class. The equations are solved exactly in the finite monoid. The earlier phrasing could suggest equality only in the quotient.

The adversarial reviewer reread the entire source and all 31 rendered pages. The reviewer found the new sections faithful to the argument and the merge definition together on p. 12. The [v37 objections](readings-v37.md) about the pairs in the limit and regular tests are resolved. The reviewer found no hidden requirement of topology or unsupported step in the formal argument. Like the [scientist](../../science/check-v38.md), the reviewer asked for a precise statement of the bound in the abstract and simultaneous extraction in the proof overview. The reviewer treated the external results as stated. The separate [build record](build-v38.md) gives the numerical comparison.

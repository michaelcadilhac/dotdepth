# Introduction and algorithms, full paper v68

[PDF](../../versions/v68/paper.pdf) · [Source](../../versions/v68/paper.tex) · [Scientific check](../../science/algorithms-v68.md) · [Statements and lengths](references-v68.md#length) · [Project brief](../../PROJECT-BRIEF.md)

## Reader’s route

The architect and developmental student recommended two subsections within the new overview. A reader can now find why separation requires trees in §2.1 and how to generate tuples on these trees in §2.2. Section 1 has no subsections. It contains Theorem 1.1, followed by Consequences and Related work. The comparison with Place is there. Appendix B proves the correspondence. Preliminaries start in §3. Theorem 1.1 has the equivalent quotient formulation in §4.1 and its proof in §4.3. The [architect’s reconstruction](architecture-v66.md) and [recheck](algorithms-v67.md) explain this order.

The [v65 archive](../../versions/v65/) preserves the previous manuscript with its scientific and editorial history. The two intermediate copies are [v66](algorithms-v66.md) and [v67](algorithms-v67.md). The scientific author checked the algorithm against the preceding construction before implementation and [verified the recursive calls and their uses](../../science/algorithms-v66.md). The [scientific recheck of the overview](../../science/algorithms-v67.md) includes the primary references for the comparison with Place and the version of Simon’s theorem used here.

## Algorithm choices

* [Algorithm 1](../../versions/v68/paper.pdf#page=19) comes just before Lemma 6.3 in §6.2, the former §5.2. One loop over pairs \((p,m)\) with \(p^2=p\) saves an indentation level. At level one we ask about separation of the premise trace from the middle trace. Either supplied procedure suffices. At higher levels the new edge explains the reversed pair \((m,p)\). One call to Image suffices per eligible higher edge.
* Merges keeps the tree and premise with each output. For Image, the first entries of the triples and the diagonal letters generate the answer. For Trace, each occurrence of an output allows every corresponding letter and every contributing premise language. Distinct premises survive. Identical triples can be used just once. The comparison proves an output is possible with that premise. Its witnessing middle may differ from the proposed one.
* Trace forms a regular expression for sequences with the requested product and substitutes regular expressions for their letters. The empty sequence gives the identity. The complete proof of the finite-image condition and equality of sets of powers remains in §6.4. The induction proves the image and trace assertions together. Merges belongs to the current call. The actual descents are to \(S,T^+\) and \(S'\), including the calls on \(T^+\) needed for substitution after a higher comparison.
* Both the architect and the developmental student recommended [Algorithm 2](../../versions/v68/paper.pdf#page=24). It replaces the four steps in the former §5.5. Starting with two automata, the reader sees which morphism to enlarge and why both entries must be projected before the disjointness check. Neither algorithm computes profinite words or subsets of the base quotient.

## Verdicts and scope

**Independent student.** The same reader who [read the whole of v67 in isolation](algorithms-v67.md#independent-student) compared the sources and rendered text, inspected all seven changed pages of v68 in context, and checked subsequent uses. The student accepts v68 for the agreed audience. All three prior objections are closed.

1. The abstract now includes finite bases as a concrete instance. The definition of finite idempotent index and the infinite example remain in §1.
2. Page 6 states that the bound is the number of child tuples before p. 7 explains why distinct targets give this bound. The comparison within a factor now cites closure under quotients.
3. The original list excludes forward shortcuts throughout the class. After a split, fewer copies remain available. Proposition 7.3 then applies at \(v\) itself. The overview now states that individual solutions and exclusion in \(F\) suffice, as the proof of Lemma 7.8 requires.

**Developmental student.** The student preferred both algorithms to the former prose. The induction, reason for keeping every premise, loop scope, inputs, outputs and projection are clear. The final recheck covered pp. 1, 6–7 and 19 and their source. The student recommends keeping the revision.

**Scientific author and adversarial reviewer.** Both approved the changed passages and their dependencies. The adversarial reviewer read v66 in full, checked the repairs in v67 and then checked the entire diff from v67, affected proofs, both algorithms, the rendered text of all 37 pages and the seven changed page images. No scientific objection remains. These checks continue the earlier verification of the underlying proof. The results, bounds and effective inputs have not changed.

**Simplification and language.** The two suggestions by the simplifier are implemented. Image identifies the generators by projection in words. The overview gives the possible substitutions for each occurrence of a tuple. The language editor checked all seven changed pages against v67 and found the choice of words consistent with the authors’ usage, including the distinction between roots and factors on p. 7. No further wording objection remains.

## Build, layout and length

The source uses algorithm and algpseudocode with end statements suppressed. The three functions share one page at the body type size. We checked the indentation of both branches, position loop and three returns, the empty sequence, captions, mathematical symbols and page transitions. The second algorithm ends before the explanation of the disjointness criterion. Corollary 5.3 now stays together on p. 13. The rendered pages that changed since v67 are 1, 6–8, 13–14 and 19. We compared page images and inspected all seven. The text of the 41 statements, 33 proof environments and Algorithm 2 is byte-identical to v67.

The latexmk build passed with no unresolved references, box warnings or missing glyphs. We checked qpdf, all 35 printed contents destinations, 41 section and subsection bookmarks, the two algorithm destinations, 73 labels, 305 reference uses and 34 citation occurrences for 18 bibliography entries. Builds without the abstract and from §3 also passed. In the latter check only the number of Theorem 1.1 was supplied for the omitted front matter.

At the same type size and margins, v65 has 35 pages and v68 has 37. The [section comparison](references-v68.md#length) counts 23,607 and 24,459 whitespace-separated source fields, including mathematics and LaTeX commands. The increase of 852 includes 538 in the introduction and overview together and 299 in the algorithm section. The two environments account for 323 fields within that section.

All 229 files in the v65 archive passed the hash check. The accepted v13 and v27 manuscript pairs still match their archives. This completes the requested full-paper revision for the authors’ assessment.

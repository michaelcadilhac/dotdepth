# Second reading · 840e6948

[Manuscript](paperman-xii.pdf) · [Source](paperman-xii.tex) · [From round one](changes.diff) · [Checked inventory](checked-inventory.md)

## Rechecks

The first student reread the changed pages 6–13 in context. The two bounds, distinct copies, sorted paths, traversal scope and attachment points, replacement by a tree map and notation reminders were clear. Both decisions were reconstructible before the compression argument. One new sentence at l. 360 needed a different quantifier. If the source child has a higher child, it cannot map to a leaf of the target. As the sources vary each possible vertex can be reached by a single ordinary edge. The student also asked for reminders of the table bound and comparison tree on p. 13.

The argument reviewer passed the progression of §§6–8 and the two procedures, recommending the single-edge explanation, only one full statement of the level-one condition, and a direct opening to the depth computation. The precision reviewer found the earlier ambiguities resolved. Two remaining precision improvements concern variation of the source and keeping a particular word above $h$ when detachment reaches a singleton. Both are available under the existing hypotheses.

The scientist confirmed the order of the dependencies before the revision, then separately flagged the source quantifier and the choice of a singleton witness. On unaffected branches the projected values stay fixed, while the profinite words can change. The writer spotted an isolated first line of the statement of Lemma 6.4 on p. 7.

## Fresh second student

The new reader independently stopped at “the language for the comparison at $b$” in the preview on p. 6. At least three readings were available. One could take the preimage of $m(b)$, the roots admitted by a subtree at $b$, or the words at $b$ in a realization on all of $S$. For the trivial base let $\mu$ record occurrence of $a$. On a level-one edge with $a$ present at the parent and absent at its child $b$, the first two sets include the empty word while the third is empty. This is consequential before the formal construction in §6.3.

The student recovered the intended operation in §§6.3–6.4. Before reading persistence and recovery they described the complete update from root preimages, including the order of the two languages, the quantifier over all vertices and the products of all permitted generators. With trivial base and a letter of order two, the two languages at depth zero can be the even and odd lengths. Base inseparability still allows the empty premise word. Requiring a word in the intersection would change the answer. The same PDF slice had shown the elementary regularity proof.

The same reader computed the recursion for a one-element monoid and one level-one edge. The bound is two for the singleton subtree. A root-only source into this target has no affected child. Its premise target has two children, so the premise call has depth one, the original map has depth two and the identity has depth three. Dropping the premise call would give different depths. For the table the reader reconstructed the exact prefix, the language-equality check on the entire family, and a restart if an entry vanishes late. With a single level-one edge marked present at the parent and absent at its child under the occurrence morphism on a unary alphabet, the first update can be nonempty and the later stable entry empty.

One further issue was the object of “every occurrence” in Traversals. If one vertex in a bidirected block has a child at a higher level, copying the child at every vertex along the path need not give a tree map. The attachment belongs at each occurrence of its own parent. Outgoing subtrees at the level of the block attach once at the terminal vertex.

**Verdict on 840e6948.** Both procedures were reconstructible. The student withheld approval until the preview identified the tree, the one-edge domain was stated, the singleton case used the actual witness above $h$, and higher subtrees were attached at the correct parent. For the singleton concern, $h=a^\omega$ in the trivial base already rules out taking a finite word $z\ge_1h$, since $z$ must contain arbitrarily many occurrences of $a$. The student found no earlier barrier in §§1–5. See [the next check](../round-3/reading.md).

# Standalone paragraphs in §§6–8

This index uses the [delivered source](final/paperman-xii.tex). It counts blocks of prose delimited by blank lines, section boundaries or mathematical environments. Run-in headings and displays belong to their paragraph. Statements, definitions in formal environments and proof bodies are excluded. The [earlier review](../section-6-review/paragraphs.md) used the same convention in §6.

| Section | Lines | Purpose |
| --- | --- | --- |
| 6.1 | [348](final/paperman-xii.tex#L348) | Decision sought for one reduced projection. |
| 6.1 | [350](final/paperman-xii.tex#L350) | Normalization, reduction, enumeration and output. |
| 6.1 | [352–356](final/paperman-xii.tex#L352) | Extra coordinate and hypothesis on powers. |
| 6.1 | [373](final/paperman-xii.tex#L373) | Lifts, product image and both bounds. |
| 6.2 | [376](final/paperman-xii.tex#L376) | Root criterion and scope of the computation. |
| 6.2 | [391](final/paperman-xii.tex#L391) | Decision consequence and role of contexts. |
| 6.2 | [393](final/paperman-xii.tex#L393) | Location of both proofs. |
| 6.3 | [396](final/paperman-xii.tex#L396) | From generators to a finite test. |
| 6.3 | [398–406](final/paperman-xii.tex#L398) | Merge data and the lifting comparison. |
| 6.3 | [412](final/paperman-xii.tex#L412) | Vacant levels and copy counts. |
| 6.3 | [414–415](final/paperman-xii.tex#L414) | Second call in each case. |
| 6.3 | [417–425](final/paperman-xii.tex#L417) | Recursive calls and allowed words. |
| 6.3 | [427](final/paperman-xii.tex#L427) | Automaton and base case. |
| 6.4 | [430](final/paperman-xii.tex#L430) | What the measure must detect. |
| 6.4 | [440–445](final/paperman-xii.tex#L440) | Rank and order conventions. |
| 6.4 | [460](final/paperman-xii.tex#L460) | Finite branching and decrease imply termination. |
| 6.5 | [463](final/paperman-xii.tex#L463) | Role of generation after joining. |
| 6.6 | [481](final/paperman-xii.tex#L481) | Role of the idempotent factor. |
| 7 | [528–529](final/paperman-xii.tex#L528) | Ordinary decision before its proof. |
| 8.1 | [543](final/paperman-xii.tex#L543) | From a bidirected edge to ordinary paths. |
| 8.1 | [549](final/paperman-xii.tex#L549) | Map consequences, composition and pullback. |
| 8.1 | [551–552](final/paperman-xii.tex#L551) | Construction of a traversal and its map. |
| 8.1 | [554](final/paperman-xii.tex#L554) | Why to reduce the traversal and which test to perform. |
| 8.2 | [568](final/paperman-xii.tex#L568) | Distinguishes failed traversals from finite evidence for acceptance. |
| 8.2 | [570–571](final/paperman-xii.tex#L570) | Enumeration of finite sets of allowed pairs. |
| 8.2 | [573–583](final/paperman-xii.tex#L573) | Definition by rules of the least family of languages and permitted orderings. |
| 8.2 | [585–586](final/paperman-xii.tex#L585) | Computation at a fixed set of pairs. Its proof is separate. |
| 8.3 | [596](final/paperman-xii.tex#L596) | Why every possible image of a child needs a comparison. |
| 8.3 | [598](final/paperman-xii.tex#L598) | Direct and collapsed uses of a higher branch explain the extra copy. |
| 8.3 | [606](final/paperman-xii.tex#L606) | Shared comparisons and reachability from the chosen image. |
| 8.3 | [608–609](final/paperman-xii.tex#L608) | Why higher comparisons and the input can exceed the size bound. |
| 8.3 | [619](final/paperman-xii.tex#L619) | Effective finite search at level zero. |
| 8.4 | [622–630](final/paperman-xii.tex#L622) | Checks on each pair and on the input for a single finite set. |
| 8.4 | [632–633](final/paperman-xii.tex#L632) | Interleaving rejection and acceptance and returning original projections. |
| 8.5 | [636](final/paperman-xii.tex#L636) | Scope of recovery and need for separate witnesses. |
| 8.5 | [638–639](final/paperman-xii.tex#L638) | Affected children, duplication and the map to the premise. |
| 8.5 | [652–653](final/paperman-xii.tex#L652) | Paths and costs in the rank come from different trees. |
| 8.6 | [688](final/paperman-xii.tex#L688) | Purpose of the finite family and the strict size decrease obtained by replacing siblings together. |
| 8.6 | [690](final/paperman-xii.tex#L690) | Agreement on initial coordinates as a hypothesis on nearby words. |
| 8.6 | [696](final/paperman-xii.tex#L696) | Order of the descending induction and the intervening lemma. |
| 8.7 | [731](final/paperman-xii.tex#L731) | Why the proof needs generation of comparisons. |
| 8.8 | [768–769](final/paperman-xii.tex#L768) | Applications to bases after the main proofs. |

## Placement decisions

Section 6 now has 18 standalone paragraphs, down from 26. Section 7 retains one and §8 has 23, up from 12. In §6 the two calls and the automaton belong to the instructions for computing a language. Theorem 6.2 promises the two properties of that language. The text below the theorem points to their proofs and leaves termination to §6.4. Definition 6.3 specifies joining. The count after it checks the type of the result. Lemma 6.6 proves the additional claim about generation. Lemmas 6.7 and 6.8 give the calculations needed in both §§6 and 8.

The extra paragraphs in §8 introduce the traversal, the computation for a fixed set of pairs and the comparison for an arbitrary image vertex. Definition 8.1 ends before composition and pullback. Lemma 8.2 proves the equivalence used to reject. The first paragraph of §8.5 announces the precise induction for Lemma 8.8, including its hypothesis on the set of pairs. The proof of that lemma refers back to this assertion after the intervening constructions. The labelled proofs of Theorems 3.2 and 1.1 end §§8.7 and 8.8 respectively, followed by the applications to bases.

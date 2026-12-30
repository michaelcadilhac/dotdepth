# Scientific check of the v49 prose revision

[Full paper](../versions/v49/paper.pdf) · [TeX](../versions/v49/paper.tex) · [Baseline](../versions/v48/) · [Editorial scope](../reviews/full-paper/plan-v49.md)

The scientist compared the full revised source against v48, read the 33 rendered pages and checked the scope of the citations against the existing source notes. The 34 numbered results and four definitions retain their mathematical content. The transfer, overview, algorithms, attachment proof, uniformity, applications and preliminary results use the same hypotheses, witnesses and arguments. The three examples and the sequence arguments were checked as part of this pass. This review uses the paper’s existing evidence for the literature. The convention on the identity in a relational morphism is stated explicitly in the paper. The check makes no claim about the historical convention on the identity in Tilson.

## Local points in the review copy

- On p. 9, specify the finite target of the morphism recognizing a regular language when characterizing its closure. Convergence in the finite image is what gives eventual agreement on membership. The map used here is its extension to profinite words.
- On p. 10, the notation \((\exists u\le_j v)\) can be read as binding just \(u\). We need two existentially quantified profinite words with images \(s,t\) and comparison \(u\le_j v\), by Lemma 3.2.
- On p. 10, the first example of multiplication has a common idempotent witness \(h\) to begin with. Example 3.3 is about equal first images in general. In that example \(ab\in X\) and \(abab\notin X\), so \(\mu(ab)^2\ne\mu(ab)\). The argument does not require a counterexample with an idempotent first image.
- On p. 12, the equality of realization images and generated tuples on input trees is Corollary 4.13. Theorem 4.12 gives the one-edge attachment used to prove the corollary.
- On p. 16, Lemma 4.7 permits deletion of a root edge. Dropping a deeper edge can reduce the size of a child tuple monoid, hence the bound on the multiplicity of an ancestor edge. The proof of Theorem 4.12 deletes the new root edge.
- On p. 19, the root \(v\) recovered in either case of Lemma 5.5 can be a profinite word. Calling it a root avoids suggesting that it is finite.

These points concern the expression or attribution of known implications. No new proof or hypothesis is needed. Check the revised sentences against these dependencies in the next version.

## Two conventions for first-order logic

The reviewer checked the cited statements and the scientist checked the logic correspondence independently. Both agree that the comparisons needed for the paper hold. Two points need to be clear in the text.

[Place and Zeitoun, Theorem 13(2)](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=6) gives the index with \(n=j-1\). [Section 7.1 and Lemma 71](https://www.labri.fr/perso/tplace/Files/TOCS18.pdf#page=37) count blocks in prenex form and handle the empty word separately. The paper uses a path condition. On a nonempty word, rename variables apart and place each quantifier in the first compatible block after its ancestors, allowing quantifiers of the same type in a common block. The path bound suffices. Interleave independent branches in this order and pull their quantifiers to the front. A prenex sentence of the resulting kind satisfies the path condition directly. The rank can increase. The proof of Lemma 3.7 already gives the conversion.

Both descriptions of the languages allow removal of the empty word by intersection with \(A^+=\bigcup_{a\in A} A^*aA^*\), defined by \(\exists x\,(x=x)\). For \(j\ge2\) both allow adding the empty word, since its singleton belongs to level one and is defined by \(\forall x\,(x\ne x)\). At \(j=1\) an existential sentence in negation normal form true on the empty word stays true under insertion of letters. At the first half-level any product containing the empty word must have no marked letters and a factor equal to \(A^*\). Acceptance of the empty word therefore forces the whole language on either side. This proves the agreement over all words without requiring equivalent prenex sentences on empty domains.

[Place, §§II–III.A](https://www.labri.fr/perso/tplace/Files/LICS15.pdf#page=2) counts blocks in prenex form and measures rank on the formula. For the direction in Lemma 3.7 we need only the inclusion of the indicated prenex tests in Place’s tests. The hypothesis for every rank accommodates the increase for an individual formula. The two tests for empty and nonempty words are available from the second level of the logical hierarchy on. At the first level only the nonemptiness test is needed. This clarification leaves the conclusion and the transfer theorem unchanged.

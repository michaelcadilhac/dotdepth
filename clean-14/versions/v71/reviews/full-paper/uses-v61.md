# Where the proofs are used

[Previous formulation](../../versions/v60/paper.tex) · [Rule in the project brief](../../PROJECT-BRIEF.md#what-each-proof-contributes) · [Statement and reference index](references-v61.md)

The architect first reconstructed the argument from the v60 headings, definitions, statements, proof locations, main ideas and dependencies. The scientist checked the full argument separately. The first pass left open how a procedure for the base alone could handle the first edge. The actual proof in §5.3 handles the two procedures separately and recovers the same outputs. In v60 only Lemma 3.7 lacked a subsequent deduction or an independent conclusion explaining why the implication was worth proving. The revision establishes the converse and uses the equivalence to compute an entire finite set.

## Conclusions of the paper

- The headline logical result is Theorem 3.1 over the trivial base with the identification in Appendix A.1. Taking \(Y=A^*\setminus X\) gives definability from separation, uniformly in the index.
- Theorem 3.1 is the transfer theorem. Theorem 3.5 computes a stronger object with shared witnesses. One edge gives Theorem 3.1 and a star gives the independent covering result, Corollary 3.6. The implication goes from computation on trees to decision on the languages. The theorem on trees uses the hypotheses of Theorem 3.1, without assuming its conclusion.
- Propositions 7.1 and 7.2 give two different sets of sufficient inputs when the alphabet and base vary. Corollaries 7.3–7.5 give applications to concrete hierarchies, finite Boolean extensions, and two more classes with a common distinguishing morphism. They are results a reader may use without pursuing any subsequent proof.
- Corollary B.1 identifies Place’s trees for the trivial base and uses Theorem 3.5 to compute the set for each given sequence of levels. The all-ranks equivalence makes this a consequence for Place’s actual definition. The proof of the transfer theorem does not use it.

## Auxiliary statements and the inferences that use them

| Result | Use |
| --- | --- |
| 3.2 | Gives inseparability by one edge in §3.3 and the witnesses for both procedures in 5.5. The proof for a star adapts its finite-intersection argument. |
| 4.2, 4.3 | The auxiliary finite morphism distinguishes distinct base images of idempotent roots in 4.9 and the product proof of §5.4. The equivalence in 4.3 justifies the word formulation in §1.1 and allows §7 to establish finite index by constructing the morphism. |
| 4.5, 4.6 | The limits of products description gives the induction on generators in §4.4, coverage in §5.4 and the final passage in §6.4. The projection to the finite monoid gives the actual image computation in §5.4. |
| 4.7, 4.8, 4.9 | Deletion gives the two flanks, the first inclusion in 4.12 and soundness in 4.13. The flank identities justify appending a root and splitting a merge. Appending recovers the root and its power for substitution in §5.4. |
| 4.10, 4.11 | Approximation of a cut supplies limiting and finite cuts for Splitting. Splitting is used at an idempotent root in 6.1 and on products in 6.6. |
| 4.12, 4.13 | Attaching one edge at a time gives the other direction of 4.13. The higher comparison in 5.5 uses 4.12 on the new edge in the reverse order. Section 5.5 uses 4.13 on the input tree. |
| 5.1, 5.2 | The image provides the higher-level comparison and the result needed in §5.5. Coverage and power equality give the first comparison in 5.5. The root entry controls products of substituted factors in §5.4. |
| 5.3, 5.4, 5.5 | Termination justifies the joint induction. An unmarked copy lifts a comparison to the polynomial closure. The resulting equality of output sets supplies generation and substitution, retaining the common premise. |
| 6.1, 6.2 | Merging without an idempotent premise proves the reconstruction clause of Expansion and handles a merge on an old edge in 6.7. Expansion bounds the number of positions and restores the original list in 6.7 and 6.8. |
| 6.3, 6.4 | The simultaneous equations at a smaller induction sum enter 6.7 and 6.8. A single equation concludes 4.12. The finite quotient lemma is applied to the fixed root, to the set of good roots used in 6.8 and to the idempotents in 6.9. |
| 6.6–6.9 | Products give the letter case of 6.7, the bounded products in 6.8 and binary nodes in 6.9. Generators give the leaves and the idempotent case supplies the remaining nodes. The forest argument and 4.5 conclude the induction in 6.3. |

Definitions 3.4, 4.1, 4.4 and 6.5 specify the objects of 3.5, the merge rule, the graph whose image is computed and the property propagated through products. Example 3.3 rules out assembling a common root from pairs. Example 4.14 explains the input-tree restriction in 4.13. Example 5.6 rules out exact recognizable preimages and explains why the passage to the limit in §6.3 needs finite precision.

## Arguments outside numbered statements

- The opening examples lead to the definability and separation questions and exhibit the failure of finite words alone to witness inseparability. The factorial and modular calculations explain the finite-index condition and the extra factor in the powers used in §5.
- Appendix A.1 supplies closure under products and the choice of the lattice in §5.3. Both translations of the sentence conventions are used in Appendix B. A.2 gives the finite representations needed for the effective inputs. A.3 supplies simultaneous extraction and closure under images used from Lemma 3.2 onward. A.4 is used for factorization in 4.10 and for traces and substitution in §5. A.5 supplies the product and reversal laws, the quotient for 4.2 and the convergence criterion used for continuity there and in 7.2. A.6 justifies the powers and the lifting of idempotents in 4.3 and 7.2.
- The first half of 4.13 now uses the realization assertion of 4.7. The comparison at the first level in §5.2 explains what happens when a preimage is empty. The computation in §5.4 still obtains the image from 4.6. In 7.4 the effective list already supplies recognizers, so no separate proof of regularity from finiteness of the quotients is needed.

# Introduction and algorithms

[Preserved v65](../../versions/v65/) · [Scientific derivation](../../science/algorithms-v66.md) · [Project conventions](../../PROJECT-BRIEF.md#presentation-of-the-full-paper)

## Independent reconstruction

Before receiving the proposed pseudocode or the manuscript, the architect read the statements, definitions, headings, dependencies and main ideas of v65. Starting from two automata, one needs a common finite morphism, the refinement by \(\delta\), the tree with a single edge, and the original accepting subsets. Computing images of pairs leads to trees because the word shared between comparisons must be the same. Deletion gives soundness. To obtain all realizations one needs to attach subtrees one at a time at a fixed root. The simultaneous equations and finite quotients provide that assertion independently of the computation. The reconstruction did not determine the exact recursive calls or the regular substitution from the statements alone.

On comparison with the full proofs and proposed pseudocode, the architect identified two points at which a literal transcription would leave a question open.

* The call from Image or Trace to Merges is on the same tree. Count it as part of the current computation. Only calls to Image and Trace inside the computation go to successor trees. After a successful higher comparison the substitution still needs a premise trace.
* Before taking triples, prove correctness for each fixed edge, position and premise. If two different middles or positions produce the same triple, a single trace for its premise suffices. At a merge factor choose a comparison producing that triple. Distinct premises giving the same output all contribute to the union.

The scientist checked the two comparisons and all the recursive calls independently. The [scientific derivation](../../science/algorithms-v66.md) also gives a case in which the two permitted separation procedures admit different proposed middles while giving the same outputs.

## Editorial decisions

The architect and developmental student both recommended a separate algorithm for the application to automata. It makes clear which morphism recognizes the input languages and where the extra component is discarded. The student proposed iterating over pairs \((p,m)\) with \(p^2=p\) to remove one level of indentation, and using tuple notation for sequences in the substitution. Their entries are letters of a finite alphabet until one takes the product.

Both readers preferred two subsections in the overview. One introduces the need for a common witness. The next explains generation by merges. The transfer theorem has one number, with its complete quotient formulation available again in §4.1. In Related work the comparison with Place can be made using words and finite images. Its equivalence with a profinite realization belongs in Appendix B.

# Scope of the mathematical check after numbering the paper

[Previous check](check-v38.md) · [Underlying sequence arguments](sequences-v37.md) · [Check of their implementation](check-v37.md) · [Section numbers](../reviews/full-paper/numbering-v39.md)

## Dependencies in the revised order

| Place | Justification in the paper |
| --- | --- |
| §1, quantifier levels and examples | Over the trivial base the \(j\)th existential fragment gives half-level \(j-\tfrac12\). The input includes \(j\). In the main result the base is fixed. For a varying base §7.1 still requires additional effective information. |
| §2, convergence | Agreement on the first \(n\) finite coordinates gives word approximations. Repeated restriction and diagonal extraction give a common subsequence. Matching progressively longer initial lists proves that taking limits again adds nothing. Lifting a convergent sequence and extracting its missing coordinates handles images and products. |
| §§2 and 3, separation and covering | A finite recognizer gives a stable decision along any convergent sequence. With \(n\) tests the at most \(2^n\) distinct intersections give the proposed separator or cover, or else word witnesses against every one of these finite attempts. Extract the whole tuple at once. The proof uses no effective listing of the lattice. It includes the empty cases. |
| §§3.3 and 4, realization and generation | For each rank keep every vertex image and pass to one subsequence of assignments. The implications hold for every fixed regular test. For cuts take the regular product of the constraints matching both prescribed factors on the first \(\ell\) coordinates and fix the finite data on a subsequence. This recovers both cuts in splitting. |
| §§4.2 and 5, recording and substitution | Distinguish idempotents of the base quotient by finitely many coordinates. The extra copy retains each fixed length residue for all sufficiently large factorials. In the upgrade of the comparison fix an interior copy and its containing factor and then extract all the factors together. For the substituted language extract a subsequence of genuine roots matching the powers and pass to the limit in the graph. |
| §§6.3–6.4, attainment | Suppose every proposed refinement has a failing class. Take representatives tending to a point of the prescribed set. Offending words in the same classes tend to the same point. Keep the relation and excluded tuple fixed. This contradicts stability under limits. A witness need only agree in the coarser quotient. Apply the fact to a singleton, the set of factors and the idempotents. Simultaneous cuts use finite intersections on both sides. Bounded products and finite unions retain limits by extraction, also at the factorization forest step. |
| §7, varying bases | The finite product of syntactic coordinates used for recording gives the required quotient for the exact-count search. Finite Boolean combinations of two-sided quotients recognize each coordinate class. Matching these coordinates makes restriction to words onto. Idempotents lift by factorial powers. |

In the abstract it suffices to name the levels \(\Sigma_j(<)\). The paper states the path convention after negations have been pushed to atoms and permits empty blocks in both §1 and §2. This avoids suggesting a single compulsory nonempty prefix for sentences interpreted on all words.

## Verification of the implementation

The scientist compared every change in the [v39 source](../versions/v39/paper.tex) to v38 and inspected [all 31 pages](../versions/v39/paper.pdf). The overview fixes both the interior copy and the enclosing language factor, then extracts all remaining witnesses together. The hypothesis for the comparison on both sides, the output at the fixed premise in Lemma 5.4, and the proof of Theorem 4.9 in §6 are intact. The scientist checked the fixed and varying inputs, the applications and the new numbering. No unsupported implication or hidden topological premise was found.

The [build comparison](../reviews/full-paper/build-v39.md) identifies the exact source and PDF. The [external source checks](../reviews/full-paper/sources-v28.md) and [rank comparison](../reviews/full-paper/ranks-v29.md) continue to apply. As recorded [for v37](check-v37.md), the unit convention in Tilson's chapter was not independently confirmed. The manuscript states the convention it uses. The earlier check of §5 of Gehrke, Grigorieff and Pin used indexed text. The paper proves its own comparison criterion. Neither point creates a dependency on an unstated result.

The mathematical scope of the shortened v39 abstract is correct. The independent readers still needed a plain explanation of what \(j\) bounds, and which products the hierarchy uses. The [v39 review](../reviews/full-paper/recheck-v39.md) separates this readability issue from the scientific verdict.

## Final check of the abstract in v40

The scientist compared the [final source](../versions/v40/paper.tex) and [rendered first page](../versions/v40/paper.pdf) with v39. The new account of the alternating blocks, including empty blocks, agrees with the definition in §2. The description of concatenations with prescribed letters and of the next Boolean level agrees with §1.1 and §2. The definability consequence, transfer and applications have the proved scope. The level is input for a fixed base. No objection remains. The [final checks](../reviews/full-paper/final-v40.md) verify that no other part changed.

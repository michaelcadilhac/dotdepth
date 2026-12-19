# Recheck of the two independent proof challenges

[First complete source, SHA-256 prefix 73e7b97caa52](../../versions/v14/complete.tex) · [Accepted statement packet](../audit-v13/statements.md) · [Index](README.md)

The two auditors who attempted the claims before seeing the v13 arguments returned to check the expanded text. These are focused source checks by the same auditors. Both rely on the imported theorems as stated. The [source checks](sources-v14.md) and the [readings of the rendered pages](reading-v14.md) are separate.

## Attainment

The [first auditor](../audit-v13/attainment.md) checked both inclusions of Theorem 3.2, Corollary 3.3, all of §4 and the required preorder, product, generation, deletion and splitting arguments in §§1–2. No unsupported step was found.

- [Lemma 4.6](../../versions/v14/complete.tex#L1022-L1073) gives one pair of flanks meeting all the required tests. The bounded lattice convention and product closure supply the finite intersections. In both possible shortcut extensions the indices and the new root class are correct. Multiplication at the common root \(xby\) solves the whole list.
- [Lemma 4.9](../../versions/v14/complete.tex#L1172-L1223) brackets the original occurrences via the finite alphabet of attained labels. At each height the proof produces a compact finite union of good pairs. An idempotent power in the same fiber belongs to a selected neighborhood, so its entire fiber lies in that neighborhood. The center used in Lemma 4.8 is the one at which that neighborhood was chosen.
- Both uses of the exact smaller-sum assertion are justified. The zero-sum argument rules out both increases. The auditor did not review the remaining computation and applications.

## Computation and applications

The [second auditor](../audit-v13/computation.md) checked §§1–3 and §5 with the reverse inclusion of Theorem 3.2 as an input. No unsupported step was found.

- [Lemmas 1.2](../../versions/v14/complete.tex#L114-L131) and [1.7](../../versions/v14/complete.tex#L226-L261) cover the nested finite subcovers, empty inputs, the embedding of \(P\), the finite choice of idempotent tests and lifting. No effective choice of \(\delta\) is presumed from existence alone.
- [Lemma 3.7](../../versions/v14/complete.tex#L653-L741) uses the correct preorder for each oracle. The exponent \(\omega-1\) also works in groups. With \(s\) marks the choice of an unmarked interior copy among \(s+1\) candidates fixes its enclosing language factor on a subsequence. Both remaining powers are positive. The proof includes zero marks and the empty root. Replacing the middle by \(emf\) retains the premise for substitution.
- The auditor also checked the hierarchy calculation, simultaneous factorizations on finite words, both rotated powers, arbitrary counts during erasure, finite branching for the actual calls, and a single witness in all contexts, including at limits. The exact count, empty alphabet, covering reduction, extension at the unit, atom tests, scattered patterns, Parikh representation and star formula all pass.

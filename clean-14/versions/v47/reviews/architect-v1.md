# Architect reading 1 · Paperman V

The architect received only the [statement sequence](statements-v1.md), the audience and the installed reading instructions. The coordinator received the reconstruction and first missing dependency before authorizing the comparison with the source. This report records the two parts of the architect's response.

## Independent reconstruction

For a fixed alphabet and base, the algorithm takes a half-level index and two regular languages, represented by a common finite recognizing morphism and accepting sets. Nonseparability amounts to a realized one-edge image in the two accepting sets. Tree images retain the same profinite parent across comparisons. Attainment lets the algorithm attach a new child at that parent, both to recover all input images and to test the reversed lower-level comparison in one recursive call. At level one, regular languages of insertions permit a separation test. The finite morphism \(\delta\) preserves enough information about idempotents for this step. Termination follows by erasing the lowest level in a hypothetical infinite run.

The key to attainment is simultaneous solution of equations without forward shortcuts. Distinct targets bound the required multiplicity. Expansion permits induction when more positions are needed, and factorization forests handle limits. This argument is independent of the recursive algorithm. The two strict-inclusion examples explain why the statements have their particular scope.

The first scope issue is “arbitrary trees” at line 144. Add “satisfying \((*)\).” The first missing bridge in the extract is at lines 198–205. An actual merge supplies witnesses for the full output entry \(d\) with \(h\le_1 z\). Conversely, either inseparability test gives agreement on the base, hence equality after taking the \(\omega+1\) power. Preserve the order.

## Comparison with the proof

[Lines 237–240](../../clean-13/paperman-uniformity.tex#L237-L240) and [384–387](../../clean-13/paperman-uniformity.tex#L384-L387) already supply that bridge. Preserve it with a reference to the forward implication of the merge criterion. Lines 424–425 project away \(\delta\). Lines 576–587 distinguish unchanged lists, handled by goodness, from longer lists, handled by exact induction and merging. Lines 599–607 extend this to limits. The scope clarification remains useful at line 261. This comparison did not audit the proofs or check external results.

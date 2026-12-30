# Scientific verification of v51

[Full paper](../versions/v51/paper.pdf) · [Source](../versions/v51/paper.tex) · [Final review](../reviews/full-paper/review-v51.md) · [v50 scientific check](voice-v50.md)

The scientist compared the frozen v50 and v51 sources, read all 14 changed PDF pages and checked the affected dependencies. The complete scientific check of v49 and the subsequent [check of quantifier conventions](voice-v49.md#two-conventions-for-first-order-logic) apply to the unchanged arguments. The final verdict is approval with no open scientific objection.

## Scope and witnesses

The abstract keeps the alphabet and the quotienting Boolean algebra fixed. Under finite idempotent index either separation by the base or separation by its polynomial closure suffices. The level remains an input. The treatment of varying bases in §7 requires additional data exactly as before.

The new edge in §1.3 goes from the tree for the middle \(m\) to that for the premise \(p\) at level \(k-1\), in agreement with \(z\le_{k-1}v\). An actual merge producing the desired output may use a different middle. In §5.4, if a merge at \(h\) from \(p\) produces \(g\), that particular root is covered by the recognizable superset for \(p\). Other merges producing \(g\) contribute separately to the same union. This establishes coverage without assigning a unique premise to an output. The reconstruction and the calculation of the powers are unchanged.

## Attachment

The overview conveys the transfer of the entire expanded tuple in [Lemma 6.8](voice-v50.md#what-passes-from-one-root-to-another-in-the-overview). The new reminders in §§4 and 6 keep the child subtree, edge level and root fixed where needed. The limit argument in §6.4 fixes the number of factors in each product on a subsequence under the stated boundedness assumption. The factors converge simultaneously along a further subsequence. The proof still treats unbounded products by factorization forests.

For the reverse inclusion of Theorem 4.12, take \(t\in D_T(u)\) and \(m\in R(u)\) in the notation of §6. In Proposition 6.3 set \(n=1\), \(x_1=1\), \(y_1=m\). The equation has the solution \(m\) and there is no pair of indices for a forward shortcut. The proposition supplies \((t,p_1)\in D_1(u)\) with \(p_1=m\) at the original root. The quotients used in proving this inclusion are absent from the effective inputs of §7. No new mathematical result, hypothesis or proof obligation was introduced.

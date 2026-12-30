# First reading, source e897fb3a

[Source](paperman-xii.tex) · [PDF](paperman-xii.pdf) · [Changes from the baseline](changes.diff)

## Student before Lemma 8.3

The student stopped at line 601 before opening the proof or the PDF. They reconstructed normalization, reduction, lifts and the interleaved tests. At depth $n$ reject an empty $L_n(t)$. Otherwise compute each language needed for the $n$th finite set $E$ by paths on the corresponding finite monoid. For a transition use the exact labelled premise, select ordered flanks, carry along the remaining labels and read any word permitted for the premise. The only recursive call is on the duplicated tree. Test every vertex of the required level for every pair, using the same set throughout. Finally apply the replacement test to the input. Retain full maps with a successful lift and restrict them to the original vertices.

The example used a unary alphabet, trivial base with base separation, and parity written additively. A level-zero root has an ordinary edge to a bidirected level-one edge. For the input $(0,0,1)$ the student took the all-zero premise $p$ with two copies of this branch and the two middles $(0,1)$ and $(1,0)$. Both merges read $\varepsilon$. The four comparisons require the two outputs and their variants with root value $1$. The latter are obtained by multiplying the other output by the diagonal letter. All four base checks pass, the input passes by the identity, and the same witnesses persist in the negative test. With empty $E$ the input fails since all reachable maps are constant, even after pullback.

## Other checks on the first revision

The proof auditor inspected the actual text after an [independent derivation](../verification/first-attempt.md). All choices of distinct copies are covered. Going to a premise spends one unit of unused multiplicity. Postcomposition preserves the source paths and the rank decrease. The restricted family in Lemma 8.7 still consists of genuine generated pairs. Its merge uses the same idempotent for the premise and the middle. The positive-level middle is unchanged by the restriction on bounded targets at level zero. Thus the pair belongs to $E$ before any checks are assumed. This proves persistence by leastness. The auditor confirmed soundness, the sufficient set, rejection, termination, the qualification for varying bases and the applications. The external result on group separation was assumed.

The argument reviewer found the proof recoverable and the algorithmic roles clear. At lines 577–579 the reviewer wanted the comparison from §6.4 identified when introducing the checks on $E$. The comparison for fixed $p,m,b$ works for all choices of the flanks. The scientist verified the same mathematical point in the [continuing record](../science.md) and checked the actual proof. The writer noted a short line of the opening paragraph of Lemma 8.7 stranded at the top of page 14.

## Student after the proof

After reading to the end and checking all 14 PDF pages the student confirmed the original reconstruction. The choices of ordered flanks, the common set $E$ and the possibility of different replacements were clear. The last sentence of the proof of Lemma 8.4 supplied both facts needed to combine the maps. Lemma 8.7 would benefit from a reminder that $g$ denotes a merge conclusion, since its preceding occurrence was on page 12. The coordinator sent these observations to the writer after the separate reports were in.

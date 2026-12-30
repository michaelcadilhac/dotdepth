# Scientific recheck through v60

[Source](../versions/v60/paper.tex) · [PDF](../versions/v60/paper.pdf) · [Full check of v57](structure-v57.md) · [Final review](../reviews/full-paper/structure-v60.md)

The scientific author checked each change since the full reading. The independent adversarial reviewer checked the same changes and their proof dependencies. Both found the mathematical argument preserved.

## Syntax and ranks in Lemma 3.7

The prenex sentences used in §3.4 satisfy the block condition in §2. A prefix with \(i\) nonempty alternating blocks must begin existentially. One beginning universally can have fewer than \(i\) such blocks. These prenex sentences belong to Place’s fragment under the [checked convention](../reviews/full-paper/ranks-v29.md). The implication along an edge goes from parent to child. It is enough to preserve the sufficient prenex family.

As shown in Appendix A.1, for each fixed half-level language one needs only a finite union of finite intersections of such languages, with the cases involving the empty word treated there. Conversion can increase rank. The maximum rank of the finitely many resulting sentences still suffices for this language, with constants handled by empty unions or intersections. The hypothesis supplies assignments at every rank. The same subsequence of whole-tree assignments therefore works for every fixed language on every edge. See also [the v52 check](conventions-v52.md).

## Recursive calls and the return to the root

For the use of Lemma 5.4, take \(\mathcal V=\mathcal B\) at \(k=1\) and \(\mathcal V=\operatorname{co}\mathcal V_{k-1}\) at \(k>1\). Either choice gives \(\mathcal V_k=\operatorname{Pol}(\mathcal V)\). This asserts no uniqueness of the lattice. The reversed comparison is for \(\le_{k-1}\). The two hypotheses of Lemma 5.5 concern strictly recursive calls by Lemma 5.3. The fixed premise and possible change of middle are preserved.

In Lemma 6.7 it is the extra position on an old edge of \(T\) that decreases the sum of remaining increases by one. The entries on the new edge solve the same list. At the end of §6 the equations are individually solvable by child tuples in \(R(u)\). The inclusion \(R(w)\subseteq R(u)\) excludes forward shortcuts throughout the chosen class. Goodness supplies a joint solution at some \(w\) there and \(D_n(w)\subseteq D_n(u)\) returns the entire tuple to \(u\).

In §7.1 each fiber of \(\eta\) on finite words belongs to the base. Equality of base images thus forces equality of images under \(\eta\). This gives the well-defined surjection \(P\to N\), and eventual agreement on the corresponding fiber proves continuity.

No new external result is used. The earlier source checks apply. The changes since v57 leave all 67 displays and all citations intact.

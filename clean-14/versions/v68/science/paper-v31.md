# Full paper v30 and v31 · scientific recheck

**Verdict.** Both revisions preserve the result and the proof. The [student’s requests](../reviews/full-paper/student-v29.md) have been implemented with the required mathematical qualifications. I found no outstanding scientific correction.

| Frozen item | SHA-256 |
| --- | --- |
| [v30 source](../versions/v30/paper.tex) | 30a5f45f58b21b86495d6869fdf4b577c594f4d0319a92b3cb4664b094316836 |
| [v30 PDF](../versions/v30/paper.pdf) | acda2a70374752c3031b23ce096115a64cb26eb81ed39ca325ac5c4648672db6 |
| [v31 source](../versions/v31/paper.tex) | cac3d02c619597bf74445d8231293b854752ae13f8c8de21386207a8c1427c8b |
| [v31 PDF](../versions/v31/paper.pdf) | 8ea52ad07b21a31fef631e27d234e41c222f929cb0cf7dafe926eb88221a901c |

I checked both successive source diffs, their dependencies and all 25 pages of each rendering. The active files matched v31 at inspection. The [full v28 assessment](paper-v28.md) against the accepted v27 proof and the [v29 review](paper-v29.md) cover the unchanged arguments. The [v30 recheck](../reviews/full-paper/recheck-v30.md) records the intervening decisions. Across these two revisions all theorem, lemma, proposition, corollary and definition statements are unchanged. All 48 labels and 13 bibliography entries remain, with references resolving.

## From v29 to v30

- [Abstract and introduction](../versions/v30/paper.tex#L43-L145). Setting either context word to the empty word gives the corresponding one-sided quotient. Conversely successive quotients give the displayed two-sided test. Theorem 1.4 applies to the automaton’s transition monoid, with multiplication in reading order and one simultaneous assignment. In [§3.1](../versions/v30/paper.tex#L1174-L1185) factorial powers in a product of finite groups stabilize at the identity in each coordinate, allowing the threshold to depend on that coordinate.
- [Fixed-tree comparison](../versions/v30/paper.tex#L633-L669). The [checked §II convention](../reviews/full-paper/ranks-v29.md) allows either initial quantifier with fewer than the full number of blocks. On nonempty words, renaming and then extracting quantifiers in earliest admissible block order preserves nesting and avoids capture. Each resulting sentence has fixed rank, so the one subsequence suffices even when rank increases. From the second edge level both one-block tests force agreement on emptiness. At the first, nonemptiness persists and only the full language contains the empty word.
- [Overview](../versions/v30/paper.tex#L271-L341). The equation $1p_1=m$ asks for a new child entry. A step is right multiplication. Between equations, restoring the initial $ed$ or terminal $d'f'$ when needed leaves a nonempty product in $B$, because the shortcut itself belongs to $F\subseteq B$. Within a split the exclusion is in $F$. This yields distinct targets as in Lemma 4.3. The two tests for merge outputs retain their respective hypotheses, the interior-copy argument and the same tuple $p$ even when the middle changes.

## From v30 to v31

- [Abstract](../versions/v31/paper.tex#L59-L66). Each finite selection of regular tests admits one matching word for all its answers. The word may vary with the selection. Applying this to the finite partition by transformations assigns exactly one transformation per vertex, as explained [on p. 2](../versions/v31/paper.tex#L160-L183). The algorithm computes the possible tuples.
- [Recording and appending](../versions/v31/paper.tex#L759-L841). The entire idempotent tuple $p$ occurs at both $h$ and $v$. In [Lemma 2.5](../versions/v31/paper.tex#L1053-L1076), the left projection gives $g=Lg$ at $vh$. This is a product construction. Only $h$ must be idempotent among these two roots. The common root entry and recording of $\delta$ give $\pi(v^\omega)=\pi(h)$ and hence $\pi(vh)=\pi(v)^{\omega+1}$. The reminders on $P$ and $E(P)$ preserve the density argument.
- [Approximation](../versions/v31/paper.tex#L1170-L1225). For $k=1$, either inseparability test gives points agreeing on the Boolean base. Passing to generating roots preserves their common $(\omega+1)$-power. Both guarantees of Lemma 3.5 now appear together on p. 13. [Substitution](../versions/v31/paper.tex#L1491-L1563) uses recording on idempotent powers of the complete and shifted products. The two suffixes and order of replacement remain distinct.
- [Example 3.8](../versions/v31/paper.tex#L1566-L1610) and [§4.3](../versions/v31/paper.tex#L1787-L1807). The four letter sets under union already record nonemptiness and allow doubling. Singletons in the finite and cofinite base force $R(a^{\ell!})=\{\{a\}\}$, while $a^\omega\le_1 a^\omega b a^\omega$ supplies $\{a,b\}$ at the limit.
- [Lemma 4.8](../versions/v31/paper.tex#L1951-L2001). For $w\in V$, the first inclusion restricts middles to $R(h)$. The second permits transfer of the joint tuple to $h$ for all allowed multiplicities. These inclusions are local to $V$. The class-wide exclusions for $r=n$ and the exact induction at $v$ for $r>n$ remain separate. [Lemma 4.9](../versions/v31/paper.tex#L2060-L2071) supplies the required neighborhood.
- [Corollary 5.4](../versions/v31/paper.tex#L2243-L2268). The computable nonempty classes of identical answers to the finite algebra are defined before use. Restriction to each atom leaves a group-base test. Intersecting local separators with their atoms and taking their union proves the converse.

The prior source checks and their limits continue to apply. This scientific verdict leaves the independent student and reviewer verdicts to their respective readers.

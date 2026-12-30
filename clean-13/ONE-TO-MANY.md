# Paperman XII · How to save space by proving one case

[Note](paperman-xii.pdf) · [Source](paperman-xii.tex)

State the result for the whole family once. In the proof, keep only the indices that interact. Stop as soon as the reader can repeat the calculation. A phrase such as “exchange the indices” can replace a paragraph. If the general formula is already shorter, keep it.

Use the following passages **in place of** case lists, indexed tuples and repeated proofs when expanding the note.

## Short repetitions (§§1–3)

| Show once | Finish the argument with |
|---|---|
| A syntactic morphism distinguishing two base idempotents | Take the product over the finitely many pairs. |
| Moving one endpoint in normalization | Either endpoint may move within its component by equivalence at the edge level. |
| Restoring one identical sibling at the same parent | Undo the deletions in reverse order. |
| Lifting a maximizing cut to one other representative | Lift the same cut to every representative before taking simultaneous limits. |
| Splitting a merge in the first copy of $hh$ | In the second copy drop the first flank and prepend $g$, using $g(s,e')=g$. |
| Excluding one missing label on a sufficiently fine class in (1) | Take the largest index needed for the finitely many labels and arities. |
| Cutting after the last qualifying child in the factorization proof | Repeat on the suffix. No later first limit can be equivalent to an earlier one, or the later first children would eventually have qualified at that earlier cut. |

## Attainment (§3)

**One continuation replaces a list of decompositions.** Take one equation $xp=y$. If $y=xa\delta e\notin xF$, ask for
$$
xp=xa,\qquad (xa\delta)q=y.
$$
Then $x(p\delta q)=y$. Split every equation that needs it, keeping both children in the parent’s group. One split suffices for the strict increase in the number of equations.

**One pair replaces the case analysis.** For distinct parents in one group, take the direction that needs both missing factors. If the right child of $j$ reaches the left target of $j'$ via $f\in F$, then
$$
x_ja_j\delta_j f=x_{j'}a_{j'}
\quad\Longrightarrow\quad
x_j(a_j\delta_j f\delta_{j'}e_{j'})=y_{j'}.
$$
The multiplier lies in $B$. Omit the prefix or suffix when the child already has the parent’s context or target. Exchange $j,j'$ for the reverse direction. Siblings use $y\notin xF$.

At a cut the same reasoning takes one sentence. A comparison on the left extends by the chosen suffix of $j'$, one on the right by the prefix of $j$. There is no need to index the groups in either calculation.

**One merged entry replaces coordinatewise multiplication.** With $p=LfV$ show only
$$
L_a f_a(V_a m L_b)f_b V_b=p_a m p_b.
$$
Every untouched entry is restored by $LfV=p$. Repeat at the same idempotent for the other split pairs, using the rule for arbitrary premises.

**Where to return to the full statement.** Within one group the targets are distinct, so each group contributes at most $N$ equations and together they contribute at most $rN$. After a strict increase at $dhd$, invoke induction once for the enlarged list at $d$ and transfer it with the old labels to $h$. Separate applications of goodness could give different words in the same $\alpha$-class.

The proof for a missing type loses its hypothesis after the first copy. The one-branch theorem, once proved, *can* be iterated. In §4 append one branch at $z$ and finish with “Repeat for each distinct label of this type, at most $N=|K_S|$ copies in all, keeping $z$ and all previous labels.”

## Soundness (§4)

**One source branch replaces a family of diagrams.** Duplicate all affected branches of the source and fix $H$ for the entire premise. Follow one branch $a$ through the comparison at $f(a)$. Give the two level cases once. Then write

> Repeat for every affected branch, even when the images coincide. In a fixed order put $x=v'\prod_a v_a^\omega$.

For an arbitrary $a$, split this same $x$ at its designated power and do the lifting calculation once. For the context equality check one insertion with arbitrary contexts. At every insertion the prefix ends in a root in $H$, so $\mu(dh)=\mu(d)$.

**One path suffices for the rank.** Trace an arbitrary new path to an old one. For the middle map at $j>1$, the initial term on a $(j-1)$-path gives way to two smaller terms, or just one on the trivial path. Taking the maximum preserves the strict decrease since there are finitely many paths. For replacement in §6 the source paths stay fixed and costs can only decrease. Include every candidate in the threshold before choosing a successful one.

## Arbitrary trees (§6)

**One traversal replaces indices for nested copies.** Use one realization of the expanded tree. On one block path at most $n$ of the $n+1$ traversals have a change among the first $n$ languages. Keep an unchanged traversal and repeat in its retained branches. Transitivity gives the outgoing comparisons. Take simultaneous limits on the original vertices.

**One level replaces a tuple of deletions.** At level $j$ delete all root branches if any is larger than $U_j$. Do this for every higher level. On one subsequence fix the deleted levels and the bounded remainder. At the limit append $U_j$ once per deleted level. It receives every deleted branch there and strictly lowers the largest size.

**One vertex replaces a simultaneous choice of maps.** A top vertex may use any matching joined root. Each such root reaches every possible image of an outgoing ordinary $i$-branch, and only higher costs count there. Thus failure gives one vertex failing at every joined root.

**Covering.** If no cover exists, for each $n$ some word of $X_0$ has an intersection as in §1 meeting every target. Otherwise those finitely many intersections give a cover. Choose a witness in one $X_a$ and repeat for the other targets with that same word. Take simultaneous limits.

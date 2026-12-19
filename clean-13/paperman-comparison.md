# Three proofs of the common-witness theorem

This comparison describes the original versions of I–III. For the revised
third note and the direct automaton proof see [III and IV](paperman-iii-iv.md).

I would base the full paper on **III**. The first note has the most elegant
individual argument for descent. The third has the clearest account of what
the algorithm computes and why a finite budget suffices.

## Length

| Note | Pages | Main argument | Group extension | Depth estimate |
|---|---:|---:|---:|---|
| I. [Sets and two approximations](paperman.pdf) | 4 | 15,477 | 2,046 | Stops when the bounds agree |
| II. [Tuples and missing arrows](paperman-tuples.pdf) | 5 | 15,440 | 3,154 | $q(q-1)$ |
| III. [Tuples and right multiplication](paperman-ideals.pdf) | 5 | 15,805 | 3,154 | $\binom{q}{2}$ |

The two length columns count TeX characters, including mathematics and
whitespace, from the first section up to the group section, then from that
heading to the end of the body. In II and III, $q$ is the order of the
monoid of one reading on the branch being added. The estimate bounds nested
insertions on that branch. It gives no factor-of-two estimate for running time.

The main arguments are within 2.4% of one another by this measure.
I fits four pages by packing sections together and compressing the group
extension. II and III give each section a page. To compare the two depth
proofs, put page 4 of each side by side. The common paragraph returning
to the profinite word starts less than two PDF points apart. III spends
more words on the argument and uses fewer displayed equations.

## Where the elegance lies

**I — One fact does several jobs.** For $G=F\cup FmF$ with $F^2=F$,
strict enlargement gives $G2^K\subsetneq F2^K$. A single finite-monoid
observation explains why a rule can be deleted without losing its premise
and supplies the induction for attainment and finite approximation.
This is the easiest local argument to reconstruct. The global cost is
keeping track of iterated power monoids, families with selected rules,
and two approximations approaching the same relation. The upper
approximation also gives an explicit separator at stopping, a useful
feature absent from the stated tuple algorithms.

**II — The statement explains the construction.** Each additional
witness takes one position in a tuple. Attainment says that the new
positions may be filled independently above the same profinite word
while all old positions remain fixed. Reversing a comparison attaches
the entire input tuple to a new root. Erasing the lowest level then
explains termination. The difficult part is remembering why the depth
proof maximizes the number of missing ordered arrows over special lists
of equations. The lists are used only to prove that estimate.

**III — Measure progress where multiplication is available.** At an
idempotent insertion input $p$, proofs of two extra readings may be
multiplied while preserving $p$. This gives a semigroup $B$. Its action
on the reading monoid orders the sets $xB$ by inclusion. They need not
be right ideals of the whole monoid. The algorithm stores only tuples.

The proof has two points worth reconstructing on paper.

1. The new reading $d=emf$ makes $d$ reachable from $e$. If this merges
   two already comparable sets, the incomparable pair involving $d,f$
   pays for the step. Finiteness enters through the permutation of the
   positive powers of $d$.
2. Consecutive insertion inputs need not be adjacent in the proof.
   Across the intervening product $Q=LtR$, the identity
   $L p_L p_L t R=Q$ lets one transport an extra reading while keeping
   the whole tuple fixed. This is the same absorption identity used for
   splitting in Section 2.

The second point is the main remaining difficulty in III. It explains
why one counts at insertion inputs and why checking only the new entry
would lose the common witness. I find this easier to recover from the
statement than the maximizing list in II.

## Choice for a full paper

Use III for the main proof. Give the product argument a displayed
factorization showing the ordinary tuple and the extra coordinate in
parallel. Keep I's finite-quotient construction available if explicit
separator extraction is a goal. The [further bound using two-sided
ideals](../proof-search/tuple-right-ideals.md#a-refinement-for-direct-powers)
can be stated separately when discussing cost. The uniform bound in III
already suffices for the theorem.

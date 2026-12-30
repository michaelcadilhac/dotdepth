# Uniform comparisons at the Boolean levels

[Paperman VII](../clean-13/paperman-vii.tex) (source 4a11d418,
[PDF](../clean-13/paperman-vii.pdf) 5d72a3c5) contains the proof
relative to [VI, v66](../clean-14/versions/v66/paper.pdf).
The [prior proof](boolean-all-levels.md) and [audit](boolean-fresh-audit.md)
use a separate highest level. The theorem and uniformity data are unchanged.

## Mathematical changes

1. Start at $k+1$ with $M$ and $\mu$. At all levels allow arbitrary
   shapes, even at $k$. For the goal alone use one vertex with list
   $a$ and active image $a_1$. Apply attainment at the first witness
   for completeness. For soundness request a path visiting
   $1,\ldots,r,1,\ldots$ there. Check every occurrence. Close the
   guessed types under taking a subtree with an active occurrence
   even for $k=1$.
2. Count formal copies of $M$ in the active type and one position,
   plus remaining increases on the current edge. This single cost
   $c_i$ has finite sublevel sets even for $|M|=1$. Doubling decreases
   that cost by one and can increase a lower cost. At each lower level
   the active weight falls on every branch. The multiplier
   $C>\max c_i$ offsets the possible cost increase. See §4.
3. For labels over $q_n\to q$ in $Q_{i-1}$ one label over $q$ dominates
   infinitely many. At $k+1$ take limits of representatives with one
   fixed image. In §2 enumerate labelled shapes realizable above $x$,
   forgetting assignments of classes. At a maximal bad point, one first
   vertex with an uncovered label has a subtree escaping all the first
   $n$ targets. Its limiting class is strictly larger by inner induction
   and bad by inclusion of target lists. Fix a realization of the
   receiving tree, then the image occurrence on a subsequence. For
   costs tending to infinity use its whole subtree by singleton
   attachment. Comparable points project to $q$. For bounded subsequences
   take a constant label and pass to limits. At $Q_0$ a sequence
   escaping the first $n$ occurring labels gives a contradiction.

## Review

Independent audits covered the sequential proof, the cost and the
extension through level $k$. The scientist, auditor and developmental
student checked integrated draft e18d68ef. The revised text fixes the
target realization explicitly, requires the escaping index to be at
least $n$, and distinguishes the smaller inner cost from lower costs.
The same student checked the revised passages in the source and rendered
PDF. No outstanding mathematical objection was identified under VI's
hypotheses. There is no claimed certificate size bound.

## Subsequent search, outside the current note

**A single product in §5.** Put $x_0=(v')^{\omega+1}$. Realize the
merge factor at $x_0h_1\cdots h_s$, even for $s=0$. Every factor
realizes the doubled premise by idempotence. For tree $\nu$, take the
left flank on $x_0,\ldots,h_{\nu-1}$, the usual three assignments at
factor $\nu$, and the right flank on later factors. This gives
$e^\nu(emf)f^{s-\nu}=emf$. Other positions use the premise throughout.
By (1), $\pi(h_\nu)=\pi((v')^\omega)$ for $\nu\ge1$, so the base image
is $\pi((v')^{\omega+1})=\pi((w')^{\omega+1})$. This removes the
empty-forest case, projection and final correction. The product of
different substitution factors still needs VI §6.4.

**One forest per position.** Allow a nonempty finite forest as shape.
Impose the root condition at every root and lift cuts separately.
Each component root may go anywhere in the same target position.
In §2 attach every component below the active occurrence, giving an
ordinary tree. The receiving subtree still contains every image.
At $j-1$ in §3 keep all components under the one occurrence of $p_j$.
At $i<j-1$ put the disjoint union of all old positions on one edge
of multiplicity one, omitting it if empty. Attainment adds that one
forest. The requests transfer unchanged in both directions because
$z\equiv_i v$. There is no extra root to skip. The changed active
weight still decreases on each branch.

The independent auditor verified both alternatives. The student favors
the first and keeping trees for the second. Forest shapes require
distinguishing components of one position from the separate forest of
requests. Keep the auxiliary rooted tree argument even if the positions
are changed. No shorter proof of finiteness was established. Replacing
forests of requests by numerical bounds would add quantification over
the inner requests affordable at each stage. This last idea was set
aside without a separate audit.

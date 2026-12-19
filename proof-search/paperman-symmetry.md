# Symmetry and the bound on multiplicities in Paperman III

This optional refinement of [III](../clean-13/paperman-ideals.tex) changes
the bound on an edge to a subtree $S$. The construction in the manuscript
keeps the simpler bound $|K_S|$.

## Count orbits of possible targets

First fix the bounds inside $S$. Permute the copies on each edge, and
independently do the same within each copy. Write $G_S$ for this finite
group of automorphisms of $K_S$ and $[y]$ for the orbit of $y$. Keep
different edges distinct. With $U(S)=\bigcup_vD_S(v)$ we can take
$$
                     n\le |U(S)/G_S|.
$$
Using the trivial group already gives $|U(S)|$. The smaller bounds
preserve the answer on input trees and attainment for a fresh single
position. Auxiliary families at larger multiplicities may change.

Every $D_S(v)$ is invariant under $G_S$. Diagonals are fixed, and
products and limits commute with translating both factors together.
To permute the result of a merge, lift the permutation to its premise,
replacing the merged slot by the ordered pair of flanks in consecutive
slots. Apply the same internal permutation to both flanks and the middle.
Formally retain the rooted tuples whose every translate belongs to the
original family. These checks prove closure under the rules, so leastness
gives invariance.

## Change the equations only

In III §4.2 take $x_i,y_i\in U(S)$. With $F=R(u)$ require
$$
 x_i F\cap [y_i]\ne\varnothing,\qquad
 x_i F\cap [y_j]=\varnothing\quad(i<j).
$$
The targets occupy distinct orbits. Seek one tuple with $x_i p_i\in[y_i]$.
A single equation with $x_1=1$ recovers any prescribed $m$ by translating
the returned entry within $[m]$, leaving the old tuple unchanged.
All intermediate products lie in the submonoid $U(S)$.

* At a cut write $x_i f_i a g_i\in[y_i]$ with $a$ diagonal. Put
  $z_i=x_i f_i$. A left shortcut reaching $\sigma z_j$ extends by
  $a\,\sigma(g_j)$. A right shortcut extends by the original prefix.
  If the two simultaneous solutions give $x_i p_i=\sigma_i z_i$ and
  $z_i a q_i\in[y_i]$, use $\sigma_i(q_i)$ in the right tuple.
  The independent symmetries of the copies allow all these choices together.
* In an expansion write $x f d g\in[y]$. If the two solutions give
  $xp=\sigma(xf)$ and $(xfd)q\in[y]$, merge around $\sigma(d)$ with
  right flank $\sigma(q)$. A crossing shortcut extends using the translated
  suffix of the later expansion. The sets $F,B$ are invariant, so the
  same product inclusion as in III applies.

The transfer at an idempotent retains the entire tuple. Simon's argument
is unchanged. In the fixed-quotient corollary keep the child families
and their bounds fixed. The sets built from diagonals by products and
expansion are invariant, as are the sets of available middles. The same
translations work on finite derivations.

Define the bounds by height. Compute $U(S)$ before deciding how much
room there is on an edge to $S$, and compute $U(T^+)$ before bounding
a new edge to $T^+$. The latter call spends one increase. In the
termination proof allow a direct child move even at zero remaining
increases. The selected infinite run still avoids all direct child moves.
For the lattice corollary compare the two constructions by height.
Equality on the proper subtrees gives equal bounds before using leastness.

## Why we still multiply tuples

Take $M=\mathbb Z/3\mathbb Z$ with a letter of image $1$. Let $S$ have
one ordinary level-one edge of multiplicity two to a leaf. Merging at
the empty root from three unit positions realizes $(0,a,0)$ and
$(0,0,a)$ for any $a\in M$. Products and diagonals give $U(S)=M^3$.
The transposition cuts the bound on an incoming edge from $27$ to $18$.

Yet $p=(0,1,0)$ and $q=(0,0,1)$ lie in the same orbit, while
$p+p=(0,2,0)$ and $p+q=(0,1,1)$ lie in different orbits.
Thus ordinary tuple multiplication does not descend to orbits.
The proof uses symmetry to count targets. It still multiplies actual
tuples and makes no claim about running time.

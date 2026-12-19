# Paperman III and IV

## After moving the three corollaries

[III](paperman-ideals.pdf) now focuses on deciding separation in concatenation
hierarchies. Its former §§3.2, 4.5 and 4.6 are §§1–3 of
[Three corollaries of Paperman III](paperman-extra.pdf) ([source](paperman-extra.tex)).

| Measure | III | [IV](paperman-transitions.pdf) |
|---|---:|---:|
| Pages | 6 | 5 |
| Prose words (TeXcount) | 2,509 | 2,515 |
| §§1–3 | 1,330 | 1,144 |
| §4, attainment | 778 | 867 |
| §5, group bases | 396 | 500 |
| Inline formulas | 493 | 362 |
| Displayed formulas | 20 | 17 |

The totals include the titles. Section boundaries differ, especially for
the statement of attainment. With the same line width and no page breaks,
III takes about 9% more vertical space. Most of the difference comes before
the proof of attainment. In particular, III must explain why inserting
a middle at the empty word suffices at level one. In IV the identity
already supplies the two endpoint loops.

## Comparison before moving the corollaries

[III](paperman-ideals.pdf) now asks for simultaneous equations
$x_i p_i=y_i$. At a cut the intermediate products are fixed, so the
two sides can be solved independently, just as in [IV](paperman-transitions.pdf).
III proves the needed statement about limits directly and uses the
level-one generators to prove the level-two divisor formula.

| Measure | III, earlier | III, revised | IV |
|---|---:|---:|---:|
| Pages | 7 | 6 | 5 |
| Prose words | 3,070 | 2,841 | 2,515 |
| Ordinary separation | 2,178 | 2,091 | 2,011 |
| Proof of attainment | 885 | 778 | 867 |
| Group extension | 440 | 396 | 500 |

The counts use the same conventions as below. The three extra results
in III occupy 345 prose words. For the shared material the choice now
turns chiefly on whether the reader wants monoid pairs or transitions.
The [symmetry bound](../proof-search/paperman-symmetry.md) is separate.

## Original comparison with the seven-page III

The rest of this file describes III at source hash `fef5d3cf`.

I would start with **IV** for separation from two automata. The student who
read both notes made the same choice. I would use **III** for the algebra of
pairs and the results about finite quotients.

* [III · Common witnesses by tuples](paperman-ideals.pdf)
  ([source](paperman-ideals.tex))
* [IV · Separation by simultaneous transitions](paperman-transitions.pdf)
  ([source](paperman-transitions.tex))

## What becomes easier?

III prescribes one product $p_1d_1p_2\cdots d_{n-1}p_n=m$. The intervening
elements $d_i$ form a sequence minimal under deletion. If two prefix products
ending at $p_i,p_j$ agree, one can delete the intervening part. This gives the
bound $n\le |K_S|$. At a cut, solve first for the left factors and then for
the right factors, using the **new** left factors in the second calculation.

In IV the entries are arrows $x_i\to y_i$. A forward shortcut
$x_i\to y_j$ with $i<j$ would skip part of the list. Without one the
targets are distinct, giving $n\le |X_S|$. At a cut each arrow splits at
specific states. A shortcut on either side extends using the original path
on the other side. The two calculations are independent.

For a concrete link, compose arrows as matrix units. Set
$d_i=(y_i,x_{i+1})$ and $m=(x_1,y_n)$. At a root where the whole list is
feasible, deleting $d_i,\ldots,d_{j-1}$ amounts to using $x_i\to y_j$.
This explains why III counts prefix products and IV counts targets.
The qualification about feasibility matters. In IV a shortcut at a different
root with the same finite image suffices even if other arrows disappear there.

For the initial separation edge, IV counts states of the second automaton.
III counts elements of a common recognizing monoid. Neither quantity alone
bounds the cost of the recursive calls. IV still forms products of state
sets, and both notes keep the bound of each existing edge when copying it.

## What remains technical?

Both arguments use the same comparison with a lower level, termination by
erasing level-one edges, induction on remaining multiplicities, compactness
and Simon's theorem. Both cover group bases and an additional finite
comparison under the hypotheses of §5.

III handles products and the extra finite comparison in the original
algebraic setting. IV must check that endpoints match. In §4 it adjoins
a zero and a unit to form a monoid of paths. In §5.1 it must justify
recording a root image even when the added transition is not a loop.
These are the two places where III is easier.

## Length of the two revisions

| Measure | III | IV |
|---|---:|---:|
| PDF pages | 7 | 5 |
| Full note, prose words | 3,070 | 2,515 |
| Ordinary separation, prose words | 2,178 | 2,011 |
| Ordinary separation, inline formulas | 425 | 293 |
| Proof of attainment, prose words | 885 | 867 |
| Proof of attainment, inline formulas | 184 | 135 |
| Group extension including the finite comparison, prose words | 440 | 500 |

Counts use TeXcount with headings and formulas excluded from prose.
Ordinary separation comprises §§1–4 through attainment, omitting III §3.2.
The attainment rows cover III §§4.1–4.4 and IV §§4.1–4.3, including both
section openings. The rows overlap. III alone includes the level-two
diagonal-divisor algorithm (§3.2), the fixed-quotient multiplicity result
(§4.5) and the characterization by polynomial closure (§4.6).

IV saves 18% of the prose overall and 8% on ordinary separation. In the
proof of attainment the difference is just 18 words. The gain there is
that the same pair of endpoints explains the bound, the split and the merge.

# Paperman III · Shortening one derivation at a leaf

Follow-up to [Paperman III, Section 4.3](../clean-13/paperman-ideals.tex),
source `5a9d17d4`. The manuscript still contains the proof via $s\vdash E$.
Both arguments below dispense with that invariant and its two-pass product
proof. The first uses only the existing finite rules. The second makes
the bound a property of a shortest word.

## Prove attainment first with no bound on the new edge

Fix $\gamma$. Keep the exact families $D$, hence $R$ and $J$, unchanged.
In the **finite submonoids only**, temporarily allow arbitrary positive
multiplicity on the new root edge to $S$. Use the least family satisfying
the same rules. Thus every membership has a finite derivation tree with
binary products, unary merges and letter or unit leaves. A merge middle
is a parameter from $J_{\rho,c}$. Only $c$ has to be idempotent.

For $s=(c,t)$ cover all roots $u$ with $\gamma(u)=c$ and $t\in D_T(u)$
by finitely many compact sets $P\subseteq\gamma^{-1}(c)$ such that **every
nonempty list from $R(P)$ can be appended to $s$**. As in the note,
$R(P)=\bigcup_{x\in P}R(x)$ on the new edge.

* Products of covers work by multiplying lists positionwise. Keep the
  proof of $R(PQ)=R(P)R(Q)$ by splitting and compactness.
* For $c^2=c$, every list from $R(P)J_cR(P)$ can also be appended.
  Request all the flank pairs in order and merge each around its own
  middle. At the unit this gives arbitrary lists from $J_1$, hence from
  $R(\varepsilon)$. Keep the marked-cut proof for a letter.
* Induct on the remaining increases on the old edges. Actual old merges
  inherit the covers of their premises. They leave the appended list
  unchanged and there are finitely many choices of edge, position,
  premise image and middle.
* Use Simon on products of the actual generators as in the note. Binary
  nodes multiply covers. At a node with equal idempotent child images,
  the first-to-last grouping uses $P$, $P^2$ and $P\gamma^{-1}(c)P$.
  The last case works by the second bullet. The finite compact cover
  passes to the closure.

This supplies a finite derivation at each quotient for the desired
single reading. Restore the bound **before** applying recovery.

## Direct shortening

Fix a conclusion with one position on the distinguished edge. Minimize
the sum of multiplicities on this edge at the leaves of a finite
derivation tree. Along any branch multiplicities can only decrease
towards the conclusion, so it suffices to bound the leaves.

At any leaf write the entries as

$$
                  |a_1|a_2|\cdots|a_r|.
$$

Follow the branch to the conclusion, keeping the factors as separate
occurrences even when they are units. At every stage the entries are
the products of the blocks between consecutive surviving bars.

* At a product with a left sibling, insert each sibling entry immediately
  after the opening bar of its block. With a right sibling insert it
  immediately before the closing bar.
* A merge on this edge replaces the chosen interior bar by its middle.
  A merge on another edge leaves the display unchanged.

If $r>|K_S|$, two prefixes of the final product ending immediately before
original occurrences $a_i,a_j$, $i<j$, have equal value. Delete
$a_i,\ldots,a_{j-1}$ and their following bars, including all insertions
at those bars and any middles replacing them. This deletes exactly the
factor between the two prefixes.

Shorten the diagonal leaf accordingly and replay the branch. Skip
merges at deleted bars. At a product project a left sibling onto the
entries indexed by surviving opening bars, a right sibling onto those
indexed by surviving closing bars. Both exterior bars survive. Thus each
remaining block gets exactly one factor, even when its two ends originally
belonged to different blocks. Deletion projects the sibling derivations
without increasing any leaf multiplicity. The conclusion is unchanged
and the chosen leaf is shorter, a contradiction.

This gives $(*)$ and hence attainment. Restoring one bound at a time
proves the finite-quotient corollary even when other root bounds are
still relaxed. No step increases a multiplicity on another edge.

## Alternative via a shortest word

Give each leaf its own letter valued at its diagonal entry in $K_S$,
including unit leaves. Associate a language to each node. Products
concatenate languages on disjoint alphabets. Old merges preserve them.
A new merge with middle $m$ replaces $L$ by $L(bL)^*$ with $b$ a fresh
letter valued at $m$. Every entry on the distinguished edge is the
value of a word in the resulting language.

For each leaf letter $a$, membership of $xay,x'ay'$ implies membership
of $xay'$. Induct on the construction. At a repetition splice the two
$L$-blocks containing the displayed occurrences, keeping the earlier
blocks of the first word and the later blocks of the second.
A shortest word for the required value thus has at most $|K_S|$
occurrences of each leaf letter, by comparing prefix products before
its occurrences.

Any nonempty list of words at a node yields a joint derivation of their
values with the old data unchanged. At products split each word. At a
new merge concatenate all the lists of $L$-blocks, derive them jointly,
then merge within each group around $m$. Old merges lift unchanged.
Every leaf receives exactly the total number of occurrences of its
letter. Apply this construction to the shortest word at the root.

## A sharper bound, independent of the choice of proof

For a finite monoid $H$ let $b(H)$ be one plus the maximum length of a
sequence in $H$ having no proper subsequence with the same product.
The empty subsequence has product $1$. Distinct prefix products,
including the empty prefix, give $b(H)\le |H|$, so enumeration suffices.

One can take $H=K_S$ or even $H=U(S)$. All leaf and middle values lie
in the latter submonoid, since $J_c\subseteq U(S)$. In the second proof
write a shortest word as $x a w_1 a w_2\cdots a w_{r-1} a y$ with all
occurrences of the given leaf letter displayed. Splicing permits deletion
of any subcollection of the blocks $a w_i$, retaining the final $a$.
Their values have no shorter subsequence with the same product. Hence
$r\le b(H)$. The first proof likewise permits any subset of nonfinal
entries and their following bars to be removed.

For $H=(2^{[d]},\cup)$ each indispensable factor needs a private point,
and the singleton sequence attains the bound. Thus $b(H)=d+1$ instead
of $2^d$. Computing $b$ by enumeration may cost more than the saving.

For the cap $b(U(S))$ define the families by height, using the child
monoid **of this same construction**. Compute each child before testing
its incident root edge. When attaching $T^+$, first compute $U(T^+)$.
Both descent and the step to $T^+$ already occur in the termination
argument. Existing edges keep their children and budgets when a new
edge is attached. For Section 4.4 induct on height so equality of the
child families gives identical caps before comparing the two root
families. Attainment still gives the same input answers.

Auxiliary values can change. Take the nonemptiness morphism and let $S$
have one level-one edge of multiplicity two to a leaf. Then $U(S)$
consists of the two diagonal triples. On a level-one edge of multiplicity
two to $S$, the original cap eight permits merging two of three unit
positions around the all-one triple. The new cap two permits no merge.
Thus equality on input trees need not extend to repeated edges.

## Comparison

The student preferred direct shortening. The two independent auditors
accepted both proofs. A trial Section 4.3 using direct shortening, including
the asymmetric projections and deletion of merge middles, counted 508
prose words versus 599 in the note, excluding headings and formulas.
The stronger cap is separate from that comparison.

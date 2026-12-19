# When the minimal ideal replaces the comparison tree

**Separate research on ideal structure.** This identifies when several
levels give the same directed pairs. The [general decidability proof](FUTURE.md#goal-of-the-current-proof-search)
does not use this characterization.

Ordinary hierarchy of [Paperman III](../clean-13/paperman-ideals.tex).
For separation at any level $j\ge2$, the following argument avoids the
tree construction entirely on monoids in $\mathbf{DS}$. It uses the
alphabet and elementary finite monoid theory. A local version applies
to arbitrary monoids. See also [the general comparison bound](paperman-tree-divisibility.md).

## A test on the current alphabet

Fix $B\subseteq A$, $N=\mu(B^*)$, and let $I$ be the minimal ideal of $N$.
Test whether
$$
    \text{every idempotent image of a word of alphabet exactly }B
                       \text{ belongs to } I.                  \tag{1}
$$
Compute the image of the morphism $w\mapsto(\mu(w),\operatorname{alph}(w))$
on $B^*$. This also tests (1) for profinite words by continuity.

Let $P_j(B)$ be the directed pairs witnessed at roots and upper words
over $B$. If (1) holds, take any idempotent $e\in I$ and write
$H_e=eNe$ for its maximal subgroup. Then
$$
 P_j(B)=\left\langle
    \Delta(N),\quad H_e\times H_e,\quad
    \bigcup_{C\subsetneq B} P_j(C)
                           \right\rangle .                     \tag{2}
$$
For $B=\varnothing$ just return the unit pair. Maximal proper subalphabets
suffice in the union. When (1) fails, the original algorithm on $B$
remains available. In (2) restrictions to smaller alphabets decrease a
finite parameter. There is no second approximation or stopping test.

The same equality holds for the realization images of an input tree
with all levels at least two. Replace pairs by tuples and $H_e\times H_e$
by independent choices from $H_e$ at every vertex. The proof for pairs
uses no auxiliary trees.

## Why (2) holds

**Soundness.** Diagonals and products are immediate. A comparison
between words over $C$ is unchanged on passing to $B$: use inclusion
and the retraction erasing letters outside $C$, or restrict the
polynomial descriptions inductively. To realize $(g,g')\in H_e^2$,
choose words $x,y$ of those images. The profinite words
$$
                 x^{\omega+1}y^\omega,\qquad x^\omega y^{\omega+1}
$$
have images $g,g'$ and agree at every ordinary level, by aperiodicity.
For several vertices use one factor per vertex and change the exponent
only at that vertex. This works even if $M$ has nontrivial subgroups.

**Two elementary facts.**

1. Under (1), a product of $|N|$ words, each of alphabet $B$, has
   image in $I$. Two prefix products agree, say $x=xy$, with $y$
   the image of a nonempty string of these blocks. Thus $x=xy^\omega$
   and $y^\omega\in I$ by (1).
2. For $l,r\in I$ we have $lNr=lH_e r$. Indeed $le$ and $l$ generate
   the same right ideal by minimality and finite stability, and dually
   for $er,r$. Write $l=leu$, $r=ver$. Then $lmr=l(eumve)r$.
   Every element of $eNe$ is a unit there since it divides $e$ in $N$
   and the factorization can be sandwiched by $e$.

**Completeness.** Let $u\le_j v$ over $B$. Both have the same alphabet
since $\mathcal W_j$ tests occurrence and absence of each letter.
Assume this alphabet is $B$. A cut $u=xay$ at a marked letter
transfers to $v=x'ay'$ with $x\le_j x'$ and $y\le_j y'$.
Use compactness and closure under marked products as in III §4.3.
Unmarked cuts transfer too.

Read from the left to the first letter completing $B$, cut there,
and repeat. Each completed block is a proper-alphabet prefix and a
letter. Either there are fewer than $2|N|$ blocks and a proper-alphabet
remainder, or we can keep $|N|$ completed blocks at each end with
one middle factor. For profinite $u$, make these cuts in approximating
finite words, taking the last $|N|$ completed blocks from the right
in the long case by the reversed greedy procedure. Pass to a subsequence
fixing the case, the finitely many boundary letters and omitted letters,
then take limits of all pieces. The cuts from the two ends fit because
after the first $|N|$ blocks there remain at least $|N|$ disjoint
full-alphabet blocks.

Transfer these cuts to $v$. Every proper-alphabet piece gives a pair
in a smaller table, and the marked letters give diagonals. This finishes
the short case. In the long case the two flank pairs have both entries
in $I$ by fact 1. Keep those pairs. By fact 2 replace each middle image
independently by an element of $H_e$ **without changing the overall
image on either side**. The resulting pair is in (2).

For a tree, propagate the cuts from the root downwards. All corresponding
pieces have the same alphabet. Use the same two facts at each vertex.

## Consequence for DS

A finite monoid is in $\mathbf{DS}$ when every regular $\mathcal J$-class
is closed under multiplication. For a surjective $\mu$, this is equivalent
to (1) holding on every $B$.

Indeed, suppose $s^2=s$ and $s=xay$. Then $ays$ is in the class of $s$
since $xays=s$. If $t$ is in that class, so is $tays$ by closure.
Consequently $ta$ lies there too, by two-sided divisibility between
$t$ and $tays$. When $s$ is represented by a word of alphabet $B$,
every letter image from $B$ divides $s$. Thus $sms$ lies in the class
of $s$ for every $m\in N$. By the same local-unit argument as above,
$(sms)^\omega=s$, whence $s\in NmN$. This gives (1).

Conversely, let $s^2=s=xay$ in $M$. Spell $x,a,y$ by words and let $B$
be the alphabet of their concatenation. By (1), $s$ lies in the minimal
ideal of $N$ and $a\in N$, so $sas$ is $\mathcal J$-equivalent to $s$.
For $u,v$ in one regular class choose an idempotent $s$ in that class
with $s=tu$. Apply this observation to $a=v$, which divides $s$.
Then $svs=tuvs$ belongs to the given class, forcing $uv$ to belong to it.

In particular for any $M\in\mathbf{DS}$ and all $j\ge2$ the answer is
$$
 \boxed{\displaystyle
   P_j(A)=\langle\Delta(M),\ (s,g):s^2=s,\ g\in H_s(M)\rangle .}
$$
Indeed all the local groups in (2) lie in the corresponding maximal
subgroups of $M$. The pair $(g,g')$ in a common group is the product
of $(g,g)$ and $(s,g^{-1}g')$. Conversely all displayed generators
have the simultaneous witnesses given above. By the same proof a star
of any finite size, or an input tree with all levels at least two,
has the same table for every choice of these levels.

This is a statement about finite images. It does not identify the
underlying preorders on profinite words. It does not assert that DS
is necessary for the tables to coincide. For a local example outside
DS, add a letter mapping to zero to the matrix-unit example in
[the comparison bound](paperman-tree-divisibility.md). The full
alphabet satisfies (1), while the subalphabet generating the two
off-diagonal units fails it.

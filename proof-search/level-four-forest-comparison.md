# The exact joint comparison at level four

Research note. Ordinary hierarchy over the trivial base. The question is
[Section 8 of the nesting study](nesting-depth.md#8-what-is-missing-at-level-4)
(the display with $m,t,z,h$). The manuscript is unchanged.

## Result and scope

Let $U=\widehat{A^*}$, let $\mu:A^*\to M$ be a morphism to a finite
monoid and use $\mu$ also for its extension. Start with the trivial lattice
$\mathcal W_0$ and put $\mathcal W_i=\operatorname{Pol}(\mathrm{co}\,\mathcal W_{i-1})$.
Write $u\le_i v$ for preservation of all $\mathcal W_i$ languages from
$u$ to $v$, and $\equiv_i$ for mutual comparison.

**Theorem.** Let $X$ be the full level-4 family on $\mu$ and $Y$ the
full level-3 family on $X$, defined below. Given $m$ and $t^2=t$, one
can decide exactly whether
$$
 \exists z,h\in U\qquad m\in X(z),\quad z\le_2 h,\quad
 h^2=h,\quad t\in Y(h).                                      \tag{J}
$$
The algorithm also computes $\mathcal T_4$. Its tables use flat products
of copies of
$$
 B=M\times 2^M,\qquad C=M\times 2^B
$$
and a finite content observation. The only unbounded arity is in products.
The result holds for literal membership in the least families, before
taking subsets of their set entries.

The price is important. The number of factors and the height of the
tree specifying which witnesses are shared can grow with the input.
This is a bound on iterated power monoids in a **different** computation.
It gives no constant cutoff in the original saturation. The local lemma
eliminating the idempotent witness works at every level. The finite
calculation below uses one additional fact specific to level 2.

## 1. Families and simultaneous comparisons

For a source $S$ in a finite monoid $K$ and a selection of idempotent
subsets $E$ of $K$, take the least closed submonoid of
$U\times(M\times 2^K)$ containing the letter pairs with scalar $\mu(a)$
and singleton of the source letter value. At level $i$ impose the rules
$$
 h^2=h,\quad p=(s,E)=p^2\in P(h),\quad z\le_{i-1}h,\quad b\in S(z)
 \quad\Longrightarrow\quad r=(s,E\cup EbE)\in P(h)
$$
for selected $E$. Write $P(h)$ for the set of labels paired with $h$.
Use $X_I$ for level 4 with source $\{\mu(-)\}$ and selection $I$, and
$Y_{I,J}$ for level 3 with source $X_I$ and selection $J$. A star in
a subscript denotes all rules at that position. Thus $X=X_*$ and
$Y=Y_{*,*}$. Deleting the rule at $E$ from the **current** selection
gives $P^-$. We only discuss strict outputs $r\ne p$.

Here are the dependencies on the existing proof. In particular no
termination or computation at level 4 is assumed.

* Products preserve comparisons. If $uv\le_i w$ with $i\ge1$, one can
  cut $w=w_1w_2$ with $u\le_i w_1,\ v\le_i w_2$, by concatenating
  finitely many tests and using compactness. Also $u\le_i v$ implies
  $u\equiv_{i-1}v$. Polynomial insertion says
  $e^2=e,\ b\le_{i-1} e\Rightarrow e\le_i ebe$.
* The families split exactly, $P(uv)=P(u)P(v)$. They are the closures
  of products of the unit, letters and actual strict outputs. These
  generators form a compact set, since their witnesses satisfy closed
  conditions with finitely many choices of labels. At a strict output,
  $pr=rp=r$ and $p\in P^-(h)$. For deletion use the strict decrease
  of $|E2^K|$ under an enlargement, as in
  [Section 3](nesting-depth.md#3-a-modified-algorithm-with-one-layer-at-level-2-and-two-at-level-3).
* For a full current selection, the greatest set at $u$ is exactly
  $\bigcup_{u\le_i v}S(v)$. We use both directions, including attainment
  at that very $u$, with possibly restricted source $X_I$.
  See [Appendix A](nesting-depth.md#appendix-a-why-the-greatest-set-is-attained)
  for the structural proofs.
* The values at the empty word and at each letter are canonical.
  At levels at least 2 the words above either literal are just that
  literal, by equality of scattered subwords. At the empty word there is
  no first strict enlargement, since its middle can only be the empty
  word with its unit value. Formally restrict the family at the isolated
  empty word to the unit, first for $X$ then for $Y$. The remaining
  relation still satisfies the rules. Products tending to a letter
  eventually have only one nonempty generator, that letter.

A finite rooted tree specifies a family $X_I$ or $Y_{I,J}$ at each
vertex. Its table contains the vectors of labels realized by a simultaneous
choice of profinite words, one per vertex, with **parent $\le_2$ child**
on every edge. In particular all children use the same parent. Record
also the content of the root. This is the content of every vertex, by
$\equiv_1$. The observation does not change $\mu$, the families or their
selected rules.

Write $P$ for the head family, $\mathcal F$ for the list of child
subtrees and $D(u)$ for the set of vectors realizable in $\mathcal F$
with each child root above $u$. The empty list has the one empty vector.
An assignment at root $u$ has possible vectors exactly $P(u)\times D(u)$.
This relation is compact and splits at every cut of $u$. Indeed propagate
the cut down the edges and split the labels at the resulting cuts.
Conversely multiply assignments vertex by vertex. In particular
$$
                          D(uv)=D(u)D(v).
$$
The sets $D(u)$ are used only in the proof. The computation never asks
for them at a profinite input.


## 2. When can one power an upper witness?

**Rotation lemma.** For every $i\ge1$,
$$
 w^2\le_i w
 \quad\Longleftrightarrow\quad
 w=L f R,\qquad f^2=f,\qquad RL\le_i f
 \quad\Longrightarrow\quad w\le_{i+1}w^2.
                                                        \tag{1}
$$
In particular $w\le_{i+1}w^\omega$. If a label at $w$ is given in
any compact multiplicative relation that splits at every cut, the
factorization can be chosen with the label at $f$ idempotent, and
with the three labels multiplying to the given one.

**Proof.** A displayed factorization gives $w^2\le_i w$ by multiplying
$RL\le_i f$ on the two sides. Polynomial insertion gives
$f\le_{i+1}f(RL)f$ and hence $w\le_{i+1}w^2$.

For necessity induct on $i$. We have $w\le_i w^2$, trivially at $i=1$
by scattered subwords, and otherwise by applying the preceding level
to $w^2\le_{i-1}w$. Thus $w^n\equiv_i w$ for every positive $n$.
Split the upper word in $w^n\le_i w$ into $n$ pieces, each above $w$.
Every nonempty interval product is still above $w$.

Split the prescribed label as well. In any fixed finite quotient, color
pairs of interior cuts by the quotient image and label of the intervening
product. For large $n$ a monochromatic triangle gives a nonempty interior
interval idempotent in both components. Pass to limits along increasingly
fine quotients, keeping the three labels fixed. This gives
$w=A f B$ with $f^2=f$, idempotent middle label, and $A,f,B\ge_i w$.
Since $A,B\equiv_{i-1} f$, insertion at the two ends gives
$$
 f B A f\ \le_i\ (f A f) B A (f B f)
          = f w^2 f\ \le_i\ f .
$$
Take $L=A f$ and $R=f B$. Duplicating the middle preserves both the
word and the prescribed label. This proves (1).

**The upper witness criterion.** Let $P$ be any closed multiplicative
relation with finite labels, and let $t^2=t$. For every $i\ge1$ and
fixed $z$ we obtain
$$
\begin{aligned}
 &\exists h\quad z\le_{i+1} h,\quad h^2=h,\quad t\in P(h)\\
 &\quad\Longleftrightarrow\quad
 z^2\le_i z\quad\text{and}\quad
 \exists v\quad z\le_{i+1}v,\quad t\in P(v).
\end{aligned}
$$
Necessity uses $z\equiv_i h$. Conversely take $h=v^\omega$.
Indeed $z\le_{i+1}z^\omega\le_{i+1}v^\omega$ by (1) and closedness,
and the idempotent label persists. Thus the extra check concerns
the *lower* word alone. Neither splitting nor attainment is needed
for this corollary.

**Consequence for a tree.** Suppose all edges are at level $i$ and we
want a given vector at some root $w$ with $w^2\le_i w$. Make two
independent calls. In each call add to the original root one more
child, a copy of the **entire** tree. Write the two assignments as
$R\to f_1$ and $L\to f_2$, displaying only the new edges. Write
$b_R,b_L,b_1,b_2$ for the four whole-tree vectors. Check
$$
             d=b_1b_2=d^2,\qquad b_L d b_R=\text{requested vector}. \tag{2}
$$
Necessity follows from (1) by cutting the assignment at $f$ along
$RL\le_i f$ and propagating the cut through its descendants. For
sufficiency put $F=f_1f_2$ and use $w=L F^\omega R$ with products
and powers taken on the whole assignments. Indeed
$$
 F^\omega RL F^\omega \le_i F^{\omega+1}\equiv_i F^\omega .
$$
Thus $w^2\le_i w$. Only the **product** $b_1b_2$ has to be idempotent.
The equivalence of consecutive infinite powers here is for the hierarchy
preorder, not for $\mu$. For completeness, each hierarchy language has
eventually constant membership on $x v^n y$ uniformly over profinite
$x,v,y$. Induct on the level. In a marked product with $k$ marks, for
large $n$ one unmarked factor contains more than the preceding level's
threshold plus one consecutive whole copies of $v$. Add or remove one
there, leaving the test unchanged. The cuts can be aligned first on
finite approximants and then by compactness. Finite unions and complements
preserve a uniform threshold. This proves the equivalence.

**The easier test at level 1.** For a tree with level-2 edges, a root
$w$ with $w^2\le_1 w$ is exactly a root having all finite scattered
subwords over its content. Indeed iterate the inequality and take one
letter per copy. This condition is shared along every edge. To test for
such an assignment, take three entries of its ordinary tree table with
vectors $a,d,b$. Require $d^2=d$, product $adb$ the requested vector,
and the middle content equal to the total content. Power the middle
assignment to prove sufficiency. Conversely cut $w$ into arbitrarily many
pieces of full content, using a scattered subword repeating a listing of
its letters. Split the vector and use a monochromatic triangle on the
finite vector products. Empty content uses the unit.

In particular, by the upper witness criterion, (J) is exactly the
two-vertex tree $X\to Y$ with the level-1 test at its root.

## 3. Computing a tree table

It remains to compute ordinary tables with all edges at level 2.
Order the head families by ranks
$$
 X_k < Y_{k,0}<\cdots< Y_{k,N}< X_{k+1}
$$
where subscripts here count selected rules and $N$ is the number
available in the second selection. Use consecutive nonnegative integer
ranks. Give a tree weight the maximum, over its root-to-leaf paths,
of the sum of $3^{\mathrm{rank}}$ along that path. We compute by induction
on this integer. At a fixed weight we use a second induction on the
height of a factorization of the head. Repeating a child forest as
siblings does not change the weight.

The following elementary observation will be used twice. In a finite
monoid, if $V^2=V$ as a set and $d\in V$, then
$$
                d=p e q,\qquad p,e,q\in V,\qquad e^2=e .       \tag{3}
$$
Write $d$ as an arbitrarily long product in $V$ and use a monochromatic
triangle on interior cuts, colored by interval products.

### The initial entries

For the empty word and letters use the canonical labels at all vertices.
We now give the entries covering a strict head generator $r$ at $h$ with
premise $p$ and middle $b$. In the algorithm enumerate the finite choices
of rule, $p=p^2$, $b$ and $r$ according to the displayed rule of Section 1.
All tests retain a specified common content.

Suppose the desired child vector is $d\in D(h)$. Since $h^2=h$,
$D(h)^2=D(h)$. Use (3) to guess $d=l e q$ with $e^2=e$.
Ask for $(p,l)$ and $(p,q)$ in two independent ordinary tables with
head $P^-$ and the original child forest. It remains to get $(r,e)$.

* **Head $Y_{I,J}$.** Ask for a tree with head $X_I$ of label $b$,
  one child $Y_{I,J}^-$ of label $p$ and the old forest of label $e$
  below that child. Use the level-1 test of Section 2. Necessity uses
  deletion at $h$ and the original witness $z\le_2 h$. Conversely the
  returned child word $v$ satisfies $v\le_2 v^\omega$ by (1), so its
  parent is below $v^\omega$. The premise and the whole forest survive
  powering because $p,e$ are idempotent. Apply the actual rule at
  $v^\omega$.
* **Head $X_I$.** Write $X_{I'}=P^-$. Ask for a head $Y_{I',*}$ with
  label $(b,K)$, $p\in K$, with the old forest of label $e$ below it.
  Require the root $z$ to satisfy $z^2\le_2 z$, using the two ordinary
  calls (2). For necessity, $z\le_3 h$ gives $z\equiv_2 h$, hence the
  condition and $D(z)=D(h)$. Full attainment at $z$ supplies $K$
  containing $p\in P^-(h)$. Conversely $p\in K$ gives a *single*
  $v\ge_3 z$ with $p\in P^-(v)$. By (1),
  $z\le_3 z^\omega\le_3 v^\omega$. The children above $z$ work
  above $v$ by $\equiv_2$, and at $v^\omega$ by powering. Apply the
  actual rule at $v^\omega$.

Multiply the left, central and right assignments. Their head label is
$prp=r$ and their child vector is $l e q=d$. The resulting head word
need not be the original $h$. We have proved both that every actual
generator assignment is covered and that every entry produced has an
actual simultaneous realization in the stated families. This distinction
is also used at larger heights.

Every call above replaces the head by at most two smaller ranks on
each path, even when (2) duplicates the entire tree. Hence it strictly
decreases the weight.


For $X$ alone one can even omit (3) and use the whole vector $d$
in the rotated test. Indeed $z\equiv_2 v^\omega$, so the original
children at $z$ work unchanged at $v^\omega$. The uniform argument
above treats both heads.

### Products and limits

Use Simon's factorization forest theorem for products of head generators
with images in the finite monoid of head labels **including content**.
Only these finite images matter for building a factorization. Use a
height bound $H$ from that theorem, with generators at height zero.
At each height our entries are simultaneous realizations, and cover
all assignments whose head is a limit of products of generators with
factorizations up to that height. They may already cover more. At $H$
this gives equality with the desired table.

At height zero use the initial entries. At height $s>0$ retain the
previous entries and take products. Also do the following for each
idempotent head label $t$, writing $A_t$ for its content.

1. With the same head and **two** copies of $\mathcal F$ as children,
   take a nonempty product of entries at height $s-1$, all of head
   label $t$. Write the result as $(t,e,f)$ and require $e^2=e,f^2=f$
   in the product of child label monoids.
2. Take a vector $x$ by choosing an arbitrary occurrence in the full
   table of each independent child subtree, of content contained in
   $A_t$. These are calls of smaller weight.
3. Add $(t,e x f)$. Close under products together with the other entries.

For soundness take a common head $v$ for $(t,e,f)$. Power its assignment
to get both vectors above $v^\omega$. If a child root for $x$ is $y$,
then $y\le_1 v^\omega$ by content, so
$$
                        v^\omega\le_2 v^\omega y v^\omega .
$$
Use the two corresponding child roots above $v^\omega$ in place of
the flanks on the right. Multiply all descendants accordingly. This is
where the two copies must use one common head, and where the argument
uses level 2 specifically.

**Coverage at height $s$.** Induct simultaneously for all child forests
at the current weight. A bounded number of children in a factorization
node is handled by taking convergent subsequences and splitting the
desired assignment at the limiting cuts. For unbounded arity the children
all have the same idempotent head label $t$, fixed along a subsequence.
These children of the factorization are products of generators. They
are distinct from the child subtrees in the comparison request.

On the compact closure of possible lower-height child products of label
$t$, choose a finite partition into relatively clopen pieces, with a
representative $v$ for each piece such that
$$
                 D(u)\subseteq D(v)\quad\text{throughout the piece}.
$$
Indeed for each $v$ this condition is open in $u$ by closed membership
and finiteness. Refine a finite subcover to a partition and retain the
chosen witnesses, which need not belong to the smaller pieces. Assign
the bound $D(v)$ to each product in its piece. It remains valid at
limits inside the piece. At a representative any **two** members of
the bound are simultaneously available, so the height $s-1$ hypothesis
applies with a repeated forest. Simply taking the actual sets before
passing to limits would give the wrong inclusion. For example, with
unary parity and no rules, $a^{(2n)!}$ has no odd level-2 upper word,
whereas $a^\omega$ has $a^{\omega+1}$.

Group consecutive products into blocks of a fixed length and a short
tail. Choose the length by finite Ramsey so that each block has a
nonempty interval whose assigned bounds multiply to an idempotent
set $V$. Color the block by one such $V$. This is a proof of coverage.
Neither these sets nor the Ramsey length are computed in the algorithm.

Induct on the number of block colors present in the sequence of products.
With no blocks the length is bounded. Otherwise retain the first block
and the last block of its color. Pass to subsequences fixing the color,
the chosen cuts, the pieces of the partition in the retained blocks
and whether any intervening products occur. Take limits individually
within these bounded blocks. The suffix after the last retained block
has fewer colors. If only one block was retained, use the lower height
on it and the induction on colors on the suffix.

With two distinct blocks, consider the two chosen intervals. The
outside pieces of the retained blocks have bounded length. For the
part from the beginning of the first interval to the end of the second,
the desired child vector splits as
$$
                    a\,m\,b,\qquad a,b\in V.
$$
Here $m$ is realized above the limit of the intervening products.
If there is no intervening product, just use the two bounded intervals.
Otherwise all child roots for $m$ have content $A_t$. Write by (3)
$$
             a=l e p,\qquad b=q f r,\qquad e^2=e,\quad f^2=f,
             \qquad l,e,p,q,f,r\in V.
$$
Each of these vectors factors through the bounds of the first interval,
by definition of $V$. In particular factor $e,f$ simultaneously, using
the same representative at each position. The lower-height computation
with two copies, followed by multiplication, gives $(t,e,f)$.
The other four vectors separately occur with head $t$ by the same
argument with one copy.

Discard the heads for $p$ and $q$. The independent child tables therefore
supply $x=p m q$ by products. The new entry and the two outside products
now give exactly
$$
                  (t,l)(t,e x f)(t,r)=(t,a m b).
$$
All terms outside this portion have already been handled by lower height
or fewer colors. This proves coverage. Empty portions are omitted.
The argument also works with no child requests, using the empty vector.

### Termination, interpretation and cost

All calculations are finite. The two-copy call lowers the factorization
height at fixed weight, every other recursive call lowers the weight,
and the finite product closures stop at equality. The head height bound
is independent of the child forest. No call uses a bound on the height
of the *whole assignment monoid* as its factorization height.

This gives (J) by Section 2. For the final answer one can simply run the
one-vertex $X_*$ table and take subsets of its second entries. By attainment
the result is precisely
$$
 \mathcal T_4=\{(s,E):\exists u,\ \mu(u)=s,\quad
                        E\subseteq\mu(\uparrow_4 u)\}.
$$
Alternatively (J) enumerates the strict outputs of full $Y$. For **exact**
strict outputs of $X$ the root of the $Y$ test must still be checked as
in (2). An unrestricted occurrence with $p\in K$ gives a word above the
root with label $p$, but that word has not been shown idempotent.
The rotation argument supplies exactly the missing implication.

For a coarse size estimate let $R$ be the largest rank and let $H$ now
bound both possible head heights. Starting from a tree of one or two
vertices, along a call path there are at most $2\cdot 3^R$ strict weight
decreases and at most $H$ consecutive height decreases. A step at most
doubles the tree size up to an additive constant. For the ranking above
we can take $R\le(2^{|M|}+1)(2^{|B|}+2)$. Indeed there are at most
$2^{|M|}$ choices of a set to which an $X$ rule applies and $2^{|B|}$
for a $Y$ rule. The number of selections themselves is unnecessary
in the rank. With the linear Simon bound in the head monoid size this
gives an elementary, albeit very large, upper bound for level four.
Even enumerating all typed trees up to this size, all their label vectors
and all finite products required by the tests stays elementary. The
calculation uses no tower of power monoids growing with the number of
recursive calls.

## 4. What carries to higher levels?

The rotation lemma, the two-call test (2), and cut transfer for the
whole vector work at every positive level. They isolate one distinction.
The quantifier “there is an idempotent upper word” is stronger on its
face than “there is an upper word with idempotent label”. An extra
condition on the lower word lets us pass from the latter to the former,
without recognizing idempotence by a finite quotient.

The limit step is different. With level-$a$ edges it would need
$y\le_{a-1}v^\omega$ for the middle child root, simultaneously at
one host for all the children, or another proof of the sandwich
comparison. At $a=2$ content suffices. At $a=3$, take
$v=(ab)^\omega$ and $y=vav$. The contents agree but $y$ contains
$aa$ and $v$ does not. The condition $y\le_2 v$ fails, and so does
$v\le_3 v y v$ by the level-3 test avoiding $aa$.

One possible next step is to use a power coordinate for each direct
child, over the flat product of its subtree labels. Cut transfer makes
the subtree relation a legitimate source for attainment. This would
move the next comparison one level down. In a proof by rule deletion
one must still control what happens to the **restricted** carried sets
when the parent is replaced, and how large the new subtree products
become. Attainment for a full coordinate alone does not justify either
claim. The present result does not assert a bounded-depth algorithm
for all levels or a corresponding result for a nontrivial group base.


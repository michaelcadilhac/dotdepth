# Can finite generation prove soundness on its own?

Read with [Paperman VII](../clean-13/paperman-vii.tex) (00e3fb28)
and [the finite quotient calculation](boolean-advance.md). No change
to VII. The quotient calculation selects the family and produces merges
passing the checks. The direction from those checks to actual agreement
still uses VII §§4–5.

## Failure of the direct lift

Over the trivial base on $\{a,b\}$, $\le_1$ on words is the scattered
subword order. Keep all factors of $aa,bb,aba,bab$ and send every other
word to zero. Identify
$$
 m=[aa]=[bab],\qquad n=[bb]=[aba].
$$
These identifications are compatible with multiplication since all four
words go to zero in any nonempty context. The quotient $q$ has eight
elements, represented by $\varepsilon,a,b,ab,ba,aa,bb,0$.

The projected comparison $P_1(q)$ admits $m,n,m$ via $aa\le_1 aba$ and
$bb\le_1 bab$. No such path lifts. Both preimages are finite, so even
profinite witnesses belong to these two-element sets. Each step would
strictly increase length, and the only available lengths are 2 and 3.

This affects generation itself. Take $\mu=q$ and one level-one position
with a single vertex bearing two occurrences. Above the identity, the
pair $(m,n)$ passes the finite agreement test. Merging two unit positions
around this pair gives $(1;(m,n))\in D^q(1)$. The corresponding position
is impossible at any genuine root.

This example concerns unrestricted lifting at a finite quotient. It does
not refute the stopping criterion, which also uses the uniform recognizer
of the substitution languages. In particular it is not a false positive
for the goal test.

The other attempted shortcut, refining all positions by one common
number of moves, also misses a dependency. At $j>1$ reaching the
$p_j$ occurrence from the comparison root consumes one lower move.
From that occurrence we still need the whole old continuation at the
original depth. The following construction distinguishes the two moves.

## Even a passing precision need not lift the chosen representatives

Take $k=1$, the trivial base, and $\mu$ recording the parity of the
number of $c$'s over $\{a,b,c\}$. Fix the finite family $F$ of
[the advance calculation](boolean-advance.md), including the two-image
goal, and its uniform recognizer $\alpha$. Choose a quotient $q_0$
refining $\alpha$ so that every $E_T^{q_0}$ used at a root projects
exactly onto the true relation modulo $\alpha$. This is possible by
convergence for finitely many types.

Every refinement $q$ then passes the stopping checks. Indeed an entry
of $E_T^q$ above $r$ projects to $E_T^{q_0}$, hence occurs genuinely
at some $h$ with $\alpha(h)=\alpha(r)$. For each occurrence, take its
representative $z$ above $h$. Attainment gives its label together with
its subtree at $z$, and projection to $q$ supplies the required check
at level one. This argument says nothing about the original choice of
representative in $Q$.

Choose a common idempotent exponent $N\ge2$ of the image of $q_0$.
It is even by the parity coordinate. Put
$$
 D=a^N b^N c,\quad X=a^{3N^2} b^N c,\quad Y=a^N b^{3N^2} c,
$$
$$
 u=XD^{N-2}X,\quad u'=XD^{N-1}X,\quad
 v=YD^{N-1}Y,\quad v'=YD^{2N-2}Y.
$$
All blocks have the same $q_0$-image. Thus $q_0(u)=q_0(v')$ and
$q_0(u')=q_0(v)$, with parities zero and one respectively.

Repeat the factor construction on these four words, identifying $u$
with $v'$ and $u'$ with $v$. Indeed the two $X$-words have at least
$6N^2$ occurrences of $a$ and at most $2N^2$ of $b$, and conversely
for the $Y$-words. There is no scattered subword comparison between
families. Within either family the two runs of length $3N^2$ are at
different distances in the two words, excluding factor containment.
All four are therefore maximal factors.

Take the joint morphism $q$ with $q_0$. This refinement can occur in
the calculation by including the factor morphism next in the enumeration
defining $\eta_s$. The resulting two classes $m,n$ have preimages
$\{u,v'\},\{u',v\}$. The only strict comparisons among the four words
are $u\le_1u'$ and $v\le_1v'$. Again there is no lift of $m,n,m$.

Yet the merge from two unit positions at the identity now produces the
actual goal label $(0;(0,1))$ using $m,n$. The label is genuine even
at $\varepsilon$, using $c^\omega,c^{\omega+1}$, which have the same
finite scattered subwords. Thus a passing calculation can require a
change of representatives even for the goal. This does not rule out
a different proof constructing such representatives.

## A candidate replacement for §4

At $k+1$ use $*$, always applicable and requiring $\mu(x)=t_0$.
At level $i$ take a bound
$b\in\mathbb N\cup\{\infty\}$ and a nonempty list of inner approximations
$A_0,\ldots,A_d$. This approximation applies to a type if $c_i\le b$
and $A_0$ applies to the active type.

Require $A_0$ at $x$ on the active label. If $d>0$, in each position,
for every occurrence $o$ whose type admits $A_1$, choose $y\ge_i x$
satisfying $(\infty;A_1,\ldots,A_d)$ on $t^o$, the label with $o$ active
and its whole subtree as one position. These conditions respect products
and limits.

If $t'$ dominates $t$, applicability transfers to $t'$ and satisfaction
back to $t$. When $b=\infty$ omit the outer cost inequality in this claim.
Indeed every required occurrence maps to a required one. Restrict the
map to their subtrees and induct on the tail, whose outer bound is
infinite even if the new outer cost has increased.

Induct on these approximations. Allow a decrease of the bound, or replace
the first list entry by zero, one or two smaller entries, resetting the bound
arbitrarily and keeping the list nonempty. This terminates by induction on
the levels. Infinitely many replacements would give an infinite line of
descent among the entries (each has at most two children). Otherwise only
the bound decreases.

At a merge on level $j$, follow the first entries down to
$(b;A_0,\ldots,A_d)$ at $j$. For the premise lower $b$ to $c_j(p_j)$.
For each required occurrence in the merged position use
$(\infty;A_1,\ldots,A_d)$ on $z_j$. Both approximations are smaller.
If $j>1$, at $j-1$ for the comparison, replace the first entry by these two in
the order $z_j,p_j$. In all other steps back to level one, replace only
the first entry by its revision. Reset all outer bounds to infinity.

For $j>1$ a realization of this comparison at $z$ therefore gives at $p_j$ a
single witness $v$ satisfying
the premise approximation, with the old level-$(j-1)$ requirements
above it. Further down ignore the extra root and use $z\equiv_i v$.

## Changes still needed in §5

In (2) quantify over all approximations applying to the type. Induct
as above, factor using the same approximation on each factor, and handle
a merge by taking one comparison per required occurrence of its merged
position. The comparison gives $z$ satisfying the tail on the re-rooted
middle and $v$ satisfying the full lowered premise, exactly as in §5.
For $j=1$ use the two languages and induction separately. For $j>1$
transfer back from the dominating label. In particular, when the new
$p_j$ node is selected, the rest of its list imposes all old obligations
on its descendant occurrences, even when several lie on different branches.

Write $e^o,m^o,f^o$ for the three labels re-rooted at occurrence $o$.
They have the same type. At $b_\nu,h_\nu$ the premise gives witnesses
for the two flanks with the same tail. Their product around the middle
witness therefore satisfies the tail on $e^om^of^o=(emf)^o$ by coordinatewise
multiplication. It lies above $b_\nu z_\nu h_\nu$, hence above $h_\nu$,
by compatibility and VI's comparison. Use the same product
$(v')^{\omega+1}h_1\cdots h_s$ as VII. For occurrence $\nu$ use its left
flank before factor $\nu$ and its right flank afterwards. Retain the
argument for (2), including the case of no required occurrence.

Use infinite bounds and singleton lists below level $k$. At $k$ use
$d+1$ stars to obtain any prescribed path of $d$ steps by taking successive
occurrences at the only vertex.

This alternative removes arbitrary forests and the formula for numerical
rank. Its bounds and lists describe how much of a continuation has to
be realized. They are independent of the quotient $q$. The product
proof, and in particular its common choice of $v$, is still needed.

## Assessment

An independent scientific check confirmed both examples. The auditor
checked the list induction and a second proof quantifying over families
of sets of possible roots. That second proof needs a domain of types
for each family and an induction hypothesis quantified over arbitrary
lower-level continuations. The list version specifies the continuations
directly. Reusing VI's termination proof on the original forests would
still require explaining how the costs change when a child becomes active.

The developmental student preferred the list version after reading the
concrete sketch and checking the clarifications. The expected saving
concerns §4 alone. The changes to §5 have not been typeset or measured.
Adding the finite quotient algorithm would still lengthen VII.

## Integration in the two notes

[VI §3](../clean-13/paperman-vi.tex) now lifts finitely many comparisons
to a single idempotent of a nonempty subsemigroup closed under limits.
Starting the product with an arbitrary member of the subsemigroup covers
the empty list too. VI applies this to the roots of one idempotent premise.

[VII §§4–5](../clean-13/paperman-vii.tex) use the lists above in place
of forests and numerical rank. Take all roots satisfying the lowered
premise as the subsemigroup. Only the initial root $v'$ has to match the
prescribed power. The common idempotent $h$ then gives the root $v'h$
for the merge. The two parallel searches are unchanged.

The scientific audit of VI `fa7fb827` and VII `549673a2` checked the
induction, the common premise and preservation of the base power.
The student asked us to specify which occurrences admit the next step,
to explain why VI treats several middles, and, like the auditor, to
match merge roots under $(\eta_i,\mu)$ in VI §3.1. The student confirmed
all three repairs in the regenerated pages of VI `3068ea8d` and VII
`26456fbb` (TeX SHA-256 prefixes). Both PDFs retain their previous lengths
of eight and four pages respectively.

# Two edges can have incompatible minimum depths

Use rule (1) of [Paperman III](../clean-13/paperman-ideals.tex) in the
ordinary hierarchy. Take a chain of two edges $A,B$, in that order from
the root, both of level two and multiplicity one.

**Claim.** There are a finite morphism $\mu$, a fixed profinite root $u$
and a tuple $t$ whose minimal feasible budget vectors are exactly
$(1,2)$ and $(2,1)$. This holds at every single finite quotient
$\gamma$ refining $\mu$ with root image $\gamma(u)$, in $D_T(u)$, and
even after taking the union over roots.

The example uses the parity test on nested intervals from
[the nesting study](nesting-depth.md). An insertion on $B$ can occur
only inside the middle supplied to an insertion on $A$. We use the
choice of that middle to trade one depth for the other.

## Three images

Take letters $a,b,c$ and a marker $s$. In each of the following three
languages over $\{a,b,c\}$ require all three letters to occur and at least
two occurrences of $c$. A gap is the word strictly between consecutive
occurrences of $c$.

* $R$ requires an even number of $c$'s and no factor $bb$ anywhere.
* For an even number of $c$'s, both $L$ and $K$ require every gap to have
  exactly two occurrences of $bb$, disjoint. Count overlapping occurrences
  too, so $bbb$ is forbidden. Call the word strictly between the two
  occurrences the payload. In **each** payload, $L$ requires an even
  number of $b$'s and an even number of $a$'s between each two consecutive
  $b$'s. For $K$ both parities are odd.
* For an odd number of $c$'s, both $L$ and $K$ require every gap to
  contain $bb$. The number of $c$'s must be $1$ modulo $4$ for $L$ and
  $3$ modulo $4$ for $K$.

These are disjoint regular languages. All the tests use finite counters,
factor tests and restarting the interval tests at delimiters.
Let $\mu$ be the product of the content morphism and the syntactic
morphisms of $sRs,sLs,sKs$, restricted to its image. Each marked language
is a single fibre. Indeed, its words have the same content, and no
nonempty surrounding context can give a word of any of the three marked
languages. The empty context distinguishes the three languages and
excludes all other words. Write $r,l,k$ for their respective images and
put $t=(r,(l,k))$.

Set
$$
 H=(ab)^\omega,\qquad U=(Hc)^\omega,\qquad u=sUs .
$$
Thus $\mu(u)=r$. We evaluate regular tests on profinite words by closure.
All the tests on powers below can equally be checked by replacing each
$\omega$ by a sufficiently large factorial.

## Derivations at the prescribed root

We describe insertions at actual idempotents $h$ with middle root $z$.
It suffices that every letter of $z$ occur in $h$. Indeed $h=h^n$ has
every finite scattered subword over its content, so $z\le_1 h$.
All diagonals on profinite words are available by closure. The same
constructions work directly at every $\gamma$ by taking finite
representatives for diagonal words and finite powers for $\omega$.

We will need two identical positions changed from the diagonal at $h$
to the image of $hzh$ at depth one, leaving all coordinates below them
diagonal. Insert once in each position separately, retaining the other
at $h$, then multiply the two derivations. This works since
$(hzh)h=hzh=h(hzh)$. Products and powers preserve the depth bound.

### Budgets $(1,2)$

Put
$$
 X=(a^\omega b)^\omega,\qquad
 P=(a^{\omega+1} b)^\omega,\qquad
 Y=(a^{\omega+1} b)^{\omega+1}.
$$
On the single edge $B$ at $a^\omega$, insert $a$ to get
$a^{\omega+1}$ in two positions as above. Multiply by the diagonal for
$b$ and take the $\omega$ power. This gives two copies of the image of
$P$ at $X$ at depth one. Both $X$ and $P$ are idempotent. Merge around
$a^{\omega+1}b$ at $X$ to obtain the image of $Y$ at depth two.

Consequently on $A$ at $H$ we can use a middle with root $b X a\,bb\,a$
and upper word $b Y a\,bb\,a$ by multiplying the preceding derivation
by diagonals. With diagonal flanks $H$ we get the two words
$$
 F=H b X a\,bb\,a H,\qquad G=H b Y a\,bb\,a H .
$$
Multiply by the diagonal for $c$, take the $\omega$ power and flank
by the marker on both sides. The root is $u$ and the two other words
are $s(Fc)^\omega s$ and $s(Gc)^\omega s$. Each gap has its first $bb$
at the end of $H$ followed by the inserted $b$, and its second at the
explicit $bb$. The payloads $Xa$ and $Ya$ have the required even and
odd parities, respectively. This gives $t$.

### Budgets $(2,1)$

Put $H'=H b H$, $W=H'c$ and $V=W^\omega$. At $H$ insert $b$ on $A$
in two positions as above. Multiply by the diagonal for $c$ and take the
$\omega$ power. The root is $U$ and both positions carry the diagonal
pair for $V$, at budgets $(1,0)$. This entire input is idempotent.

For the middle use the single edge $B$ at $V$. Insert $W^2$ between
diagonal flanks $V$ and then multiply by the diagonal for $W$.
The resulting root and upper word are $W^{\omega+1}$ and $W^{\omega+3}$.
Insert this middle on $A$ at $U$. The flanks $V$ leave both words
unchanged. Wrap all three coordinates in $s$. Each gap in the two
upper words contains $bb$ and the numbers of $c$'s are $1$ and $3$
modulo $4$, respectively. This again gives $t$ at $u$.

## Why $(1,1)$ fails already at $\gamma=\mu$

Suppose there is such a finite derivation. We can represent the three
images by finite words $D,C,E$ in $sRs,sLs,sKs$, respectively, with
the following form. The triple is a product of diagonals and blocks
$$
 (h^6,\ h^3 z h^3,\ h^3 z' h^3),
 \qquad \operatorname{alph}(z)\subseteq\operatorname{alph}(h).
$$
Each pair $(z,z')$ is itself a product of diagonals and blocks
$$
 (q^6,\ q^3 w q^3),
 \qquad \operatorname{alph}(w)\subseteq\operatorname{alph}(q).
$$
Indeed, cut below products at the last insertions on $A$. Their first
premises have zero budget on $A$, so they are diagonal even with a
positive budget on $B$. Choose a finite representative $h$ of the
idempotent root image. Six copies in the root and three copies on
each flank give the requisite images by idempotence. Repeat for the
middle derivations on $B$, choosing $q$ in the same way. The content
inclusions hold because $\mu$ records content and rule (1) uses a
scattered subword comparison. This argument requires no splitting
at a finite quotient.

No $h$ can contain $c$. Otherwise an unchanged $h^3$ in $C$ would
contain a whole gap without $bb$, since $D$ has no $bb$. This violates
both alternatives for $L$. Hence no insertion introduces $c$, and the
gaps in $C$ and $E$ correspond, with the same even number of $c$'s
as in $D$.

Fix one gap of $C$. Passing to $E$ inserts words $w$ at the central
cuts of disjoint blocks $q^6$ in this gap. Discard empty insertions,
so each such $q$ is nonempty. No remaining cut can split a $bb$.
If it did, $q$ would begin and end with $b$ and its six copies would
already contain at least five occurrences of $bb$. The two delimiters
therefore persist and, since $E$ has exactly two, bound the corresponding
payload in $E$.

To change the payload's $b$ parity some cut between the delimiters
must insert a word containing $b$. Then $q$ contains $b$. The left
flank $q^3$ has at least three $b$'s and contains no $bb$, since a
$bb$ in $q^3$ would give more than two in $q^6$ by repetition.
So this flank can reach back at most to the final letter of the first
delimiter. It contains at least two consecutive payload $b$'s with
their intervening run of $a$'s unchanged in $E$. The run must have
even length by $L$ and odd length by $K$, a contradiction.

Every finer finite derivation projects to one at $\mu$. The root
coordinate $r$ alone forced $D\in sRs$, so changing the profinite
root cannot help. Zero budget on $A$ forces a diagonal triple and
zero on $B$ forces the two upper images equal. This proves the claim.

## What a scalar depth misses

If depth counts **all** insertions along a branch, the second construction
has depth two. Its first premise uses one insertion along a branch and
its middle also uses one. Depth one is impossible since changing the
last coordinate relative to the second needs a $B$ insertion below an
$A$ insertion. But with $A$ limited to depth one the minimum total
branch depth is three. Indeed $B$ must reach depth two by the obstruction
above and the two nested $B$ insertions have an $A$ ancestor. The first
construction attains three.

Thus even a proof of minimum total branch depth need not minimize a
specified edge. Taking the maximum of the two edge depths instead gives
two for both constructions and still does not recover their separate
allowances. This rules out taking coordinatewise minima of feasible
budgets. It leaves the full-budget normalization of Section 4 intact.

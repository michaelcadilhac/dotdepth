# Passing to limits by two cuts

A replacement for the limit argument in
[Section 4 of tuple attainment](tuple-attainment.md#4-attaching-a-tuple-in-the-finite-quotient).
It applies to [arbitrary quotienting lattices](one-extra-reading.md#2-tuple-attainment-for-arbitrary-quotienting-lattices).
The earlier notes are unchanged.

The point is to find a factor with the **same finite image** as the
longer portion we want to insert. The factor supplies the left and
right readings together in one proof. Only the longer portion needs
to supply the middle readings.

## The assertion at a fixed quotient

Keep the old budgets and arities fixed. Write $C$ for the compact
monoid of old pairs $(u,t)$, the closure of products of the compact
set of generators $G$ (unit, letters and old insertions). Fix the
finite observation
$$
                \eta(u,t)=(\gamma(u),t)\in H .
$$
For the new branch write $\mathcal W=\operatorname{Pol}(\mathcal V)$
and let its source have labels in the finite monoid $K$. A reading
above $(u,t)$ is a label at some $v\ge_{\mathcal W}u$. A vector above
the pair consists of independent readings with this same lower word.
Availability is closed and vectors split at any product cut.

Say an element $X$ of $C$ is **good** if every finite vector above $X$
can be attached to $\eta(X)$ by a finite proof respecting the old
budgets. For now the new depth is unrestricted. Good elements multiply,
by splitting. We prove
$$
                     G\text{ good}\quad\Longrightarrow\quad C\text{ good}.
$$
Goodness is not being assumed to pass to limits.

We use just one consequence of the finite insertion rule. Suppose
$\eta(Y)=\eta(W)=E=E^2$ and $Y$ is good. If $a,b$ are two vectors
above $Y$ and $x$ is a vector above $W$, of the same length, then
there is a finite proof of
$$
                       (E,\ a^\omega x b^\omega).                 \tag{1}
$$
Indeed attach $(a,b)$ together at $Y$ and power the finite tuple.
For each entry $x_i$ the word of $W$ and its upper witness satisfy
the finite middle test, since $\mathcal V\subseteq\mathcal W$.
For each insertion project to one more position than the output
requires. Insert $x_i$ between the two corresponding idempotents. In the
other positions retain the left idempotent before their turn and
the right idempotent thereafter. Multiply these proofs. The old
entry stays $E$ and the depths combine by maximum.

## A direct proof

**Where a failure could occur.** Put $r(s)=|Hs|$ for $s\in H$.
Then $r(asb)\le r(s)$ by inclusion and counting. Choose a failure
of largest rank $r=r(s)$, where $s$ is its image. Choose across
**all new arities** and fix a failing vector of length $n$.
Approximate the failing element by products of generators of total
image $s$.

Cut each product successively after the shortest nonempty prefix
of the remaining product of rank $r$, while possible. The leftover
is empty or of higher rank. Each resulting piece is a single generator
or a higher-rank product followed by a generator. Hence the pieces lie
in a compact set $F$ of good elements of rank $r$. Indeed take
$((C_{>r}\cup\{1\})G)\cap C_{=r}$, where subscripts refer to the
rank of the image. The possible leftovers lie in the compact good
set $C_{>r}\cup\{1\}$. Every nonempty interval of pieces has rank
$r$, since it contains a rank-$r$ piece and is a factor of the whole.

**Keeping only boundedly many ends.** Group the pieces into blocks of
a fixed length $N$ with $N-1>|H|\,|K|^{2n}$, leaving a short tail.
On the compact space of block products $F^N$ choose finitely many
clopen pieces, each with a representative $V\in F^N$ of the same
image to which every available $n$-vector on the piece transfers.
Indeed around each $V$ exclude the finitely many vectors unavailable
there, using closedness, and fix the image. Take a finite clopen
refinement of this cover, retaining the associated representatives.

Color a block by its piece and the image of the whole prefix preceding
it. Take the first block through the last of its color, then repeat
on the suffix. There are at most as many portions as colors. Pass
to subsequences fixing the colors of the ends and whether they coincide,
and taking limits of the end blocks, intervening products, short tail
and leftover. Split the failing vector accordingly. Single blocks,
the short tail and the leftover are good. Empty intervening products
are units.

**Two cuts.** For a portion with distinct end blocks replace both
ends by their common representative, keeping their respective vectors.
This preserves the portion's image. Write the result as
$$
                         V\,J\,V ,
$$
where $J$ is the intervening limit. The two copies of $V$ begin
with the same cumulative prefix image in the whole product.
Fix a decomposition of $V$ into $N$ elements of $F$ and split both
end vectors along it.

At each interior cut record three products, the cumulative prefix
image in $H$, the prefix of the first vector and the suffix of
the second. Two cuts have the same triple. Write
$$
 V=X Y Z,\qquad a=L A P,\qquad b=Q B R
$$
for the corresponding products and end vectors. Thus $L A=L$
and $B R=R$. Let $p$ be the repeated prefix image and $E=\eta(Y)$.
The replaced product still has image $s$. Each of $p$ and $E$ comes
from a factor containing a rank-$r$ piece, so both have rank $r$.
Since $pE=p$, we have $Hp\subseteq HE$ and hence $Hp=HE$. In particular
$E$ is a left multiple of $p$, so
$$
                  pT=p\quad\Longrightarrow\quad ET=E .             \tag{2}
$$
Taking $T=E$ gives $E^2=E$. Taking $T=\eta(Z J X Y)$ is also valid,
by comparing the second cut in the two copies. Consequently
$$
              V J V=X W Z,\qquad W=Y Z J X Y,\qquad \eta(W)=E .
$$

Let $m$ be the vector assigned to $J$. The vector $A P m Q B$
is above $W$. Both $A,B$ are above the **same** good factor $Y$.
Use (1) and multiply by the two outside proofs at $X,Z$. The result
has the required old image and new vector
$$
           L A^\omega (A P m Q B) B^\omega R
                  = L A P m Q B R = a m b .
$$
Multiplying the proofs of all portions gives the very vector
assumed to fail, a contradiction. The use
of $2n$ readings at $Y$ explains the choice across all arities.

## Application and comparison

The generator argument also needs only pigeonhole. At an old insertion
over $h^2=h$, split the new vector along many copies of $h$. Equal
prefix products at two interior cuts give $L A P$ with $L A=L$.
Thus $L A^\omega P=L A P$, with all three factors available above
$h$ by powering. Attach them to the old input by induction on the sum
of the old budgets, simultaneously for all old arities. Retain the
idempotent middle at insertion and multiply by
the absorbing outside projections. The unit and letter cases are
[unchanged](one-extra-reading.md#2-tuple-attainment-for-arbitrary-quotienting-lattices).
The [one-extra-reading bound](one-extra-reading.md#1-the-depth-bound-without-synchronization)
then bounds the new depth, and the existing finite-refinement argument
passes back to the profinite word.

There is a shorter alternative if Simon's theorem is already assumed.
Use the same proof at an unbounded node, with $F$ the compact closure
of the lower-height children of one idempotent image $E$. Omit the
rank argument and the prefix images in the colors and cut triples.
Every nonempty interval already has image $E$, including $W$.
The finite cover and repeated pair $(L,R)$ still suffice. Thus neither
version needs Ramsey's theorem or the conflict relation on blocks.

The direct proof uses only one extremal choice in a finite monoid
and no forest or height induction. Its two essential ingredients are
the compact choice of a common representative and (2). It does not
assume that taking limits preserves the available readings of finite
products, nor does it establish a smaller complexity bound.

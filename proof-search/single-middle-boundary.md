# One genuine middle before taking products

At $j=3$, the single-slot version of [(S)](exact-burst.md) can
overestimate even the **weakened union over all old records and all
single middles**. This happens already for $Q_0$ generated from fully
decorated literals. At one observer value there are 128 projected
records by that rule and exactly 72 genuine ones. There are no extra
lower demands, the base record is trivial and the target order is
equality.

Specifically, the genuine rule uses $x^2=x$, $(x,F)\in Q$, $F^2=F$
and one $(y,m)\in R$ with $y\le_2 x$. It takes the strict outputs
$$
 F\cup F\{m\}F>F
$$
and all their subsets. The proposed rule drops $x^2=x$ while keeping
$\xi x=c=c^2$. Neither rule here takes products of outputs.
A failure for a prescribed $m$ alone would not distinguish these tables.

## Weights

Use the 13-element monoid
$$
 0,1,f_1,f_2,r,\quad f_i r,\quad r f_j,\quad p_{ij}=f_i r f_j
 \qquad (i,j\in\{1,2\}).
$$
Concatenate, killing words with two or more $r$'s or adjacent distinct
$f$'s, and contract runs of equal $f$'s. Zero absorbs and the empty
word is the unit. These reductions preserve the normal form in every
context, giving associativity. Put $F=\{0,f_1,f_2\}=F^2$ and
$P=\{p_{11},p_{12},p_{21},p_{22}\}$.
Then $FrF=\{0\}\cup P$. For any other weight $s$, $FsF$ contributes
at most one row or one column of $P$ outside $F$. In particular,
$f_i r$ gives row $i$ and $r f_j$ gives column $j$.

## Unary version for a sound old relation

Use the nonemptiness observer on $a^*$, with $c$ the nonempty value.
Let $T=F\cup\{r\}$ and $R(w)=T^{|w|}$ on finite words, extended
continuously as a powerset morphism. Let $Q$ allow every subset of
$F$ on nonempty words and every subset of $\{1\}$ at the unit.
It is sound since $F\subseteq T^n$ for all $n>0$, hence also on the
nonempty profinite words, and comparison is reflexive.

The proposed rule takes $h=y=a$ and $m=r$. A genuine nonempty
idempotent $x$ has infinite length. Every $y\le_2 x$ has infinite
length too, since every bound on length is a universal test.
But $T^3=T^4=M\setminus\{1,r\}$, where $M$ is the weight monoid.
Thus even allowing all old subrecords, a genuine output is contained
in $F$ plus one row or column. All four maxima occur at $x=y=a^\omega$.
This excludes the fixed middle $r$ and also excludes the proposed
four-corner output after forgetting the middle.

Here $Q$ is deliberately smaller than the fully decorated literal hull.
For that hull the unary argument alone would fail. At $a^\omega$ the
old support $F\cup(P\setminus\{p_{11}\})$ is available and idempotent.
Adding $p_{11}$ as a genuine middle recovers all four corners.

## Fully decorated literal hull

Over $\{a,b,\#\}$ track a gap since the last delimiter $\#$ by three
states $0,1,2$ (reset or trailing $b$, trailing $a$, already saw $aa$).
Use weighted transformations. An element sends each starting state to
an ending state with a weight in $M$. Multiply by following the two
maps in reading order and multiplying the two weights along each path.
Even weight zero retains the ending state. The target $R$ is the
powerset morphism assigning these options at each letter, with tuples
indexed by starting state.

| Letter | End states | Weights |
|---|---|---|
| $a$ | $(1,2,2)$ | $(1,1,1)$ |
| $b$ | $(0,0,2)$ | $(1,1,1)$ |
| $\#$ | $(0,0,0)$ | $(r,r,s)$ for any $s\in F$ |

Write $[s]$ for the constant transformation ending at state zero
with weight $s$ everywhere, and use brackets pointwise for sets.
For any weighted transformation $m$ with weight $m_0$ from reset,
$$
 [f]m[f']=[f m_0 f'].
$$
Take as base atoms the empty word and the three letters with trivial
label. Their full level-three decorations are exactly $R(w)$ since
these singleton languages are level-three tests. The atom relation
has an order-three function by the same argument. Isolate each atom
by a finite morphism in each requested target with no further demands.
Consequently
$Q_0(w)=\{E:E\subseteq R(w)\}$ on all profinite words. Indeed products
of full decorations realize the full finite-word values, the extension
is continuous into a finite monoid and weakening gives every subset.
This also proves soundness by reflexivity.

For the external observer $\xi$ use the unweighted gap automaton with an extra absorbing
failure state $3$. On $\#$ the map is $(3,3,0,3)$. Take
$c=(0,0,0,3)=c^2$. Every finite word in this fibre contains a delimiter
since without one state $2$ stays fixed. From reset every gap closed
by a delimiter must contain $aa$, including the first gap, or the
run would reach failure. The suffix after the last delimiter sends
reset to zero. Hence $R(w)=[F]$ throughout the fibre,
since the first good gap works from all starting states and $F^n=F$
for $n>0$. The assertion extends by clopenness.

Put
$$
 u=(ab)^\omega,\qquad v=u a^\omega u,\qquad h=v\#,\qquad z=u\#.
$$
We have $a^\omega\le_1 u$ by scattered subwords, so polynomial insertion
gives $u\le_2 v$ and $z\le_2 h$. Now $\xi h=c$, $R(h)=[F]$ and
each $m\in R(z)$ has $m_0=r$. Thus (S) with a single passing slot
emits $[F\cup P]$. No output can exceed this by the sandwich formula.

In contrast, any idempotent $x$ in this fibre has at least two
delimiters by $x=xx$. So does every $y\le_2 x$, since having at most
one delimiter is universal. On every finite word with at least two
delimiters a path from reset multiplies at least two factors from
$T$, so cannot have weight $r$. This exclusion passes to profinite
words by clopenness. Therefore every genuine singleton output, from
**any** old $E\subseteq[F]$, lies in $[F]$ plus a single row or column.

For equality take $x=h^\omega$. Replacing its first or last displayed
copy of $h$ by $z$ gives
$$
 z h^{\omega-1}\le_2 x,\qquad h^{\omega-1}z\le_2 x .
$$
Here $h^{\omega-1}$ is the limit of $h^{n!-1}$ and has target value
$[F]$. The first lower word permits weight $r f_j$ from reset and the
second permits $f_i r$. Thus all four maxima occur at this same $x$.
Both examples give $2^3(1+4+4)=72$ genuine weakened supports versus
$2^7=128$ proposed ones. Two opposite corners already distinguish them.
Products of the genuine row updates at $x$ cover all four corners
because each update absorbs the old support on either side. The
simultaneous rule and the closed generation result of
[exact-burst](exact-burst.md) are unaffected.

## Admissibility and effective order-two projections

All target fibres above are values of continuous finite powerset
morphisms. The old relations are their subset decorations (using the
separate morphism $a\mapsto F$ in the unary case). Thus they are
compact, contain the unit and are product closed. A cut factors a
target label by the powerset product law. For an old record take
the full values on the two sides, whose product contains the given
record. The weakened single additions are compact as well, by closed
comparison, the closed idempotent condition and finite choices of
strict records followed by projection.

For clarity, the required order-two functions can be built directly.
For an old relation or target $B$ in either example, include its recognizing morphism,
the input observer and content in one finite morphism $\alpha$.
For an arbitrary list of level-two requests with product-closed
targets $V_i$ admitting cuts and order-one functions, compute the
following finite table of pairs $(\alpha w,I)$, with $I$ a tuple of
downsets. Initialize on literals including the unit with full target
values, close under products and weakening, and at idempotent pairs
$(p,I)$ with content $C$ add
$$
 (p, I\cup I\,\gamma(C^*)\,I).
$$
Here $\gamma$ is the tuple of all target ratings on the clopen
extension of $C^*$, obtained by order-one calls, as are literal
values. Soundness follows by powering the witness to an idempotent,
using closedness of demands and $I^2=I$. Every word over $C$ is below
that power at level one, so insertion and multiplication give the
added demands.

For completeness, cover each finite word by a level-two language
whose tuple of ratings is contained in a table entry at its image.
Only finitely many languages are needed. Use finite factorization
forests for $\alpha$, singleton leaves and binary concatenation.
At a repeated idempotent node all children have image $p$. If two
disjoint nonempty blocks have the same idempotent table record
$(p,I)$, replace a nonempty intervening gap by $C^*$ between the
two block languages. Its rating is covered by the displayed rule,
and its original segment still has image $p$. Empty gaps use ordinary
concatenation. To bound the description, let $N$ be the size of the
ambient monoid of pairs and
take $m=2^{3N}+1$. Among the first $m$ remaining children some
nonempty interval has idempotent record by the finite forest height
bound applied to their records. Keep the prefix and this interval,
then take the last disjoint matching interval of length at most $m$
if one exists, handling the gap as above. Continue after the retained
intervals. The chosen record cannot recur as a short interval in the
suffix, so at most $N$ iterations and a short tail suffice. This gives
finitely many expressions at every bounded height. For a profinite
word take finite approximants at its image and a constant covering
language and table entry on a subsequence. The clopen language contains
the limit and hence all its level-two uppers. Its ratings therefore
cover every demand. Finally read the allowed labels of $B$ from
$\alpha$ and forget the auxiliary coordinates. This proves the needed
effectivity without assuming saturation completeness.

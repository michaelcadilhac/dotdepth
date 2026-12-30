# Scientific record for clean-8

## I0. Status and inherited proofs

I approve implementation of the [product proposal](../../../proof-search/clean7-products.md)
under the [brief](../brief.md) and [scientific guidelines](../../../CHARLES.md).
I checked its claims against the [frozen Q source](../../clean-7/main.tex),
the [previous proof record](../../clean-7/records/science.md) and the
[Q manifest](../../clean-7/records/current.sha256). Their relevant
SHA-256 values are

* proposal ab580248a27f9fbef7789e0db6ba3597912eb67949e2222bef0ea33e41fa92c8
* Q source b50750d6ae92b04ce4a7befafffa8b2d1dfdff8c43bf737e40e898d7e3edb5b5
* H0–H22 record 6a1cb7fb2386168e9c61e2fb4f2ce1f6b15926cf07d5c8d51a5b31cb078ce0a6

The following H references are to that record. Numbered lemmas and
examples in I0–I9 refer to Q. The actual clean-8 source and both editions
remain to be checked. This assessment uses local sources only.

* [H1](../../clean-7/records/science.md#h1-ordinary-question-and-background),
  Q §§1–2, gives the background for I1 and I4.
  [H9](../../clean-7/records/science.md#h9-logic-and-examples-to-retain-or-verify-in-the-text)
  and Q §6 give the logical characterization, examples and sentence
  construction. These proofs carry over.
* I2–I3 replace H2–H3 and H7 for the new family of inputs. Keep the
  ordinary round bound of H3 and H22 if desired. I4–I6 replace the
  induction arguments of H4–H6. In particular, none of the three new
  proofs in §5 needs the lemma on raising a bound. The representative
  and forest arguments of [H5](../../clean-7/records/science.md#h5-attainment-on-generators-and-every-product-limit)
  apply subject to the count condition in I6.
* I7 gives the specialization of [H8](../../clean-7/records/science.md#h8-group-and-mixed-bases)
  and Q §7. I8–I9 record examples, checks and limitations.
  [H10](../../clean-7/records/science.md#h10-imported-dependency-and-remaining-scope)
  records the dependency on Simon's theorem with Kufleitner's height
  bound and the extent of the earlier reference checks. H11–H22 give
  detailed checks of the earlier editions. They certify no future text.

## I1. Objects, quantifiers and scope

Write $U=\widehat{A^*}$ for the profinite words over a finite alphabet,
omitting hats on extended morphisms below. A regular language acts on
$U$ by its clopen closure. In a quotienting lattice $\mathcal V$ of
regular languages containing the constants, $h\le_{\mathcal V}z$
means that each language containing $h$ contains $z$. This comparison
is closed and compatible with products. For
$\mathcal W=\mathrm{Pol}(\mathcal V)$, use H1's marked and unmarked
factorization of upper words and polynomial insertion at an idempotent.
Both use quotient closure. In particular $w^2=w$ and $w\le_{\mathcal V}z$
imply $w\le_{\mathcal W}wzw$.

Given $\mu:A^*\to M$ into a finite monoid, define
$D(u)=\{\mu(v):u\le_{\mathcal W}v\}$. The pointwise result is that
$D(u)$ is the greatest set at $u$ in the least simultaneous family
containing $\{\mu(u)\}$ everywhere and closed under setwise products,
limits with fixed set and the insertion in I2. The finite target is
$$
 \mathcal T=\{(s,F):\exists u\in U,\ \mu(u)=s,\quad
     (\forall m\in F)(\exists v\in U)
     [u\le_{\mathcal W}v,\ \mu(v)=m]\}.
$$
This uses a single $u$ even if the witnesses above it differ.
The effective case uses the table of the reachable monoid, the letter
images and $j>0$ with $\mathcal W=\Sigma_j[<]$. On $A^*$ the level-zero
class has just the constants and each next level is the polynomial
closure of the dual of its predecessor. I7 gives the other effective
case. The arbitrary-lattice statement requires no comparison algorithm.

H1's compact separation proof detects failure of separation of two
regular languages with accepting image sets $I,J$ by the presence
of $(s,\{m\})$ in $\mathcal T$ for some $s\in I,m\in J$. Take a joint
action monoid of the automata. Membership uses the complementary
second input. On nonempty words Q §6 and H9 identify these levels with
one prenex sentence with $j$ alternating blocks starting existentially,
allowing empty blocks. Quantifiers can move past independent operands
in this final prenex conversion on nonempty words. Empty factors in
the marked decompositions still require the branch argument of H9.
After a positive decision, enumerate sentences and test regular
containment and disjointness using assignment tracks. The separate
reduction for one sentence on $A^*$ is that in H9 and Q §6.

## I2. Products, insertion and the two counts

A problem starts with $M,\mu$. One extension of $Y$ by $X$ gives
$N_Z=N_Y\times 2^{N_X}$ and $\beta_Z(a)=(\beta_Y(a),\{\beta_X(a)\})$.
Flattening the left argument gives
$N_Z=M\times\prod_k 2^{N_{X_k}}$. Each position records its own earlier
supplier $X_k$, positive level $i_k$ and integer bound
$0\le b_k\le |2^{N_{X_k}}|$. The bound starts at zero on a new
unrestricted factor. Positions remain distinct even with identical
data. A change at one position leaves all other positions and nested
problems unchanged. The entire direct product, including all subsets
in each power monoid, is the ambient monoid. The letter images may
generate only part of it.

In any finite monoid $L$ put $c_L(t)=|tL|$. It is positive, bounded
by $|L|$, and $c_L(atb)\le c_L(t)$ by $(atb)L\subseteq a(tL)$.
In a direct product it is the product of the separate counts. At
a position with supplier $T$ write $E=2^{N_T}$, with setwise
multiplication and unit $\{1\}$. Here $c_E(F)$ counts distinct
$FB$ for $B\in E$. With $F^2=F$, $m\in N_T$ and
$G=F\cup F\{m\}F$, we have $FG=GF=G$ and $GE\subseteq FE$.
Equality makes left multiplication by $G$ a permutation of $FE$
because $G(FE)=GE$. Its orbit of $F$ cannot return to $F$ if
$G\supsetneq F$, since left multiplication preserves inclusion.
Thus $c_E(G)<c_E(F)$ in the strict case.

With all suppliers interpreted first, let the pairs $(u,t)$ with
$t\in P_X(u)$ be the least closed submonoid of $U\times N_X$
containing the letter pairs and satisfying the following rules.
At position $k$ supplied by $T$, use
$$
 t\in P_X(h),\qquad F=t_k=F^2,\qquad c_E(F)>b_k,\qquad
 h\le_{\mathcal V}z,\qquad m\in P_T(z).
$$
The level specifies $\mathcal V=\Pi_{i_k-1}[<]$ in the logical case.
The structural theorem may assign any quotienting lattice to the new
factor. At $h^\omega$ include $r$ obtained from $t^\omega$ by replacing
position $k$ by $G$. If $G=F$, products and limits alone suffice.
Strictness means $r\ne t^\omega$. We have $rt^\omega=t^\omega r=r$.
For a strict insertion,
$$
 c_{N_X}(t)\ \ge\ c_{N_X}(t^\omega)\ >\ c_{N_X}(r).
$$
The selected coordinate stays $F$ under powering and then loses
count. All other coordinates coincide after powering. Positivity
and the full direct product justify strictness for the whole tuple.

Intersection gives existence. Density gives $\beta_X(u)\in P_X(u)$.
The first component always equals $\mu(u)$ because that constraint
is preserved by every rule. With no factors the family is exactly
the graph of $\mu$. Let $B_X$ consist of the unit pair, letter pairs and
all strict conclusions using the actual $P_X$ premises. This is compact
by closedness of the premise and middle tests on $h,z$, continuity
of powering and finitely many tuple choices. Its finite products
and their limits give exactly the graph of $P_X$. They lie in it,
form a closed submonoid by continuity and satisfy every insertion
since strict conclusions already belong to $B_X$. Minimality gives
the reverse inclusion. There is no change of bound in this argument.

## I3. Raising a bound, finite tests and termination

Raise only $b_k$ to $d\ge b_k$, within its range, obtaining $X^-$.
At each word $P_{X^-}\subseteq P_X$ by monotonicity. Enlarge the
restricted graph at every word by every tuple with $c_E(t_k)<d$.
This preserves closedness and products by I2. A newly forbidden
strict insertion has input count at most $d$ and output below $d$.
The added tuples stay below $d$ under strict insertions, including
when another position is changed and this one takes a power.
Nonstrict conclusions follow by powers and limits. Thus the enlargement
satisfies the original rules. By minimality every tuple with count
at least $d$ occurs at exactly the same words before and after the
change. This includes equality at $d$ despite the strict test $>d$.

For each strict finite candidate with $c_E(F)>b_k$ take $d=c_E(F)$.
At level one test $t\in O(X^-)$ and $m\in O(T)$ independently.
At higher level $i$, extend $T$ by $X^-$ at level $i-1$ and bound
zero to obtain $Z$. Ask for $(m,K)\in O(Z)$ with $t\in K$. Return
the submonoid generated by the letter images and successful outputs
$r$. All local work is finite.

Call a level-$i$ position safe when its supplier terminates even
after appending any finite list of safe positions of strictly lower
levels to that supplier. This definition inducts on $i$, allows the
empty list and ignores the selected position's own bound. If any
product of safe positions diverges, fix an upper bound $n$ on
its displayed levels. Choose a divergent one among all such products
with this upper bound minimizing lexicographically
$$
 \left(\sum_{k:i_k=i}(|2^{N_{X_k}}|-b_k)\right)_{i=n,\ldots,1}.
$$
A divergent subcall must come from a position of some level $i$.
The supplier terminates by safety. Raising its displayed bound strictly
decreases this vector even after appending arbitrary safe positions
below $i$ to $X^-$. Thus all such extensions terminate by minimality.
At level one this covers both calls. At level $i>1$ it proves safety
of the new level-$(i-1)$ position supplied by $X^-$. Safety of the
chosen position then gives termination of the extension of its supplier.
This contradiction proves termination with safe positions. By induction
on the construction of suppliers, every position is safe, since the
previous result applies to the supplier with any allowed additions.
No upper bound on the levels inside suppliers was required.

Assuming I4–I6, induction over the resulting finite calls proves
$O(X)=\bigcup_u P_X(u)$. The premises at count $d$ are unchanged.
At higher level $h\le_{\Pi_{i-1}}z$ is equivalent to
$z\le_{\Sigma_{i-1}}h$. I4–I6 give exactly the existence of one $z$
giving $m$ and a word $h$ above that $z$ giving $t$ in $X^-$.
At level one the comparison is automatic. Thus we have exactly the
finite values of the generators in I2. Each product can choose its
word witnesses separately and limits add no new finite value.
For the requested level $j$, extend the base problem by itself
with level $j$ and bound zero. Take all subsets of each occurring
second component only at the end, including the empty subset.

## I4. Splitting and the upper bound for a new factor

Extend $Y$ by $X$ with bound zero and comparison in $\mathcal V$.
Write $Z$ for this problem and
$D_X(u)=\bigcup_{u\le_{\mathcal W}v}P_X(v)$ for
$\mathcal W=\mathrm{Pol}(\mathcal V)$. For every $u$ and $l\in N_Y$
we claim that $\{K:(l,K)\in P_Z(u)\}$ is empty if $l\notin P_Y(u)$
and otherwise has greatest member $D_X(u)$. Thus membership of
a required $t$ in some such $K$ is characterized jointly with the
occurrence of $l$ at the same $u$. Downward closure of the family
itself is unnecessary.

First, every problem satisfies $P_X(uv)=P_X(u)P_X(v)$. To prove
the difficult inclusion, retain at $w$ those $r\in P_X(w)$ admitting,
for every cut $w=uv$, some $r=ab$ with $a\in P_X(u)$ and $b\in P_X(v)$.
Only the original families are required of $a,b$. For any convergent
sequence of words one can realize finitely many prescribed cuts of its
limit along a common subsequence with converging pieces. Prescribe the
first $n$ finite images of each piece. The corresponding products of
recognizable neighbourhoods are recognizable and contain the limit,
so take successively later terms in their intersection. In particular
any two cuts are comparable, by approximating with finite words and
taking a fixed orientation and converging middle piece. Finite-word
factorizations here have finite pieces, as seen by testing lengths
truncated just above the word length.

The retained family is closed by lifting each cut and passing to
constant tuple pieces on a subsequence. It contains the unit and
letters. It is multiplicatively closed by comparing the requested
cut with the product boundary, splitting one factor there and
multiplying the other piece by the untouched factor. For an insertion
from a retained $t$ at $h$, products and closure retain $t^\omega$
at $w=h^\omega$. Its output $r$ is available in the original family
at $w$. Compare $w=uv$ to $w=ww$. If $w=uq$ and $v=qw$, split
$t^\omega=ab$ at $u,q$ and use $r=a(br)$. If $u=wq$ and $w=qv$,
split at $q,v$ and use $r=(ra)b$. I2 gives both identities. Thus
the retained family satisfies the rules and minimality proves equality.

The unmarked cut property of H1 now gives $D_X(uv)=D_X(u)D_X(v)$.
Membership of a fixed tuple in $D_X(u)$ is closed by compact projection.
The constraints $l\in P_Y(u)$ and $F\subseteq D_X(u)$ define a
closed submonoid containing all seeds for $Z$. Old insertions project
to old insertions and power the new component. New insertions power
the old tuple. For a new insertion let $w=h^\omega$ and take a
subsequential limit $v$ of $h^{n!-1}$, so $w=hv=vh$. For $F^2=F$
contained in $D_X(h)$, multiplicativity and closed membership give
$F\subseteq D_X(v)\cap D_X(w)$. Since $w\le_{\mathcal V}vz$, we have
$w\le_{\mathcal W}w(vz)w$ by polynomial insertion. Thus
$$
 F\{m\}F=FF\{m\}F
 \subseteq D_X(w)D_X(v)D_X(z)D_X(w)\subseteq D_X(w).
$$
Minimality gives the desired upper bound. The reverse direction needs
I5–I6, since whole sets can increase at limits.

## I5. Approximation by a full intersection

Take any closed submonoid $Q\subseteq U\times N_Z$ stable under
insertion on the new factor. The set
$U_m=\{h:\exists z,\ h\le_{\mathcal V}z,\ m\in P_X(z)\}$ is closed
by compact projection. Take successive joins $\alpha_n$ of an
enumeration of all finite morphisms up to renaming. In the finite
image close $\alpha_n Q$ under products and all new-factor insertions.
At image $s$ with input $(l,F)$, $F^2=F$, the middle $m$ is permitted
if $s\in\alpha_n(U_m)$. The output has word image $s^\omega$.
Pull back to $R_n\subseteq U\times N_Z$. These recognizable stable
submonoids contain $Q$. They decrease since projection preserves
seeds, products, powers and permission of each middle. The finite
closure consists of products of seeds and strict insertion outputs,
because every nonstrict insertion follows by powers.

Suppose $(u,t)\in\bigcap_n R_n\setminus Q$. Choose such a pair
globally maximizing $c_E(t_{\rm last})$, $E=2^{N_X}$, and then
choose a finite $\gamma$ with $(\gamma(u),t)\notin\gamma Q$ by
closedness and finite joins. For every sufficiently late $n$,
$\alpha_n$ refines $\gamma$. Factor $(\alpha_n(u),t)$ itself
as above. Some strict output projects outside the submonoid
$\gamma Q$. Its last count is at least that of $t$ by the product
inequality, and its premise has strictly larger last count by I2.
On a subsequence fix the premise tuple $p$, middle $m$ and output
tuple $r$. Choose $h_n\in U_m$ with the premise image. Then
$(h_n,p)\in R_n$ and $(\gamma(h_n)^\omega,r)\notin\gamma Q$.

Pass to $h_n\to h\in U_m$ on a further subsequence. For each fixed
$k$ the tail belongs to the closed $R_k$, so $(h,p)\in\bigcap_k R_k$.
The larger count forces $(h,p)\in Q$ by maximality. Stability gives
$(h^\omega,r)\in Q$, contradicting the exclusion since the
$\gamma$-images eventually agree. Hence $Q=\bigcap_n R_n$, and
also the intersection over all recognizable stable enlargements.
At a fixed word the decreasing sets of tuples are finite and
eventually agree with $Q$ there. This uses neither an effective
stage nor any bound change. One finite projection without saturation
could combine a premise at one word with permission at another.

## I6. Attaining the greatest set by descending count

Keep $Y,X,Z$ fixed. Descend on $d$ from $|N_Y|$ to $1$. Assume
$(l,D_X(u))\in P_Z(u)$ for every word $u$ and every $l\in P_Y(u)$
with $c_{N_Y}(l)>d$. At this step prove the assertion first for
every generator $(u,l)\in B_Y$ of count at least $d$.

At $\varepsilon$, insert each member of $I=D_X(\varepsilon)$
separately from $\{1\}$ on the new factor, since comparison in
$\mathcal W$ implies comparison in $\mathcal V$. Multiply these
pairs. They retain old value $1$ and each set contains $1$, so
I4 gives the full set $I$. For a letter $a$, isolation and I2 imply
$P_X(a)=P_X(\varepsilon)\{\beta_X(a)\}P_X(\varepsilon)$ since
insertion generators have idempotent words. The marked cut at
$\varepsilon a\varepsilon$ and I4 give $D_X(a)=I\{\beta_X(a)\}I$.
Sandwiching the letter by the unit result achieves this set.

For an old strict output $r$ at $w=h^\omega$, I2 gives both
$c_{N_Y}(t)>d$ and $c_{N_Y}(t^\omega)>d$ for its actual premise $t$.
Induction therefore gives $(t,D_X(h))$ at $h$ and
$(t^\omega,D_X(w))$ at $w$. Repeating that insertion on the same
old position and witnesses requires idempotence only of the selected
old set. With $v$ from I4 and $n>0$ such that $D_X(h)^n=D_X(h)^\omega$,
we have $w=h^nv^n$ and $D_X(w)=D_X(h)^\omega D_X(v)^n$. Thus at
$w^2=w$ the product
$$
 (r,D_X(h)^\omega)(t^\omega,D_X(w))=(r,D_X(w))
$$
restores the full set. In the order-four example of Q page 20,
$D_X(a^4)^\omega=\{1\}$ and $D_X(a^\omega)=M$ on the new level-two
factor. Hence relying on the first multiplier alone would fail.

Fix a target $l\in P_Y(u)$ of count $d$. I2 gives products of
generators converging to $(u,l)$. Replace empty products by the
unit generator. Discard initial terms to obtain old value exactly
$l$ in every product. Each individual generator value then has
count at least $d$. This is the point where the product inequality
allows use of the generator assertion at all leaves.

Apply I5 to enlarge the graph of $P_Z$ to a recognizable submonoid
stable on the new factor and exact at $u$. Call it $R$, recognized
by $\alpha$. Q Lemma 27 gives a refinement $\beta$ onto $N$ and
for every cell $K_x=\beta^{-1}(x)$ a word $v_x$ with its common
$\alpha$-image, belonging to every prescribed closed set meeting
the cell. Use idempotent words, all generator fibres of $B_Y$ and
all individual membership fibres of $D_X$. The proof in H5 takes
a subsequence of bad cells under successive joins, whose limit
meets each closed condition met infinitely often. Finiteness yields
a contradiction. Thus generator values transfer unchanged, and for
$w\in K_x$ we have $R(w)=R(v_x)$ and $D_X(w)\subseteq D_X(v_x)$.
For idempotent $x$, $v_x$ is idempotent since $K_x$ contains a
power $w^\omega$. Membership $v_x\in K_x$ is unnecessary.

Apply Simon's theorem to the sequence of generator images in
$N\times N_Y$ as in H5. At each node keep a product of cells
containing its word and a single $F$ with $D_X(w)\subseteq F$
and $(l',F)\in R(w)$ throughout that product, where $l'$ is its
old value. Leaves use $D_X(v_x)$ by the generator result at the
very same value. Binary nodes concatenate and multiply. At higher
arity all nonempty blocks have a common idempotent pair $(e,l')$.
For disjoint blocks with the same idempotent product $F$ of bounds,
$(l',F)$ transfers to $R(v_e)$. Each $m\in D_X(v_e)$ is permitted
there since $\mathcal V\subseteq\mathcal W$. Multiply the separate
insertion outputs, keeping $v_e,l'$ fixed. Padding all but one factor
by $F$ gives a bound containing $F\cup FD_X(v_e)F$. It holds on
all of $K_e$ and covers an arbitrary gap replaced by $K_e$ between
the retained blocks. Adjacent blocks require only $FF=F$.

The length argument in H5 uses the second forest in $E=2^{N_X}$.
Among any $r=2^{3|E|}+1$ children some interval has idempotent
bound product. Pair one in the first $r$ with the rightmost later
disjoint match of length at most $r$ if one exists. The unprocessed
suffix then omits that product on all short intervals. Each of at
most $|E|$ steps keeps at most $2r$ children and one gap cell.
With child lengths at most $k$ the resulting length is bounded by
$|E|(2rk+1)+(r-1)k$. Height at most $3|N\times N_Y|$ leaves
finitely many products of cells. Pass to a subsequence with one
such product and bound. Its closedness includes $u$, where $R$
agrees with $P_Z$, so I4 forces equality with $D_X(u)$. This proves
the induction step without assuming continuity of $D_X$.

Finally, take both $Y$ and $X$ to be the base problem and the new
factor unrestricted for the actual $\mathcal V$ of I1. Attaching
the forced component $\mu(u)$ to any solution of the ordinary
rules yields a solution of these product rules. Erasing it from
their least solution gives an ordinary solution by density and
products. Both minimality inclusions identify the two families.
This proves the ordinary pointwise statement and completes I3
for the computable logical levels.

## I7. Conditional group result

Use the hypotheses and proofs of H8 and Q §7. A quotienting Boolean
algebra $\mathcal G$ of group languages must admit separation of
$\{\varepsilon\}$ from any regular language as a decision problem.
For a quotienting lattice $\mathcal C\supseteq\mathcal G$, comparison
in $\mathcal C$ on pairs of words agreeing with $\varepsilon$ on
$\mathcal G$ must be given by a decidable relation on images under a
given finite morphism $\delta$. This includes the trivial $\delta$
for $\mathcal C=\mathcal G$ and the membership profile of an effective
finite quotienting lattice joined with $\mathcal G$.

For positive half-levels use $\mathcal V_1=\mathcal C$,
$\mathcal P_i=\mathrm{Pol}(\mathcal V_i)$ and
$\mathcal V_{i+1}=\mathrm{Lat}(\mathrm{co}\mathcal P_i\cup\mathcal C)$.
Q Lemma 31 equates these with the usual steps via Boolean closure
and gives the reversed $\mathcal P_{i-1}$ comparison together with
the forward $\mathcal C$ comparison for $i>1$. The monotone-map
example of H9 rules out dropping the latter at level two in general.

Use the reachable image of $\theta=(\mu,\delta)$ as base monoid
throughout. In each insertion require $h\equiv_{\mathcal G}\varepsilon$.
The comparison implies $z$ also agrees there. The additional test
is closed and holds at every idempotent, since each syntactic monoid
of a group language is a group. I2–I4 still hold, as does I5 after
intersecting $U_m$ with this closed test. I6 inserts at idempotents
on the new factor and repeats old insertions at their original first
words. Thus the pointwise theorem still gives all upper images. No equality of intermediate
families with those obtained by omitting the group test is required.

For each tuple $r$, use the automaton of H8 on $N_X$ starting at
$1$ with sole final state $r$, right multiplication by letter images
on letter transitions, and by successful strict outputs on empty
transitions. For every syntactic morphism $\sigma$ of a language
in $\mathcal G$ its language $K_r$ satisfies
$\sigma(K_r)=\{\sigma(u):r\in P_X(u)\}$. Indeed generators have these
joint images since $\sigma(h^\omega)=1$, every path and product
correspond under this projection, and limits add no finite pair.
Thus each language of $\mathcal G$ meets $K_r$ exactly when its
closure meets the compact occurrence fibre. H1's compact separation
lemma and Boolean closure convert failure to separate
$\{\varepsilon\}$ from $K_r$ to one occurrence at
a word agreeing with $\varepsilon$ on all of $\mathcal G$.

Induct over I3's finite calls. Compare the two $\delta$-components
of $t,m$ before powering. At level one require identity occurrences
separately in $X^-$ with its raised bound and in the supplier.
At higher levels require the joint $(m,K)$ with $t\in K$ at one
identity occurrence in the reversed extension. The upper word agrees
on $\mathcal G$ by the reversed comparison. These tests are exact
by I3–I6 and supply the required successful transitions. At the
final projection use unrestricted nonemptiness of $K_r$, project
both components via the first projection, then take subsets.

## I8. Reversals and dependence on the input data

Take $M=C_4$ with $\mu(a)=g$ a generator and $X$ the one-factor
level-three problem. Put $x=(g,\{g\})$ and $e=x^4$. The unit set
$\{1_M\}$ has count $16$ and raising its bound to $16$ disables
all insertions there. It retains the powers of $x$. For the first
reversal extend the base by $X^-$ at level two, giving $Y$ with
$y=(g,\{x\})$ and $f=y^4=(1,\{e\})$. Here $|N_X|=64$, so the
unit set $\{e\}$ has count $2^{64}$. Raising its bound gives $Y^-$.
The second reversal extends $X^-$ by $Y^-$ at level one, giving
$Z$ with letter $(x,\{y\})$ and unit $(e,\{f\})$. The original
bound of $16$ occurs both directly in $X^-$ and inside $Y^-$.

The new level-one unit premise survives raising its own bound,
and $y$ occurs in $Y^-$. Inserting $y$ and multiplying gives
$$
 (x,\{y\})^3(e,\{f,y\})=(x^3,\{y^3,f\}).
$$
Thus $x^3$ is a valid middle from $f$ at level two, and
$y(1,\{e,x^3\})=(g,\{x,e\})$ permits inserting $g$ from $e$
at level three. With only two initial levels the middle test
for $x^3$ takes place at level one directly. H9 and the
[independent cyclic audit](../../../proof-search/clean6-deletion-audit.md#check-of-the-cyclic-computation-with-two-reversals)
give the actual witnesses. In the two-reversal case the comparison
$a^3\le_{\Sigma_1}a^4$ gives $w\le_{\Pi_1}va^3$ for
$w=a^\omega$ and $v$ a limit of $(a^4)^{n!-1}$. Polynomial insertion
then gives $aw\le_{\Sigma_2}aw(va^3)w=w$. All required restricted
values occur by powers and limits alone. The order-four example of
H9 rules out uniform exact evaluation of $D$ on arbitrary profinite
inputs presented solely by finite-image queries, since each finite
transcript at $w$ is repeated at late $a^{n!}$ while their answers
differ. This concerns only that input model.

The monoid and letter map alone can lose the following information.

* For $\mu(a)=a$ in $\{1,a,0\}$ with $a^2=0$, the pair
  $(1,\{1,a\})$ occurs at level one by insertion at the unit.
  At level two the sole word of image $1$ is $\varepsilon$ and
  its singleton language excludes any upper word of image $a$.
* For $C_4$ put $H=\{1,g^2\}$. The level-two input sets $\{1\}$ and
  $H$ both allow strict insertion of $g$ in the unrestricted problem.
  Insert $g^2$ at $a^4$ with middle $a^2$ to obtain $H$ at $w$.
  The word $a$ is below both $a^4$ and $w$ at level one. The two
  bounds are $16$ and $4$, since $HB$ ranges over unions of cosets.
  With bound $4$ the singleton insertion producing $H$ remains allowed.
  With bound $16$ only singleton results occur. Thus the reversed
  level-one problem supplied by the former can insert $(1,H)$ at the
  unit, giving $(1,\{e,(1,H)\})$. I4 excludes this result for the
  latter. Whole outputs can differ, without ruling out alternative
  tests for an individual query.

## I9. Checks and limitations

I ran the [Q script](../../clean-7/records/check-examples.py), SHA-256
8355dbec8a8e59081bff447488944708c2174ba8e8ee6d5b8568253365281ec6,
in memory replacing its single lookup of the smaller permission set
by the following expression in the loop over positions and inputs.

    smaller = answers[frozenset((k,U) for k,U in P if k!=j or c[U]>c[F])]

The recursion agreed with simultaneous saturation in all 941 permission
choices for two level-one positions on 14 labelled tables of orders
one through three, and all 16 choices in the cyclic case. Lost tuples
had strictly smaller count on the selected position. The tests include
arbitrary initial permission subsets and share the arithmetic of
multiplication and insertion. The other routines were unchanged from
the [Q checks](../../clean-7/records/finite-checks.md), including
the original cyclic branch under individual exclusions. I8 checks the
stronger restrictions on that branch mathematically. These finite
calculations do not certify termination or any comparison at a limit.

This proposal uses a numerical bound on each power factor and
retains the formation of the product. It relinquishes arbitrary lists
of individually permitted inputs from Q. The initial applications use
unrestricted factors and every recursive restriction has the required
numerical form. No equivalence for arbitrary old lists, improvement
in running time, or general effective polynomial-closure theorem for
arbitrary quotienting lattices follows. The alternative termination
proof by erasure in the proposal is outside this implementation.
The manuscript and both rendered editions remain to be examined.

## I10. Scientific assessment of revision A

I approve the scientific content of both frozen A editions under the
scope and source qualifications in I0–I9 and below. This assessment
covers A alone. There is no outstanding scientific correction. Student
and referee acceptance are separate questions.

**Version checked.** I read all 2,468 lines of A. I verified [the change
from Q](a.patch) by direct comparison with [the preserved source](../../clean-7/main.tex)
and checked [the manifest](a.sha256) against the frozen files in
<code>build/a/</code> and the working copies at review time. The source
SHA-256 is f71699d57ad16464883e73439e37f9c211721cadce87187158fa80f9a3211a1a.
The [build rule](../build.sh) retains the same first six sections in
the logic edition, omits the group comparison in the related work
and ends with its own bibliography. Independent text extraction and
page rendering matched the supplied text and images for all 31 full
and 27 short pages. I inspected every full page and short pages 2, 7,
23, 26 and 27 separately. The other 22 short renderings were identical
to the corresponding full pages. Both editions preserve the reversal
table, comparison directions, counts, quantifiers and reference numbers.
The single word at the start of page 25 completes the question on page
24. That break affects layout only.

**Meaning of the claims.** A uses $M_X$ for I2's $N_X$, and $Y_k$
for the problem supplying position $k$. The whole product forms
$M_X$ even when its letter images alone generate fewer elements.
A 44–100, 126–194 and 196–310 keep the sentence and separator
direction, one shared first witness in (2) and the surjective input
for Theorem 3. The abstract's stronger restriction on insertion
follows from Lemma 18 at equality. A 311–495 distinguishes the
ordinary word theorem for any quotienting lattice from existential
occurrence for the specified levels. The finite cover in the overview
is obtained in the ordinary case using the initial old problem and
all words spelled by letters, including the unit. All these generator
values have count at least one. Projecting Lemma 26's enlargement to
its set coordinate preserves ordinary products and insertion and is
exact at the chosen word. On a high-arity node the refined generator
images and the enlarged family at the idempotent representative justify
the insertion for any nonempty gap.

**Background.** A 539–866 supplies the quotient and intersection
proofs, the Boolean step, compactness, regular product neighbourhoods
and finite-word factorization. Lemma 7 and the covering equivalence
apply also to the empty fibre or empty list by allowing the empty
cover. Lemma 8 uses products with and without one prescribed letter.
Lemma 9 includes the empty representative by substitution at a cut.
Proposition 10 uses $F^2=F$ on both sides of the replacement and the
subsequential limit of $h^{n!-1}$. Example 11 and the finite-query
argument in A 867–896 have exactly the input model in I8.

**Computation.** A 898–1193 implements I2–I3. Lemma 12 uses the
ambient monoid on the first assertion and a power monoid on the second.
The permutation argument needs both $FG=G$ and $GF=G$ and uses
inclusion only in this latter setting. Examples 13 and 14 have the
witnesses and inherited restrictions of I8. The table on page 14
retains both copies of $X^-$, with the other bound $2^{64}$ inside
$Y^-$. Definition 15 specifies positive levels, the full integer range
of bounds, and the separate coordinates on repeated extension. The
algorithm tests the tuple before powering, increases just the indicated
bound and appends an unrestricted coordinate in (7). Lemma 16
minimizes a nonnegative vector for a fixed upper bound on the displayed
levels. Its strict drop at level $i$ survives every finite safe addition
below $i$. Safety of the new position thus follows before applying
safety of the old one to the reversed call. The final construction
induction has no level bound on nested suppliers.

**Exactness.** A 1195–1427 defines the least families in supplier
order. The alternative comparison at A 1251–1256 licenses an arbitrary
quotienting lattice for a structural step. Theorem 5 follows from
Theorem 21 with two initial problems and a single unrestricted new
coordinate, by both minimality inclusions. Lemma 18 preserves every
tuple on the boundary $c(t_k)=d$ at its actual word, including all
other coordinates and through limits. Lemma 19 defines generators
directly from (9). Their compactness and generation require no change
of bound. Remark 20 uses the ordinary monoid and concerns simultaneous
rounds only. A 1386–1426 proves (8) for the algorithm by testing
the exact generator values. At higher levels the same $z$ supplies
$m$ and a set containing $t$ under the raised bound. Occurrence at
some word is preserved by independent products, and a finite tuple
cannot appear solely at a limit. Subsets enter only at the output.

**The three new structural proofs.** A 1428–1943 keeps all problem
bounds fixed. In Lemma 22 both halves of a split belong to the original
families. Simultaneous factorization along a subsequence proves
comparability of cuts and closure of the retained family. Products
and limits retain $t^\omega$ before the insertion case. The output
already belongs to the original family on the intact copy, and (10)
handles both orientations. Lemma 23 then supplies the product and
closed membership facts required for (11).

Lemma 25 and the proof of Theorem 21 use the count in the entire
old product. Positivity of all factors gives
$c_{M_Y}(t)\ge c_{M_Y}(t^\omega)>c_{M_Y}(r)$ at a strict output
$r$. The hypothesis on all words above the threshold in count
provides both required tuples. Reusing the actual old insertion
allows any new coordinate. The absorption calculation in I6 restores
the greatest set at the powered word. The cyclic example on pages
20–21 demonstrates why powering alone may miss it.

Lemma 26 closes the whole finite image under products and insertion.
Projection preserves multiplication as a monoid map and sends each
permitted middle to a permitted middle. The maximal count is chosen
globally among pairs outside $Q$ in the intersection, before choosing
the separating $\gamma$. Factoring the image of that very pair is
essential to carry its last-coordinate count to an escaping strict
output. The chosen input representatives belong to $U_m$ and to
the decreasing preimages with the same premise tuple. Their limit
has higher count and therefore belongs to $Q$ with that tuple.
Stability contradicts the finite exclusion. This proves the whole
intersection and then exactness at a fixed word, without requiring
an effective refinement.

The final descent begins at $|M_Y|$. Lemma 27 preserves the same
generator value at the representative, so the leaf still meets
the threshold. In the limit argument the old product eventually equals
the target $l$, forcing every factor to have count at least $d$.
Equation (12) holds throughout a product of cells. At a higher-arity
node the common idempotent pair, representative and middle witnesses
give a bound containing $F\cup FD_X(v_e)F$ as in I6. The rightmost
short match eliminates that product from the remaining short intervals,
yielding the stated length recurrence. The resulting fixed product
on a subsequence is closed. Soundness is used in the original family
at $u$ after recovering exactness there.

**Applications.** A 1945–2099 gives the two maximal zero-fibre
sets, the branch and component arguments for the logical correspondence,
the positive decision followed by the effective sentence search, and
the separate empty-word reduction. The component constants preserve
quantification on empty factors. A 2100–2468 retains all hypotheses
of I7. The syntactic group classes belong to the base by quotient
and Boolean closure. The identity condition is closed and all new
insertions needed at the unit or in compression are at idempotents.
Lemma 25 repeats the same old witnesses. In (14) the raised bound
preserves the premise by Lemma 18. The test compares both base images
before powering and at higher levels requires one joint identity
occurrence. The automaton realizes precisely the joint finite images
of paths and generator products for each syntactic group morphism.
Compact separation gives (16) without assuming each path label realizes
its tuple. The final step uses unrestricted nonemptiness and projects
both components. Example 35 has the six ordered maps of H9, with $011$
separated from $000$. The general question in §8 remains open here.

**References and tests.** The bibliography and citation sources
agree with Q. I checked [the local forest formulation](../../../src/main-fix.tex)
at lines 398–409 and the [prior reference checks](../../clean-1/reviews/reviewer-v1.md)
at lines 19 and 35 for the forest height and the listed results of
Place and of Place and Zeitoun. Use evaluation of nonempty sequences
in $N\times M_Y$ and $2^{M_X}$, with height zero at leaves.
Both editions cite Kufleitner as [3] and Simon as [12] in the full
and [11] in the short edition. I rechecked Theorem 4.1(3) of
[Pin's local survey](../../../doc/pin-45-years-dotdepth.pdf) for the
half-level index. No external retrieval or priority search was made.

I read and reran [A's finite checks](check-examples.py), SHA-256
731983cacf6efa270c098a55f9401236e93679fe4b250c7a5f7033ba2f83416a.
The results agree with [the report](finite-checks.md). The stronger
checks beyond I9 include both copies of the first cyclic bound, the
two different inner bounds and the whole tuple count at strict
outputs. The two-coordinate level-one checks cover 1,239 bound pairs
and 172 patterns, with 957 separate simultaneous closure tests.
The factor monoid gives 119 occurrences and 430 pairs after taking
subsets. These finite checks support the stated arithmetic only.

## I11. Scientific assessment of revisions B and C

I checked the [B change](b.patch) against A and the [C change](c.patch)
against B by direct comparison of the frozen sources. I verified the
[B manifest](b.sha256) and [C manifest](c.sha256) in their respective
build directories. The source SHA-256 values are

* B 18b0373ca432a49ece5c0c253125202b820a555b1decf72bdf37e99e079e7b57
* C c015bc17c7222c95cb3af9c421d07bc7f86d0346399972897777f97b8599e536

The working files matched C. Independent text extraction and rendering
matched all 31 full and 27 short pages in each revision. I inspected
B's changes on pages 6, 14, 15, 24 and 25, and C's on pages 1, 7,
14, 19 and 24. The changed pages are identical between editions
except for page 7, which I inspected in both.

B 424–445 identifies the lower tuple $(s',F')$ in $L$ and the upper
tuple $(m',K)$ in $N$. Their restricted problems persist in
$L\times 2^N$ and the added coordinate has bound zero, as required by
Theorem 21. In particular the old restrictions still apply inside
the problem supplying the members of the new set. The reminder on
page 14 keeps the input tuple before powering at the word above
the witness for $m$ in (7). The vector in Lemma 16 is unchanged.
The shorter question in §6.1 fits on page 24 and Example 28 still
takes subsets separately in the two cases.

C 470–487 resolves the ambiguity about replacing a product on page 7.
The two disjoint blocks with idempotent bound product $F$ are retained.
Only the product of preimages for the children strictly between them
is replaced by $K_e$ when there is at least one such child, as in
C 1865–1893. For an arbitrary word $y\in K_e$ the idempotent
representative $h=v_e$ satisfies $D(y)\subseteq D(h)$ in the
ordinary specialization. The retained products guarantee
$D(w_i)\subseteq F$ for the words in either block. Consequently
$$
 D(w_1yw_2)=D(w_1)D(y)D(w_2)\subseteq FD(h)F.
$$
The enlarged family contains the common bound throughout $K_e$,
and the displayed inclusion controls every word of the new product.
Adjacency uses $FF=F$ without adding any middle factor. This is
exactly the distinction needed for (12). The closing sentence on
page 24 still uses (11) at the target word to finish the descent.
The other edits in C affect line breaking only.

I approve both editions of B and both editions of C on scientific
grounds under I0–I10. No scientific correction remains.

## I12. Scientific assessment of revisions D and E

I verified the [D change](d.patch) from C and the [E change](e.patch)
from D against the frozen sources, and checked the [D](d.sha256)
and [E](e.sha256) manifests. The final [source](../main.tex) has
SHA-256 c759d2d238678deb47b49e50d6abf5c01b2c7ce7f1d0bd26f473afccb399a4ba.
The working files matched E. Only page 24 changed in the extracted
texts and page images. I independently rendered that page from each
PDF in D and E and inspected the two revised endings. In each revision
the full and logic-only editions agree on that page.

D shortened the final sentence. E identifies the two inductions
explicitly. Line 1922 concludes the induction on forest height for
(12) and the length bound, using the bound for the children to
obtain the parent's bound. Line 1939 concludes the descending step
for $d$ begun at lines 1788–1794. Once the approximating products
have old value $l$, each generator has count at least $d$. At the
limit the fixed product of preimages still satisfies (12), and
agreement with $P_Z$ at $u$ lets (11) force $F=D_X(u)$. This proves
attainment at every word for all old tuples of count at least $d$.
Starting at $|M_Y|$ and descending to one covers every old tuple.

I approve both editions of D and the final full and logic-only
editions of E on scientific grounds under I0–I11. No scientific
correction remains.

## I13. Scientific assessment of revision F

F supersedes the working copies checked in I12. I verified the
[change from E](f.patch) and [F manifest](f.sha256) against the
frozen files and working copies. The [source](../main.tex) has
SHA-256 0fa232880e59267e91bd598243a941694a7a4255f1a46e71e6221a0b6418b63d.
I checked the extracted texts of both editions and inspected
independent renderings of all changed pages, page 23 in each
edition and page 28 in the full edition.

F 1781–1786 correctly recalls $D_X(u)=\bigcup_{u\le_{\mathcal W}v}P_X(v)$.
Equation (11) gives containment. The proof still seeks the whole
set at the same $u$ with each individual old tuple in $P_Y(u)$,
as Theorem 21 requires.

F 2246–2262 recalls the insertion bound on position $k$ supplied
by $Y$. Here $c(t_k)$ counts the distinct $t_kB$ for $B\subseteq M_Y$,
where $M_Y$ is built from $\theta=(\mu,\delta)$. The proposed step
has $c(t_k)>b_k$. Lemma 18 preserves its premise at equality after
raising the bound. Equation (14) retains both the group agreement
and the comparison in $\mathcal V_i$, as needed for §7.5.

I approve the full and logic-only editions of F on scientific
grounds under I0–I12. No scientific correction remains.

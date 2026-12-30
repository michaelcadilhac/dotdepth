# Scientific record for clean-8 from G

## I14. Scope of the independent check of G

This continues [I0–I13 through F](science.md), SHA-256
73ddfbade5ae18b35aaf6fffa9ad541bec611eb37718a595ad2a944da24bb039.
The full proofs in I1–I8, their links to the earlier arguments, the
test limitations in I9–I10 and the history through I13 remain in force.
The section numbers and line numbers below refer to
[frozen G](../build/g/main.tex), SHA-256
b50b431a2711757a73ad9de6ca221da3ed8106e70c9d21f22bfaa6977fefe0b7.

I checked all 2,479 lines against [F](../build/f/main.tex). The
[patch](g.patch) is exactly the unified diff with the recorded
labels. It has SHA-256
0ce780e78d94b20556c5f5cf33bfc351499c67384eaf3e68c743c4fb5d874bb1.
I verified the three entries of each manifest [F](f.sha256) and
[G](g.sha256). Fresh text extraction with layout and independent
Poppler rendering at 1,100 pixels on the long side matched the
saved text and page pixels for both 31-page and both 27-page PDFs.
I inspected all full G pages, plus logic-only pages 2, 7, 23, 26 and
27. The other 22 short pages are identical to the full pages. The
short version omits the group preview and stops after Remark 30,
with the forest citations [3] and [11] in place of [3] and [12].
I used the conventions at [src/main.tex](../../../src/main-flawed.tex)
292–367 and 423–545 for languages, finite monoids, words, limits and
extensions. The present argument is over a fixed alphabet. It does
not require a variety or invariance under a change of alphabet.

I sent the independent findings before consulting the G readings.
I find the arguments and examples of F preserved in G. The new
scope collision at 201–214 should be corrected. The other local
distinctions in I15–I16 should be made explicit where the prose can
suggest a stronger or differently typed assertion. This assessment
concerns scientific content. It does not certify a later source,
accessibility or referee acceptance.

## I15. Audit of arguments and notation in G

### Questions, levels and witnesses

At 44–219 and 297–309 the two automata describe arbitrary regular
languages $L,L'\subseteq A^+$, the separator is $K$, and membership
uses $L'=A^+\setminus L$. At 201–203 the example of taking a quotient
uses $L\in\mathcal V$ just before the return to the input automata.
Use a separate $R\in\mathcal V$ and $\{w\mid xwy\in R\}$ there.
The first input need not belong to the base. If it did, it would
already separate itself from every disjoint second input.
Take complements in $A^*$ in (1), including on empty factors. The
scattered subword test preserves every existential witness in $a$
on passage to $ab$. The last-letter test has the stated two blocks.
The singleton $\{\varepsilon\}$ is the complement of the union of
the letter tests.

G replaces F's ordinary set $F$ by $E$ and the varying right
multiplier by $F$. With $U=\widehat{A^*}$, (2) says
$$
\exists u\in U\quad \widehat\mu(u)=s,\qquad
\forall m\in E\ \exists v_m\in U\quad
u\le_{\mathcal W}v_m,\quad \widehat\mu(v_m)=m,
$$
where the outer quantifier governs both conditions. The singleton
case detects failure by Lemma 7. Equation (3) excludes every such
singleton pair between the two accepting sets. Equivalently one
intersects separators over the second set of images, then takes
their union over the first set. In the covering variant each
profinite first witness in the fibre must miss at least one upper
image. Lemma 7 separates that point from the corresponding compact
fibre. A finite subcover suffices. Conversely a finite cover covers
the closure, and a member containing a common first witness must
meet every listed fibre by approximation. Empty intersections and
unions and the empty cover handle the empty cases.

At 268–295 and 1963–1991 the nonzero fibres are isolated finite
words. Below either length-three target every profinite witness
is finite by the length-four test. The common scattered subwords
are exactly $\varepsilon,a,b,ab,ba$, none of image zero. The only
zero-image subwords occurring separately are $aa,bb$.
The square of $\{1,a,b,ab\}$ contains all eight elements, including
$aa=0$ in the factor monoid. Thus the two maximal sets at zero are
$M\{a\}M\{a\}M=\{0,aba\}$ and $M\{b\}M\{b\}M=\{0,bab\}$.
Taking their subsets separately excludes the spurious union.

### The ordinary theorem and preliminaries

At 312–497 and 540–875 a word $w$ is finite. A profinite word
$u$ is a coherent tuple of eventual finite images. The constant
sequence embeds each $w$, since recognizing a singleton separates
distinct words. Finite realizability and the diagonal argument
give density, closure by sequences and compactness. A relation
closed in the indicated compact product has closed projection by
subsequence selection. A morphism $\alpha$ on $A^*$ gives the
extension $\widehat\alpha$ by its coordinate. In particular
$\widehat\alpha(\overline L)=\alpha(L)$. The closure of a regular
language is a recognizable preimage. Taking closures respects
Boolean operations by eventual membership and products by compactness
and approximation. Finite words are isolated. A fixed finite number
of factors in a finite word must all be finite by taking a recurrent
factorization of its approximants. These facts justify all the uses
of finite cuts below.

The quotient profile $q$ is finite and the order by inclusion is
compatible because all two-sided quotients are retained. A merged
list of marks can therefore replace each intervening factor by its
upward profile. Taking the finite union gives intersection in Lemma 6.
Consuming a letter in the first factor or as a first mark gives left
quotients, and the symmetric construction gives right quotients.
Splitting at the first letter of the right factor, with a separate
empty case, gives unmarked concatenation. Consequently the next
polynomial closure contains both the current class and its dual
by induction from the constants. It equals polynomial closure of
their Boolean closure. The half-level number is $j-1/2$.

For Lemma 8 take successively longer finite lists of requirements
on the two lower factors. Their intersections give a marked or
unmarked product containing the upper profinite word. Compactness
gives both factors in a common limit, proving the hard inclusion
in $D(uv)=D(u)D(v)$. Compatibility gives the other one. In Lemma 9
the morphism recognizes the entire product and every quotient of
each gap language. The quotient around the unmarked interior copy
contains its finite representative $w$, hence $h$ by recognition,
then $z$ by comparison in $\mathcal V$, then $w'$ by recognition.
The $k+3$ copies leave at least one such interior copy. Its flanks
have the idempotent image of $h$. An empty copy uses the cut.

Proposition 10 and Definition 4 allow $h$ to be arbitrary. If
$u=h^\omega$ and $v$ is a limit of $h^{n!-1}$, then
$u=vh=hv\le_{\mathcal V}vz$. Apply Lemma 9 at $u$.
Fixed-image membership is closed by compact projection, so
$E^2=E\subseteq D(h)$ gives $E\subseteq D(u)\cap D(v)$.
The identity $E\{m\}E=EE\{m\}E$ then bounds this set by
$D(u(vz)u)\subseteq D(u)$. The enlarged set need not be
idempotent. Its square permits two replacements through multiplication
at $u^2=u$. The converse, attainment of the full set, uses Theorem 21
with two initial problems. Attaching the forced image or forgetting
it respects the respective rules by continuity and density, giving
both minimality inclusions. The finite task asks where a pair occurs
existentially and takes subsets only at the end.

### Reversals, termination and correctness

At 876–1047 the unary example separates the two notions of input.
A marked product with all gaps $\{\varepsilon\}$ isolates each finite
word at level two, while insertion from $a^4$ with middle $a$ gives
$\{1,g\}$ at $u=(a^4)^\omega=a^\omega$. Cubing gives the group.
Any finite adaptive transcript of image queries on $u$ is duplicated
by a sufficiently late $a^{n!}$ with answer $\{1\}$ instead of $M$.
This tests only that input model.

For $x=(g,\{g\})$, $e=x^4$, the first bound is $16$.
The next letter image is $y=(g,\{x\})$ and $f=y^4=(1,\{e\})$.
Since $|M\times2^M|=64$, the second bound is $2^{64}$.
At level one the input unit and the proposed middle occur
independently under their restrictions. In the third product
the first tuple at the unit stays $e^\omega=e$ on insertion.
Multiplication gives
$(x,\{y\})^3(e,\{f,y\})=(x^3,\{y^3,f\})$.
This allows the preceding insertion from $f$ and then
$y(1,\{e,x^3\})=(g,\{x,e\})$. Starting at level two one can
test $x^3$ directly. Starting at level three, take a limit $v$
of $(a^4)^{n!-1}$. Reversal of $a^3\le_{\Sigma_1}a^4$ and left
multiplication by $v$ give $u\le_{\Pi_1}va^3$. Insertion at
$u$ and multiplication on the left by $a$ give
$au\le_{\Sigma_2}au(va^3)u=u$ by commutation and $va^4=u$.
Thus $h=u$ gives $e$ even under the restriction and
$z=au$ has image $g$ in (6).

At 930–961 and 1049–1434, $c_N(t)=|tN|$ counts distinct right
products. For $N=2^H$ the count of $E$ ranges over all $F\subseteq H$.
In Lemma 12, $EG=GE=G$ for $G=E\cup E\{m\}E$. Equality in
$GN\subseteq EN$ would make multiplication by $G$ permute $EN$,
impossible since the orbit of $E$ then has a strict increase and
cannot return by monotonicity. Both sides of a product can only
decrease the count. The full direct product is important throughout.
In particular the letter images need not generate it.

Definition 15 records the supplier, the level and the bound of
each set coordinate separately. The termination proof in I3
applies to the levels of the displayed factors only. Minimizing
the vector of total remaining bound increases for each level
from a fixed upper bound down to one permits arbitrary safe
additions at lower levels after the strict decrease. This proves
safety of the new coordinate before applying safety of the old
one to the reversed call. Induction on supplier formation then
gives safety of all coordinates, including nested repetitions.

Definition 17 uses the previously defined supplier families.
The first component of any obtainable tuple at $u$ is
$\widehat\mu(u)$. With no insertions only $\widehat\beta_X(u)$
occurs. Raising just the selected bound to $d$ preserves all
tuples of selected count at least $d$ at each $u$. The proof
enlarges the restricted solution by every tuple below $d$ at every
$u$. Strict insertions newly excluded have output below $d$,
powers suffice for nonstrict ones and changing another coordinate
cannot raise the count. Minimality proves the assertion, including
equality at $d$. The compact generators in Lemma 19 use the
original premises. Their products and limits meet all rules,
since strict conclusions are generators and nonstrict ones are
powers and limits. Remark 20 bounds simultaneous rounds for
Definition 4 alone. New strict conclusions after round one
require a new input in the previous round. A new product has a
new factor, and a sequence converging outside a closed previous
round is eventually outside it. Thus a new set in round $n$ has
count at most $2^{|M|}-n$.

In the finite recursion test $t$ before powering. The count
threshold preserves this exact input at each $h$. At level one
the two occurrences are independent. At higher levels one $z$
must give $m$ and admit $t$ above it by the reversed comparison.
Theorem 21 makes this equivalent to the existence at $z$ of a
tuple $(m,K)$ with $t\in K$ on the extended problem. Products can
combine independent generators, and limits add no finite tuple
value. This gives (8) by induction over the terminating calls.

### Attainment and finite approximation

The proofs at 1437–1951 have unchanged bounds throughout, as
in I4–I6. In Lemma 22 retain exactly the tuples splittable at
every cut into members of the original families. A finite list of
factorizations lifts along one common subsequence by recognizable
products of coordinate preimages. Two cuts can thus be compared
on finite approximants, with a fixed orientation and a convergent
intervening word along a subsequence. This gives product closure by
splitting one factor and limit closure by taking constant tuple
pieces. At $p=h^\omega$ the retained $t^\omega$ splits as $t't''$
on the copy of $p$ cut by the requested split of $pp$. The full
output $r$ belongs to the original family on the intact copy.
Equation (10) gives $r=t'(t''r)$ or $r=(rt')t''$.
Minimality gives the splitting equality. Lemmas 8 and 22 give
multiplicativity of $D_X$, and compact projection gives closed
membership. For (11) old insertions project to old insertions
and power the new set. New insertions power the old tuple and
use the argument of Proposition 10 with $D_X$.

For $I=D_X(\varepsilon)$ insert each member separately into the
unit singleton. All sets contain the unit, so their product contains
$I$ and (11) gives equality. Isolation of $a$ and idempotence of
all insertion witnesses at output force the sole nonempty factor
of a generator product at $a$ to be the letter seed. The marked
cut in Lemma 8 and splitting now give
$D_X(a)=I\{\beta_X(a)\}I$. This proves the two initial generator
cases. For a strict old output $r$ the count in the whole old
monoid satisfies $c(t)\ge c(t^\omega)>c(r)$, since the factors of
the direct product have positive counts and only one loses count
in the second step. Induction supplies both $(t,D_X(h))$ and
$(t^\omega,D_X(u))$ for $u=h^\omega$. Reusing the old insertion
requires only the old selected set to be idempotent. The new set
may shrink to $D_X(h)^\omega$, as $\{1\}$ versus $M$ in the cyclic
example. For $hv=vh=u$ choose $n>0$ with $D_X(h)^n=D_X(h)^\omega$.
Then $u=h^nv^n$ gives $D_X(u)=D_X(h)^\omega D_X(v)^n$.
Multiplying by the second tuple restores the full set because
$rt^\omega=r$ and the idempotent left factor fixes $D_X(u)$.

In Lemma 26 the defined notation $\alpha Q$ uses
$(u,t)\mapsto(\widehat\alpha(u),t)$. The finite submonoid
$Q_\alpha$ closes this image under insertion wherever the input
image meets $\widehat\alpha(U_m)$. Pull back along the same map.
Refinements preserve every permitted step under projection, so the
pullbacks decrease along the joins. Maximize the last-coordinate
count globally among all pairs in the intersection outside $Q$.
Then choose a finite projection excluding this pair from the
projected $Q$. Factoring that same pair at every finer stage
forces a strict output outside this projection. Its count is at
least the selected count, so its input has strictly greater count.
Choose representatives in the closed $U_m$ with the input image,
fixing the input, middle and output tuples along a subsequence.
Their limit belongs to every decreasing pullback at the fixed
input tuple and hence to $Q$ by maximality. Stability contradicts
the finite exclusion by eventual equality. This proves the full
intersection. At a fixed $u_0$ finitely many exclusions suffice.
There is no effective stopping claim.

Lemma 27 gives a representative $v_x$ agreeing in the coarser
image and satisfying every indicated closed condition meeting
$K_x=\widehat\beta^{-1}(x)$. The limiting argument uses finitely
many conditions, so those met infinitely often account for
every late preimage along a convergent bad subsequence. It does
not require $v_x\in K_x$. In the forest apply this to each generator
fibre, each membership in $D_X$ and idempotence. Thus the same
generator value and its count transfer to the representative at a
leaf. For an idempotent cell image the representative is idempotent
because the cell contains a power. Binary products preserve (12).
At higher arity all nonempty intervals have the same idempotent
pair $(e,l)$. Two disjoint intervals of equal idempotent bound
product $E$ give $(l,E)\in Q(v_e)$. Stability at $v_e$ permits
insertion of each $m\in D_X(v_e)$. Multiplying all results and
using absorption gives a bound containing $E\cup ED_X(v_e)E$.
Only a nonempty intervening product of preimages is enlarged
to $K_e$. On the resulting product the outer intervals still
give bounds $E$, and every middle point has $D_X$ contained in
$D_X(v_e)$. Adjacency needs only $EE=E$.

The two finite forest applications use nonempty sequences in
$N\times M_Y$ and $H=2^{M_X}$ with height zero at leaves.
For $r=2^{3|H|}+1$ a tree on $r$ bounds has a node of arity at
least three. A child yields a nonempty idempotent interval.
Matching in the suffix uses the last disjoint occurrence of length
at most $r$. Without a match keep the first interval alone.
Each step excludes this product on all short intervals of the
remaining suffix. At most $|H|$ steps give the stated length
$|H|(2rk+1)+(r-1)k$ for child length at most $k$. Products
converging to the fixed pair $(u_0,l_0)$ eventually have value
$l_0$, hence each generator has count at least $d$. The empty
product is represented by the unit. The bounded height leaves
only finitely many products of cells. A fixed closed product and
bound along a subsequence satisfy (12) at $u_0$ itself. There
$Q=P_Z$ fibrewise, so (11) gives the whole $D_X(u_0)$ with
$l_0$. The descent from $|M_Y|$ to one covers every tuple.

### Sentences, extension and limitations

At 1993–2107 the induction over $A^*$ uses the quantifier pattern
along each branch in negation normal form. Relativizing to a gap
uses a conjunction or implication with a quantifier-free guard.
In the reverse translation distribute initial existentials over
disjunctions and combine independent existential blocks in
conjunctions. Both operations preserve truth even with no positions.
Fixing the order type, labels and components of assignments decides
all cross-component atoms. Split a quantifier by the component
of its variable. For an existential, distribute into disjunctive
normal form and bind the local part of each conjunction. A missing
part contributes $\exists y\,\mathrm{true}$. Dually, use conjunctive
normal form with $\forall y\,\mathrm{false}$ for a missing local
disjunct. These tests respect empty factors. The remaining sentences
on factors satisfy the dual pattern of $i-1$ blocks. Intersections
and unions give the required marked products, including zero marks.
Only on the final nonempty domain is it necessary to merge freely
across independent operands to obtain prenex form. After the finite
test with both automata rejecting $\varepsilon$, search for a sentence
on positive instances using separate assignment tracks, regular
Boolean tests and projection. For disjoint inputs on $A^*$ use a
fresh existential guard if $\varepsilon\notin L$. Otherwise the
first existential block is empty. At one block only $A^*$ can
separate, and for more blocks negate and swap the inputs on $A^+$.
The fresh universal guard on the negated returned sentence accepts
$\varepsilon$. These transformations all preserve the required block
budget.

At 2109–2475, for $i>1$ the lattice generated by the dual of
$\mathcal P_{i-1}$ and $\mathcal C$ gives precisely the reverse
$\mathcal P_{i-1}$ comparison and the forward $\mathcal C$
comparison. For $i\ge3$ the dual already contains
$\mathrm{Bool}(\mathcal P_{i-2})$ and hence $\mathcal C$.
For $i=2$ it contains $\mathcal C$ when that base is Boolean.
Taking polynomial closure recovers $\mathcal P_i$ since it
contains the preceding class and its dual and is closed under
marked products. No inverse morphism closure is used.

For $\mathcal G$ as in I7 every syntactic morphism of its languages
has group image since a finite group submonoid has inverses by powers
and its quotient is a group. The syntactic fibres are Boolean
combinations of two-sided quotients, so equivalence on $\mathcal G$
is simultaneous equality on these extensions. Idempotent profinite
words map to the unit. Use the reachable image $N$ of
$\theta=(\mu,\delta)$ where $\delta$ compares the base only on
the identity class in (13). An effective listing of the finite
quotienting lattice by automata gives this membership profile by
the argument for $q$. If $\mathcal C=\mathcal G$ use the trivial
morphism. Requiring identity agreement of $h$ in every insertion
also forces it for $z$. Closedness, the threshold argument, splitting
and the upper bound persist. In approximation intersect $U_m$
with the closed identity class. The fresh insertions in attainment
are at the unit and at idempotent representatives. An old insertion
can be repeated with the original $h$. Thus Theorem 21 still holds
without needing equality of all restricted and unrestricted families.

Theorem 34 supplies one regular $K_r$ for all indicated syntactic
morphisms. The automaton multiplies by letter images and successful
strict outputs, with the empty path for the unit. For every such
$\sigma$, the label and the profinite witness of an insertion
satisfy $\sigma(\varepsilon)=\widehat\sigma(h^\omega)=1$.
Products of generators and paths correspond in both directions on
the tuple and this image. Limits add no finite pair, proving (15).
For each $J=\sigma^{-1}(E)$ in $\mathcal G$, intersect (15) with
$E$ to see that $J$ meets $K_r$ exactly when its closure meets
the compact occurrence fibre. Compact separation of that fibre
from $\{\varepsilon\}$ with the latter as first input gives (16).
This produces one occurrence simultaneously agreeing with the
empty word on every language.

Induction on the same terminating calls compares $\delta_t$
and $\delta_m$ before powering. With the identity test on both
occurrences at level one, (13) is sufficient. At higher levels
use (16) on one reversed occurrence $(m,K)$ with $t\in K$.
Theorem 21 gives exactly the two required witnesses with the
reversed inequality, and agreement propagates from $z$ to $h$.
This proves the successful transition test using (14) and Lemma 18
at equality. At output simple nonemptiness of $K_{(s,G)}$ suffices
by the trivial syntactic morphism. This tests existence somewhere.
Project both components through $\pi$ and take all subsets of
$\pi(G)$. Pointwise attainment and (11) give both inclusions
for the relation on $M$.

In Example 35 the six monotone maps at
$\varepsilon,a,b,ab,ba,bb$ are $012,022,001,011,002,000$ under
left-to-right composition. Pointwise order is compatible by
monotonicity. The inequality $012\le022$ and identity agreement
give $\varepsilon\le_{\mathcal C}a^\omega$. Insertion at the
unit, multiplication by $b$ and powering give
$b^\omega\le_{\mathcal P_1}(a^\omega b)^\omega$.
The images of $z,h,hzh$ are respectively $000,011,000$.
The upper set of $011$ separates the two fibres. This refutes
reversal alone at level two. The example uses ordinary images.
If needed the finite profile factors through $\mu$ here, so
the reachable image of $\theta$ identifies with $M$ by projection.
The general questions about arbitrary quotienting bases in §8
remain open in this argument.

### Evidence and dependencies

I read and reran the unchanged [finite checks](check-examples.py)
with assertions enabled. The hash agrees with I10. I reproduced
the two cyclic computations including the two copies of the bound
16, the distinct inner bounds, the 1,239 bound pairs, 172 patterns,
957 simultaneous closures, 119 occurrences and 430 output pairs in
the factor example, and the six maps. These tests only corroborate
finite calculations. They do not test existence at profinite limits.
I checked the half-level indexing against Theorem 4.1(3) of the
[local Pin survey](../../../doc/pin-45-years-dotdepth.pdf). Applying
the [local finite forest statement](../../../src/main-fix.tex) at
398–409 to the product-evaluation morphism $T^+\to T$ gives the
precise forest form at 1844–1850. The role of that imported theorem
and the extent of earlier literature checks remain as in I0 and
I10. The references and theorem locators were unchanged. I made
no external retrieval or independent priority assessment.

## I16. Scientific answers after the independent report

These address the [student reading](../reviews/student-g.md),
[James](../reviews/james-g.md) and
[Blondin–Pérez](../reviews/blondin-perez-g.md). They authorize
local clarifications. Their implementation must still be checked.

* **B1–B3, G 66–99, 174–181, 201–242 and 321–358.** Sequences
  may have profinite entries. For each finite morphism separately
  the extended images must eventually agree with the limit image.
  Membership of the limit in a regular language is equivalent
  to eventual membership by recognition. State the constant-sequence
  embedding before Example 2. A finite morphism here is from $A^*$
  into a finite monoid. The image at a limit is read via its
  extension. Start the $A^*$ convention before taking duals.
  The recursion needs one $h$ giving the exact input $E$ and the
  comparison with $z$. Mere occurrence of $(s,E)$ somewhere loses
  that connection. The stronger bound lets one ask about this
  same premise without depending on that insertion. It does not
  give a recognizable description of all such $h$ or a procedure
  on given profinite inputs.
* **B4, G 425–447.** Let $X^-$ be the first restricted problem
  and $Y$ the first reversal. The full monoids are
  $N=M\times 2^M$ and $H=M\times 2^N$. For a tuple $(m',K)$
  obtained at $v$, $\widehat\mu(v)=m'$ and precisely this $K$
  is generated at $v$. Each $p\in K$ occurs in $X^-$ at a possibly
  different $h_p$ above that same $v$ in $\Sigma_{j-1}$. This
  containment condition alone does not grant that $K$ itself
  was generated. Before restricting the new coordinate, the
  greatest such $K$ is the whole upper set by Theorem 21. For
  $K^2=K$, inserting $p'=(s',E')$ gives
  $((m')^\omega,K\cup K\{p'\}K)$ at $v^\omega$.
  For the strict test raise the bound in $Y$ to $c(K)$. Seek
  $u\le_{\Sigma_{j-2}}v$ with $p'\in P_{X^-}(u)$ and
  $(m',K)\in P_{Y^-}(v)$. In $N\times 2^H$ keep $X^-$ directly
  and inside $Y^-$, keep the raised bound on $Y^-$, and add a
  fresh unrestricted coordinate. A tuple $(p',J)$ with
  $(m',K)\in J$ tests exactly this joint occurrence.
* **B5–B6, G 449–497.** The finite cover of $A^*$ uses closed
  subsets of $U$. The enlarged family at $v$ depends on
  $\widehat\alpha(v)$ and agrees with the original one at the
  target. Every original set there is contained in $D(u)$ by
  Proposition 10. Retain the two outer intervals. Enlarge the
  product of the intervening cells, if nonempty in length, to
  the entire profinite preimage. The new bound covers the whole
  product with these flanks, as in (12). The second application
  of Simon supplies a short interval. Without a match keep the
  first interval and continue after it.
* **B7–B8, G 970–1047 and 1111–1115.** Before the examples
  specify the unit and letter rule for a new set coordinate.
  The letter is still $a$, with tuple formed from its lower
  value and the singleton of its upper value. Products are
  coordinatewise. An insertion on the new coordinate powers
  the lower tuple. At the unit it powers $e$. Multiplication
  then gives $x^3$. The inserted $y$ is the letter value in $Y^-$.
  Introduce $O(X)$ as the algorithm's output with the promised
  identification (8). The image of $\widehat\beta_X$ need not
  contain tuples produced by insertion.
* **B9–B11, G 1690–1748, 1805–1950 and 2188–2234.** Specify
  $m\in M_X$, and pull $Q_\alpha$ back on pairs as above.
  The maximized count is the number of distinct right products
  of $E$ in $2^{M_X}$. Use $u_0,l_0$ for the target and leave
  $u,l$ free to range over generators and nodes. At high arity
  it is the products below the children that have a common
  idempotent pair. Write $\widehat\beta$ for generator images
  in the limit argument. Extend each group morphism continuously
  before applying it to an idempotent profinite word. A list of
  automata for the finite lattice suffices. For a specified
  $\delta\colon A^*\to D$ the relation is needed on $\delta(A^*)$.
  Taking $j>0$ as input is justified under the stated hypotheses.
* **B12, G 2317–2319 and 2359–2404.** Every insertion in each
  recursive problem obeys the group restriction. The successful
  transition with empty label has generator $(h^\omega,r_k(t,m))$
  with $\widehat\sigma(h^\omega)=1=\sigma(\varepsilon)$. Match a
  path from the unit with a generator product by multiplying in
  order. Its endpoint is the tuple product and $\sigma$ of its
  label is $\widehat\sigma$ of the profinite product. Conversely
  replace each generator by its transition, using the empty path
  for the unit. This proves (15) by the finite image argument in
  I15. Unrestricted existence of an occurrence at some profinite
  word suffices for projection at output.

Other authorized changes include naming the two tuple factors
in Lemma 22 by $t',t''$, since $a,b$ stand for letters and $t_k$
for a coordinate. Use $q_n\to p$ to distinguish the approximating
sequence from the pieces $p_1,p_2$. In Lemma 9 make explicit the
recognition argument above. Use $C_r$ for the compact occurrence
fibre in (16), since the permission set $U_m$ in Lemma 26 has a
different meaning. For the trivial base, the initial product of
Example 11 at level two gives an empty transition to
$r=(1,\{1,g\})$ from insertion at $a^4$. Yet $r\notin P_X(\varepsilon)$
since $D(\varepsilon)=\{1\}$. This illustrates a possible failure
of pointwise correspondence in the constructed automaton. This
example concerns that construction specifically. In the
conclusion attribute attainment to all of Definition 4 and keep
the effective cases separate from the general pointwise theorem.

## I17. Scientific assessment of frozen H

**Verdict.** I approve the scientific content of both H editions
under the hypotheses and external source qualifications of I0–I15.
No substantive correction remains. This is an implementation check
of H following the independent G audit. Student and referee judgments
are separate. I did not use their assessments of H.

I verified [the H manifest](h.sha256) for the [source](../build/h/main.tex)
with SHA-256
756cbb94065181e596b913d22685174b9410d45a968f96705ec857a2ae6b3bd2
and both PDFs. The entire [patch](h.patch), SHA-256
3806e98c982460a5a9817bbc0844135cf9fe075080ca9dff118a30a0bb02b328,
agrees with direct comparison to frozen G. Independent text extraction
and Poppler rendering agreed with all 31 full and 27 short pages.
I inspected every changed full page, namely 1–7, 11–15, 18–19 and
21–30, and the distinct changed short pages 2, 7, 23 and 26.
The other short pages match either full H or the corresponding
short G pages checked in I14. No mathematical display or reference
was lost at a page boundary.

**B1–B3.** H 64–100, 174–181, 201–246 and 323–363 give the
coordinate interpretation, convergence for profinite terms and
eventual regular membership in both directions. At each morphism
the eventual index can be different. The constant sequence embeds
words before Example 2. The change to $A^*$ precedes complementation.
The quotient language at 201–203 uses $R$ throughout, keeping
$L,L'$ arbitrary. Finite representatives have the extended images
of $h,z$ for the fixed recognizing morphism. At 839–842 recognition
gives membership of $h$ from $w$, the inequality gives $z$, and
recognition gives $w'$. Squaring an insertion result permits two
replacements by multiplication. No idempotence of the result is
assumed. The need for one $h$ both giving $E$ and allowing $m$ now
precedes the count restriction.

**B4, B7 and B8.** H 399–444, 900–981, 1020–1051 and 1115–1153
distinguish availability at some profinite word from evaluation
of a supplied word. The first test requires the exact $E$ at
$h$ above $z$ in $\Sigma_{j-1}$. The full products
$N=M\times2^M$, $H=M\times2^N$, $N\times2^H$ have the required
types. In 435–439 the formula for the set coordinate is the
effect of a proposed insertion. Its permission depends on the
following test. Membership in the ambient product alone would
be insufficient. The test seeks the actual tuple $(m',K)$ at
$v$ and $(s',E')$ at $u\le_{\Sigma_{j-2}}v$. Members of $K$
may have different witnesses above that same $v$. Both restrictions
persist, with the first retained twice as confirmed on page 14,
and the newest bound is zero. The per-letter and unit seeds,
coordinatewise products and powering of the lower tuple agree
with Definitions 15 and 17. Example 14 powers $e$ and obtains
$x^3$ by multiplication. The level-three witnesses $h=u$ and
$z=au$ satisfy (6) by the duality argument of I15.
Equation (8) remains a theorem identifying the algorithm's output.
Products and limits alone supply $\{\widehat\mu(u)\}$ at each $u$
in the proof of Theorem 5. Subsets enter only at output.

**B5–B6 and B9–B10.** H 446–499 specifies a cover of $A^*$ by
closed subsets of $U$, dependence on $\widehat\alpha(v)$ and
exactness at the fixed limit. Proposition 10 gives the reverse
containment there. The two retained blocks bound an arbitrary
new middle by $ED(v)E\subseteq ED(h)E$. Applying the second
forest to a sufficiently long prefix forces a nonbinary node.
The rule for unmatched blocks agrees with the suffix argument
at 1919–1938. H 1483–1515 distinguishes $q_n$ from $p_1,p_2$
and uses tuple factors $t',t''$ in the correct order on both
sides of the cut. At 1691–1764 the middle is in $M_X$,
the pullback retains the finite tuple unchanged, and refinement
extends by density. The extremum uses the last count in $2^{M_X}$.
At 1812–1955 $u_0,l_0$ are fixed consistently at the choice of
enlargement and the return to the limit. Arbitrary generators
and node products can vary. Products below the children supply
the common idempotent pair. The inserted pair first belongs to
the enlargement, and exactness is invoked at $u_0$. Both
occurrences of the projected generator image use $\widehat\beta$.
The distinction between the two counts and the independence
of these three proofs from raising bounds are preserved.

**B11–B12 and applications.** H 1970–2009 separates multiplication
in the factor monoid from the word $aa$ and states the prenex
restriction in Proposition 29. The empty-factor argument and
the separate reduction on $A^*$ are unchanged. At 2193–2248
$\widehat\sigma$ acts on idempotent profinite words and
$\sigma$ on $\varepsilon$. The finite codomain $H$ of
$\delta$ is local to this section. The relation is defined on
$\delta(A^*)$, and (13) only uses it on the identity class.
Theorem 32 retains “effectively given” for the finite lattice.
The membership profile at 2251–2258 is computable from a list
of its languages by automata. Theorem 33 explicitly takes $j$
as input. The condition at 2267 applies to every insertion,
including recursive calls at 2366–2377. At 2324–2347 the compact
occurrence fibre $C_r$ remains distinct from the permission
set $U_m$. At 2390–2399 the path endpoint equals the tuple
product, the empty path gives the unit, and the image of the
label equals the extended image of the profinite product in each
syntactic group. This proves (15) in both directions. At 2402–2417
the projection needs occurrence at some $u$ with no identity test
on the output. The perspectives distinguish the general pointwise
theorem from the two effective settings and retain both open questions.

## I18. Final scoped scientific assessment of frozen I

I approve the scientific changes from H to I in both editions.
I checked only [the I patch](i.patch), SHA-256
143299bd255f06c6c8e7a028e9cbcb73929d8eff14bac94dea97af03ee8583f9,
and the requested [I renderings](../build/i/png/). I inspected full
pages 5–7, 12, 15 and 30 and short page 7. Short pages 5, 6, 12
and 15 are byte-identical to the corresponding full pages.
I17 supplies the prior assessment of the unchanged argument.

Page 5 now specifies each gap language $L_i\in\mathcal V$ of the
marked product, as required for its quotients. The convergence test
quantifies over each finite morphism $\alpha$ separately and evaluates
profinite terms by $\widehat\alpha$, leaving the fixed input $\mu$
unchanged. On page 6 the second reversal explicitly assumes the
tuple $(m',K)$ was obtained. It describes the proposed effect of
insertion and then tests permission with the exact $K$ at $v$
and $(s',E')$ at $u\le_{\Sigma_{j-2}}v$ under both restrictions.
The page break into page 7 leaves the unit and letter argument intact.

The reminders on pages 6, 12, 15 and 30 identify $\mathcal T$ as the
relation of common first witnesses. Taking subsets of each occurring
second component gives this relation by Theorem 5. The finite queries
at a specified $u$ remain a separate question. In the group case the
projection still uses occurrence at some $u$, projects both coordinates
and takes subsets of the projected set. No scientific issue remains
within this scope.

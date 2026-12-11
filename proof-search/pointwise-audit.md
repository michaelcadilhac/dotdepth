# Independent audit of pointwise generation and the support compiler

**Verdict.** The [pointwise hull theorem](pointwise-hull.md) holds for
compact atoms with the unit and for the literal diagonal seed. Its
individual row bound uses only the full demand. A single support
operation at a time suffices for closed generation. Both the bounded
induction below and the closure proof in the
[finite compiler](support-compiler.md) work. The latter gives a direct
termination proof for its finite syntax. The [projection
boundary](trace-boundary.md) is also valid for the trivial base.

I first checked the two mathematical claims from the
[stable expansion proof](stable-expansion-proof.md), then checked the
pointwise and compiler drafts against those arguments. This audit
uses the finite cover proof, including its factorization forest
argument, and the stated polynomial insertion and cut facts.

## Pointwise equality

Write $E$ for the demand monoid, $D(x)$ for the full support and
$d(F)$ for the maximum number of strict ideal descents ending at
$EFE$. Three details account for the sharper conclusion.

1. A product has depth at least the depth of either factor. A strict
   update $G>F=F^2$ has $FG=GF=G$. If $F=uGv$, then
   $|FE|\le |GE|$ and $GE\subseteq FE$, hence $GE=FE$. Multiplication
   on the left by $G$ maps $FE$ onto $GE$ and takes each $Fy$ to
   $Gy\ge Fy$. A permutation with this property fixes every element
   of the finite poset, contradicting $GF>F$. Thus the update
   strictly increases depth. These are exactly the rank comparisons
   in the cover proof. The forest keeps the whole record, since
   equality of the base products is still needed.
2. For an arbitrary finite quotient $\beta$, append $\beta x$ at $x$
   to the base label with equality order. This lifts hulls and each
   round exactly. The graph is closed, projection inverts the lift,
   multiplication preserves it and weakening leaves the observer
   unchanged. At $H^2=H$ the extra coordinate is idempotent and
   affects neither the middle tests nor strictness. The same rank
   applies to the lifted records. The cover can start with trivial
   test observation even when the $\beta$-fibres lie outside $V$.
3. In the last step of the cover proof keep the row $d(F)$ of the
   certificate and weaken only its base. For any $l\in[B](x)$ this
   gives an $H$ with $\beta H=\beta x$ and
   $(l,F)\in Q_{d(F)}(H)$ for some $F\supseteq D(x)$. The closed set
   $$
   \bigcup_{F\supseteq D(x)}\{H:(l,F)\in Q_{d(F)}(H)\}
   $$
   is independent of $\beta$. It meets every finite quotient cell of
   $x$, hence contains $x$. Soundness there forces $F=D(x)$. This
   proves the individual assertion, and nesting and weakening give
   $Q_b=[B]\uparrow S$. No monotonicity of ideal depth under
   weakening is assumed. In particular the proof gives no individual
   bound $d(F)$ for an arbitrary smaller demand $F$.

For fully decorated atoms the initial certificates follow by excluding
each missing slot's compact row with finitely many positive tests.
The resulting neighbourhood has rating exactly the centre's support.
Compactness at fixed lifted label and fine test cell gives a finite
list. For the diagonal, enlarge the unit record at fine value $1$.
The resulting witness keeps observer value $1$ and covers $\mu(U_1)$.
Put that witness on both sides of the diagonal letter record. This
certifies $U_1aU_1$ at the exact lifted letter label. Product depth
pays for both copies without an extra round. The argument also works
when there is no strict enlargement at the unit.

One hypothesis deserves explicit care. The cover proof uses closed
weakened product rows with unit and uses cuts on the targets $S$.
It never cuts a row $Q_n$. For general compact atoms $[B\uparrow S]$
can lack cuts, as seen already with atoms supported just at
$\varepsilon$ and $ab$. The effective hull constructor separately
requires cuts on its generator so that it can supply a target later.

**Boundary check.** An individual bound by the smaller demand's own
depth would be false for both seeds. Take a unary alphabet, the trivial
base, $W=P_2$ and $\mu(a)=g$ in the group $\{1,g\}$ of order two,
with graph target and equality order. Boolean closure of the unary
scattered subword tests gives the finite and cofinite languages.
Marked products preserve this family, since a sum of nonempty sets
of lengths is cofinite if any summand is cofinite and finite if all
are finite. Thus $a^\omega$ and $a^{\omega+1}$ agree on $P_2$.
The literals are isolated, so the fully decorated literal hull is
already the weakened diagonal. At $a^\omega$ the demand $\{g\}$ is
supported but absent from this initial row. It is a unit of the
demand monoid and has depth zero. The full demand $\{1,g\}$ has
depth one, with principal ideal $\{\varnothing,\{1,g\}\}$.

## An independent induction for a single support operation

At $(i,m)$ require the trace algorithm for every finite string with
levels at most $i$, at most $m$ occurrences of level $i$, and
arbitrarily many lower operations. Each level $k$ target supplies
unrestricted depth $k-1$. Induct uniformly on $i$ and then $m$.
Depth zero is the finite path construction. With no top operation
use the lower-depth result, which can count the occurrences in its
own finite input string.

Move one top operation with target $S$ to the front. The generator
$B\uparrow_i S$ has the remaining budget $m-1$ by prepending the
chosen operation. Use induction at $(i,m-1)$ to form its hull.
For each subsequent round commute all residual operations through
the addition, including those at level $i$. At an idempotent source
each extra full support is idempotent, so it can be adjoined to the
old record and weakened after the strict update. Conversely projection
forgets that coordinate and leaves strictness intact. The enlarged
old row supplies its traces and, when $i>1$, the depth $i-2$
restriction needed as a target in the reverse call on $S$. That
call uses the unrestricted depth $i-1$ of $S$. At $i=1$ only the
identity tests are needed. Thus addition, padding and inductive
generation preserve the remaining budget through all finitely many
rounds. Pointwise equality permits the residual operations directly
on the final row, with precisely the requested common source.

## Review of the finite syntax

The compiler proof also works without a numerical budget. The following
checks address the possible cycles between compilation and evaluation.

* The closure rule concerns the expression returned by the specified
  compiler. For a target in $G_{l-1}$ its literal table is available
  by terminating traces. Compilation then descends structurally in
  the source. The hull rule only builds the finitely many new rounds.
  Products use both full supports at each factorization. Rule (A)
  preserves admissibility because the enlarged source remains a
  target and projection gives the old support condition.
* At fixed $k$ the target classes in the closure rule are already
  defined. Unions of qualifying classes still qualify, and dropping
  the last level gives $G_k\subseteq G_{k-1}$. The class $X$ in the
  draft lies in $G_{k-1}$ by induction on its construction. Here the
  boundary case $C_k$ uses exactly the previous stage's extra
  addition case. This establishes termination before proving closure
  of $X$ under compilation. During that closure proof a $G_k$ leaf
  uses its defining rule, a hull introduces only allowed additions
  and an existing addition compiles only its source. Maximality now
  gives $X\subseteq G_k$.
* Only after this step is the observer lift $Q'$ known to be in
  $G_k$. Thus, for $k>0$ and both operands in $G_k$, evaluating
  $C_{k+1}(Q,S)$ calls $S\uparrow_k Q'$ with $Q'\in G_{k-1}$.
  The compiled result belongs to $G_k$ by definition. At $k=0$
  separate trace tests suffice. The family of these additions with
  arbitrary coordinate permutations and regroupings is closed under
  compilation through level $k$ by (A). This proves the extra case
  without invoking its own termination. Nested coordinate changes
  may equivalently be composed into a single permutation.
* Choosing $k$ at least the maximum addition index of the input
  permits structural induction on the original finite expression.
  The proof places a target subexpression in $G_k$ and then restricts
  it to $G_{i-1}$ as needed. It assumes no decrease in the maximum
  index or the size of the newly generated expressions.

The admissibility conditions are promises preserved by the stated
constructions. The algorithms do not decide arbitrary semantic typing
conditions or membership at an individually supplied profinite point.

## Review of the projection boundary

**Level one.** For a depth-zero target $S$, the finite table of
$E=\bigcup_y S(y)$ and the letter rows suffices. Repeated cuts and
products identify the labels above a finite scattered subword
$w=a_1\cdots a_n$ with $E S(a_1)E\cdots S(a_n)E$. For a fixed label
$m$ the accepted language $L_m$ is regular and downward closed for
scattered subwords. Its upward-closed complement has a finite basis.
Indeed, deleting loops from an accepting path of a deterministic
automaton for the complement gives an accepted scattered subword
shorter than the state count. Each resulting basis word has a
scattered-subword test disjoint from the whole $m$-row, including
profinite points, by the same cut calculation. Thus the complement
test excludes any $x$ admitting a $P_1$-upper in that row. Conversely
every finite word of $L_m$ admits such an upper, and closedness extends
this to $\overline{L_m}$. The support test is therefore effectively
clopen. Joining these tests to a single observer handles arbitrarily
many level-one operations while retaining a common source.

**The source.** For idempotent $e$, rewrite $xy=peq$ as
$xy=(pe)(eq)$. Comparing these cuts gives $x=peu$ or $y=ueq$,
so at least one factor belongs to $KeK$. Together
with the ideal property this proves exact multiplicativity of
$R_e$. Its two rows project to $B$ and $B(\beta e)B$ in the finite
image $B$ of $\beta$.

**The binary comparison.** Write $d=bbc$ and $v=(bc)^\omega$.
Every occurrence of $bb$ in $((bc)^n cc (bc)^n d)^j$ starts the
displayed delimiter. The period ends in $c$, so a seam creates no
additional occurrence. The gap between consecutive delimiters
contains $cc$, and any longer gap contains another delimiter. Neither
belongs to $(bc)^*$. This proves that the syntactic fibre of
$f=(v\,cc\,v d)^\omega$ avoids the forbidden factor language.
Every point of $K e_k K$ contains $d(bc)^{k!}d$, detected by a
$P_2$ marked product with empty internal gaps. This excludes every
finite $k$. For the limiting idempotent, both $v$ and $v\,cc\,v$
contain every binary scattered subword. Insertion in the Boolean
base of $P_2$ therefore gives $v\le_{P_2}v\,cc\,v$. Multiplication
by $d$ and passage to idempotent powers give $e_\infty\le_{P_2}f$.

**Uniformity.** In an image of size $s$, the eventual period and
preperiod of the powers of $\beta(bc)$ are at most $s$. For
$k\ge s+1$ its $k!$ power equals its idempotent power. The finite
simulation cutoff consequently produces exact projection programs
uniformly, with a positive answer precisely on nonhalting. The
adaptive oracle argument also works for Boolean projection replies,
or canonical traces $\varnothing$ and $\{\varepsilon\}$. A finite
accepting run sees only finitely many image sizes, including after
expanding level-one calls. The code-based reduction separately rules
out a uniform positive semidecision that inspects the programs.
Failure has the stated separator search. For total single-valued
closed graph targets with equality order, compactness and the product
and unit laws give continuous morphisms recoverable on letters.
The obstruction uses a multivalued source and leaves the finite
compiler theorem intact.

## Reviewed revisions

SHA-256 digests of the files in this directory at review time.

~~~text
4e7e25e0ab0e56fc7f537cc299b294c2a2b4b61df138bfdf9ab56f29875f2d5e  stable-expansion-proof.md
22c6714e6597dc6eb7e8a99b0667eb2c05060f491ab1aec2de31d0d8eb50e4d7  pointwise-hull.md
a4fbead76cf807fd301354cf597035fc0cbeeb270e5fa373d48a48512a9c9b89  support-compiler.md
56907890ee784de6d72f26940314d4deaa3517411bd1dca0b8b67cd5f083a6ac  trace-boundary.md
~~~

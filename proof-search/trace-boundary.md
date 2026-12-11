# What exact finite projections can decide

Use the [stable expansion definitions](stable-expansion-proof.md#supports-and-regular-traces)
with trivial group and trivial base. Write $K=\widehat{A^*}$.
A depth-zero presentation answers, for each finite observer $\beta$,
whether $r\in R(x)$ for some $x$ with $\beta x=c$. This is equivalent
to giving regular traces, since the group image records only emptiness.

**Boundary.** Every depth-zero relation has a uniformly computable
depth-one presentation. Even for a closed multiplicative source with
unit and cuts, a single entry of $R\uparrow_2 S$ at the trivial
observer has no uniform positive semidecision from such presentations.
The alphabet can be binary, the source label monoid can have two
elements, and $S$ can be the graph of one fixed finite morphism.
Both labels requested in the comparison can be idempotent.

## Level one gives regular tests

Let $S$ be a depth-zero target on a finite ordered monoid. Compute
$E=\bigcup_{y\in K} S(y)$ and each $S(a)$ by the trivial observer
and observers isolating letters. For a label $m$ let $L_m$ consist of
the finite words $w=a_1\cdots a_n$ satisfying
$$
 m\in E S(a_1) E\cdots S(a_n) E,
$$
with downward setwise products and value $E$ at the empty word.
This is a finite automaton calculation. The product is exactly the
set of labels carried by points of $K$ having $w$ as a scattered
subword. Indeed the clopen scattered-subword test is the product
$K a_1 K\cdots a_n K$ by compactness and density. Apply cuts in
one direction and products in the other. Thus $L_m$ is downward
closed for scattered subwords.

In pure order $P_1$ consists of finite unions of scattered-subword
tests. Consequently
$$
 \{x:m\in D_{P_1}^S(x)\}=\overline{L_m}.
$$
On finite words the equality follows by testing the word itself.
The left side is closed by compact projection, giving one inclusion.
For the converse, the complement of $L_m$ is regular and upward
closed. In a deterministic automaton for that complement, removing
loops from any accepting path gives an accepted scattered subword
shorter than the number of states. Thus the complement is a finite
union of scattered-subword tests, hence belongs to $P_1$. Its clopen
extension misses the entire $m$-row of $S$ by the product calculation.
It therefore excludes every point on the left.

For any finite string of level-one operations, join the automata for
all requested slots to the observer and query the original relation
in the resulting cells. This retains the common source and proves
the first assertion. In particular, the obstruction below survives
access to all level-one operations on the source.

## Putting a profinite parameter into a cut target

For an idempotent $e\in K$ put $I_e=K e K$. On the equality-ordered
monoid $\{1,0\}$ with absorbing zero define
$$
 R_e(x)=\{1\}\cup\{0:x\in I_e\}.
$$
The graph is closed by compactness and contains the unit. In fact
$R_e(xy)=R_e(x)R_e(y)$. The ideal property gives products. For cuts,
if $xy=p e q$, compare the cut $x|y$ with $pe|eq$ of the same word.
Either $x=peu$ or $y=ueq$ for some $u\in K$, so one factor carries
zero.

For completeness, this cut comparison follows by approximating both
factorizations simultaneously. Choose shrinking clopen neighbourhoods
of each of the four factors. The products for the two cuts are clopen
extensions of regular concatenations, and their intersection contains
the point in question. A finite word in the intersection has both
cuts. Pass to a subsequence with the same cut order and a convergent
intervening factor. This gives the asserted comparison in $K$.

For $B=\beta(K)$ the exact observer images of the rows at $1,0$ are
respectively $B$ and $B(\beta e)B$. Thus it suffices to present the
single parameter $e$ by its finite images.

## A fixed regular upper fibre

Take $A=\{b,c\}$, $d=bbc$, $v=(bc)^\omega$, and set
$$
 e_k=((bc)^{k!}d)^\omega\quad(k\ge1),\qquad
 e_\infty=(v d)^\omega,\qquad
 f=(v\,cc\,v d)^\omega.
$$
Let $\mu$ be the syntactic morphism of the regular language
$$
 U=A^*\setminus A^*d(bc)^*dA^*.
$$
Use $S(y)=\{\mu y\}$ with equality order and fix $m=\mu f$.
The whole fibre of $m$ lies in $\overline U$. Indeed in the finite
approximants $((bc)^n cc (bc)^n d)^j$ for $n,j\ge1$, the only
occurrences of $bb$ start the displayed delimiters $d$. Between
consecutive delimiters the gap contains $cc$, so it cannot be in
$(bc)^*$. Taking factorial exponents gives the claim.

At the trivial observer the entry $(0,\{m\})$ is present precisely if
$$
 \exists x\in I_e,\ y\in K\qquad x\le_{P_2}y,\quad \mu y=m.
$$

* For $e=e_k$ every such $x$ contains the contiguous finite factor
  $d(bc)^{k!}d$, already present in two consecutive copies of the
  period. Its occurrence is a $P_2$ test, using $A^*$ at the ends
  and $\{\varepsilon\}\in\mathrm{Bool}(P_1)$ between marked letters.
  Every upper point would therefore lie outside $\overline U$.
* For $e=e_\infty$ use $x=e_\infty$ and $y=f$. Both $v$ and
  $v\,cc\,v$ have every binary word as a scattered subword, hence
  agree on $\mathrm{Bool}(P_1)$. Polynomial insertion at the
  idempotent $v$ gives $v\le_{P_2}v(v\,cc\,v)v=v\,cc\,v$.
  Multiply by $d$ and take factorial powers and limits, using
  compatibility and closedness of the order.

## Uniformity and scope

Given a machine choose $e=e_k$ if its first halt occurs at step
$k\ge1$, and $e=e_\infty$ otherwise. For a finite observer with
image $B$, simulate through $|B|+1$ steps. If no halt has occurred,
use $\beta e_\infty$. This is exact even for a later halt, since
$(\beta(bc))^{k!}=(\beta(bc))^\omega$ for $k\ge |B|+1$ by eventual
periodicity. The outer idempotent power is computable in $B$.
The two row formulas now give a uniform depth-zero program, and
the first section gives a uniform depth-one program. A positive
semidecision for the specified entry would semidecide nonhalting.
Conversely, failure is semidecidable by enumerating $P_2$ separators
of the compact rows and checking them by finite projections.
Such a separator exists on failure by taking finite intersections
over the upper row and a finite union over the source row.

The example strengthens the singleton argument in
[Why the source promise matters](../src/main-fix.tex) by enforcing
products and cuts. It concerns arbitrary supplied presentations.
Each individual parameter here has an $\omega$-term, but the reduction
does not supply that term uniformly. It gives no impossibility for
inputs carrying explicit generation syntax or for the particular
rows built from literals in the stable expansion proof.

There is also a direct oracle obstruction. A terminating positive run
on $R_{e_\infty}$ can ask only finitely many depth-zero questions.
Take $k$ larger than all observer sizes in that run. Every answer is
identical on $R_{e_k}$, including for adaptively chosen observers.
The same argument applies after compiling level-one calls as above.
The machine reduction additionally covers algorithms that inspect
the code of the supplied projection programs.

The varying source is genuinely multivalued. A total single-valued
closed graph into a finite discrete monoid is continuous by compactness.
With equality order the target axioms make its map a morphism,
recoverable from its letter images by singleton observers. Thus a
pair of such graphs reduces to explicit finite morphisms. The fixed
upper graph in the counterexample shows that only the source needs
the extra freedom.

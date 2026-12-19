# Paperman III · One root for all merges from an idempotent tuple

Follow-up to the [six-page note](../clean-13/paperman-ideals.tex), source
`f3233663`. These proposals leave the algorithm and proofs in that version
available for comparison.

## A common root

Fix a tree $Q$ satisfying $(*)$ and an idempotent tuple $p\in U(Q)$.
There is a **single idempotent profinite word** $h_p$ such that every
entry obtainable by merging from $p$, on any root edge and at any position,
can be obtained at $h_p$. Each output has its own witness above $h_p$.
This assertion does not require a tuple containing all the outputs at once.

Indeed $P=\{v:p\in D_Q(v)\}$ is a nonempty compact subsemigroup.
Choose an idempotent

$$
                     h_p\in\bigcap_{v\in P}PvP .
$$

For $v_1,\ldots,v_n\in P$, the idempotent $(v_1\cdots v_n)^\omega$
belongs to each $Pv_iP$. Each power of exponent at least three has the
displayed occurrence of $v_i$ in an interior copy, with both surrounding
products in $P$. Compactness gives the simultaneous choice. Equivalently,
take an idempotent in the least ideal of $P$.

**Short version for the algorithm.** The student recommends fixing only the
particular $v\in P$ supplied by the comparison. Every power $v^n$ with
$n\ge3$ belongs to the compact set $PvP$. Hence $h=v^\omega=rvs$ with
$r,s\in P$. This suffices throughout the next proof, taking $v$ neutral at
level one by powering any root of $p$. The common choice above is a
strengthening one can state separately.

## The exact set of output entries

Use the hierarchy of Section 3, or, for Section 5, put
$\mathcal W_0=\mathcal G$. This changes no positive level since
$\mathcal C$ contains the Boolean algebra $\mathcal G$. The ordinary case
has trivial $\mathcal G,\mathcal C$ and the test on $\delta$ is vacuous.

Fix consecutive entries $e,f$ of $p$ on an edge of level $k$ to $S$.
The following rule gives exactly the possible output entries at this position.

1. For $k>1$, take $(d,p)$ from $U(S')$ where $S'$ attaches $Q$ to $S$
   at level $k-1$ with one position. At $k=1$, take $d\in U(S)$ at a
   neutral root, independently of $p$. In the ordinary case every root is neutral.
2. Output $m=edf$ whenever $\delta_p\preceq\delta_m$.

There is no test $edf=d$. Keep the premise test $p^2=p$.

**Every actual output occurs in the rule.** An actual merge at $h$ uses a
middle $d$ at some $z$ with $h\le_k z$. Thus $z\le_{k-1}h$, and at level
one $z$ is neutral. At higher levels apply attainment to the comparison
edge. Taking the output apart gives a witness for $m$ above $h$. Both roots
are neutral, so the test on $\delta$ holds.

**Every output of the rule occurs at $h_p$.** For $k>1$, taking $S'$ apart
gives $v\in P$ and $d\in D_S(z)$ with $z\le_{k-1}v$. At $k=1$ take
$v=h_p$, which agrees with the neutral $z$ on $\mathcal G$. In both cases
write $h_p=rvs$ with $r,s\in P$. Taking $p$ apart at $r,s$ gives

$$
 r\le_k x,\quad e\in D_S(x),\qquad s\le_k y,\quad f\in D_S(y).
$$

Consequently $w=xzy\le_{k-1}rvs=h_p$ and $m\in D_S(w)$.
Thus $w$ is neutral, since $\mathcal W_{k-1}$ contains $\mathcal G$.
The finite test gives $h_p\le_{\mathcal C}w$, hence $h_p\le_{\mathcal V_k}w$.
Section 4.4 allows this base comparison in the rooted merge. Its output is
$emf=m$.

For a direct proof, take flank witnesses $x',y'$ above $h_p$. The unmarked
copy argument gives $h_p\le_k h_pwh_p\le_k x'wy'$. The last word has
entry $emf=m$, so the original rule itself works at $h_p$.
This argument is already the hard inclusion of the identity
$D^{\mathcal V}=D^{\operatorname{Pol}(\mathcal V)}$. It can be proved
immediately after Section 2. Only the corollary on pairs requires attainment.

The exactness concerns **outputs**. Take the ordinary first level and the
nonemptiness morphism into $(\{0,1\},\max)$. For the diagonal premise at
$a^\omega$, the candidate $d=0$ produces $m=1$. No root of that premise
is below the empty word. Thus the candidate itself need not be available
there. The neutral-root test and the labeled generators in Section 5 are
still needed.

## Why the algorithm still tests the entire tuple

Let $\mu$ be the product of the syntactic morphism of $\{abba\}$ and
length modulo three, with codomain restricted to its image. All nonfactors of $abba$ have the
zero syntactic image. Put

$$
 c=\mu(aba)=(0,0),\quad m=\mu(aa)=(0,2),\quad r=\mu(abba).
$$

Then $c^2=c$, $cmc=m\ne c$ and $r^2=m\ne r$.
At $aba$ take a level-one edge with entry $r$ and a doubled level-two
edge with entries $c,c$, both to leaves. The premise $p=(c,r,c,c)$ is
available. Attach the first edge to the diagonal on the doubled edge
using $aba\le_1 abba$. Also $aa\le_1 aba$, so taking $d=m$ passes the
lower comparison, root-image idempotence, idempotence of both flanks and
$cdc=d$. Dropping $p^2=p$ would output $(c,r,m)$.

This tuple has **no realization**. The only profinite word of image $r$
is $abba$. Its level-one predecessors are scattered subwords of $abba$
(all are finite since none has a scattered subword of length five).
The only such predecessor of image $c$ is $aba$. The other length-three
possibilities $abb,bba$ and the empty word are factors. Now
$\{aba\}\in\mathcal W_2$, so every level-two successor of $aba$ is
$aba$ itself. Its image is not $m$. This leaves Section 4.1 intact,
since the premise has no idempotent profinite root.

## An alternative for Section 4.3

For a fixed $\gamma$, a finite derivation spells the word obtained by
concatenating its leaves and ignoring unary merges. If $t\in D_T(u)$,
then $u$ lies in the closure of the spellings of $(\gamma(u),t)$.
Indeed at every refinement $\alpha$ the forward implication of recovery
gives a derivation at $\alpha(u)$. Project it to $\gamma$. Its spelling
still agrees with $u$ modulo $\alpha$.

Rebracket each maximal region of products by Simon's theorem on the
finite pairs $(c,t)$, treating the results of merges as leaves of that
region. Spelling and value are preserved. Along a branch there are at
most $r$ merges, the remaining increases on the old root edges. The
finitely many expanded trees have a common Simon bound $H$. Thus
$(r+1)H+r$ bounds the total height.

For each resulting node value $s=(c,t)$, cover its possible spellings
by finitely many regular languages $B\subseteq\gamma^{-1}(c)$ with
$s\vdash R(\overline B)$. Induct on the bounded height. Letters and
the unit use their singleton languages, a merge inherits the premise
language and a binary node concatenates. At higher arity use the
first-to-last grouping of Section 4.3, with $B$, $B^2$ and
$B\gamma^{-1}(c)B$ for the three cases. The finite cover passes to
closures. Thus $(\gamma(u),t)\vdash R(u)$, as required.

One can equally cover spellings by compact sets as in the current proof,
omitting regularity. The new induction is on the derivations already in
use. An old merge simply inherits its premise's cover. The proof still
needs the height bound, finite covers, grouping and recovery.

# Two idempotent exceptional values, in either order

This extends [the ordered-junction construction](direct-blocks.md).
Keep its hypotheses on $i,V,W,T,P$, and assume $M=\langle T,a\rangle$
is aperiodic. In the overlap monoid $B_0$ of that note suppose
$f_0(T)\subseteq\{1,x,y\}$ with $x,y$ distinct nonidentity values
and $x^2=x$, $y^2=y$ **for the overlap product**. No commutativity
or condition (L) is imposed. Then the same lower-only construction,
with the interval change below, yields a stable cover of $M$.

## Finite product and interval change

Work over a finite monoid $B$ mapping onto $B_0$. Reduce words on
$x,y$ by merging adjacent equal letters. Keep each alternating word
of length less than $L$ exactly, and identify words of length at
least $L$ with the same first and last letters. This is a congruence
because multiplication cannot decrease the reduced length of either
nonempty factor and preserves the exterior endpoints. Choose $L\ge3$
so large that the map to $B_0$ factors through this quotient. Indeed
each alternating word is a power of $xy$ or $yx$ with at most one
last letter appended. Powers stabilize in $B_0$ since for a value
$[b]=a z$ its overlap powers have value $a z^n$ in $M$. Evaluate
$[b]$ via this quotient throughout. Use $f:T\to\{1,x,y\}\subseteq B$
with the original labels. Call a word of length at least $L$ long.

Compute $H,K,P',\tau,D$ exactly as in the first note with this $B$.
For each ordered choice of distinct letters $x,y$ put
$$
 A_{xy}\iff \exists g,b\in T:\quad f(g)=x,\quad f(b)=y,
 \quad (g,b)\text{ a directed }V\text{-pair on }T.
$$
If neither $1$ nor $x$ has a lower pair to $y$ (meaning between
the corresponding fibres of $f$), the language
$K_x=\operatorname{ev}_T^{-1}(f^{-1}(\{1,x\}))$ is in $V$ by finite
separation. Include its syntactic morphism in the observation of
(1) in this case, and do the same with the letters reversed.
The product observation still has all fibres in $W$.

Replace each occurrence of $D(s)$ in the state formula and in
multiplication by $E(s)$, defined by
$$
 E(s)=\{x,xyx\}\quad\text{if }D(s)=\{x\}\text{ and }A_{xy},
$$
with the symmetric rule for $y$, and $E(s)=D(s)$ otherwise.
The actual internal product $c$ is unchanged. In particular the
new rule never changes a set containing $1$.

To verify soundness, an interval with $D(s)=\{x\}$ has actual
label $x$, and its only role is between two marked factors.
Choose $u\le_V v$ of values $g,b$ as above. Write
$X=(a u)^\omega$ and $Y=(a u)^{\omega-1}a v(a u)^\omega$.
As in the first note $X\le_W Y$. Replace the **interior** of this
interval by $u X$, with upper choices $u X$ and $u Y$.
Between arbitrary exterior values $[h]$ and $[k]$ these choices
give $[h x k]$ and $[h x y x k]$, respectively, since a positive
run of $x$ contracts to $x$. The same computation holds with
either exterior value represented by any marked word beginning
and ending in $a$. It follows also by taking limits of the finite
powers in these formulas. Thus the delimiter sources supporting
$H$ remain independent, even when two changed intervals are
adjacent. Unchanged intervals retain their old witnesses. This
proves simultaneous soundness at the required projection.
Products still use $f(\tau(r)\tau(s))\subseteq D(rs)\subseteq E(rs)$
at a seam. Associativity, reachability and the size bound are unchanged.

## Triangle

For a marked idempotent write $C=E(rp)$, so $U C U=U$.
If $1\in U$, all interval sets and the seam admit $1$ and are
unchanged by the new rule. The first note's $K$ test proves the
triangle. Assume $1\notin U$.

If $U=\{x\}$, every internal set in its expression must be
contained in $\{1,x\}$, since a $y$ cannot disappear in a product
that evaluates to the short word $x$. In particular $H$ excludes
$y$. Some internal set must lack $1$, hence is $\{x\}$. Therefore
$A_{xy}$ is false by the new rule. There is also no neutral-to-$y$
pair by the choice of $H$. The observation includes $K_x$ and
every representative of the state has all internal intervals in
$K_x$. The consecutive-interval test of the first note with $K_x$
in place of $K$ applies to $(n,nmn)$ and to all alternative inner
endpoints at their unchanged observation values. Hence the middle
contributes only $1$ or $x$, giving $x$ in the sandwich. The case
$U=\{y\}$ is symmetric.

For all other nonunit $U$ we show $U B U\subseteq U$. First, if
$x\in U$, then $C$ contains $1$ or $x$, by $U C U=U$ and the fact
that all $U$-factors are nonempty. **All alternating words starting
and ending with $x$ then belong to $U$.** To see this, fix an
expression $U=H E_1 H\cdots E_k H$ and choices realizing $x$,
so each choice is $1$ or $x$. Since $U\ne\{x\}$, one factor has
an option involving $y$. If that factor is $H$, then $y\in H$
by its generating set. For an $E_j$ the option can be chosen as
$y$ or $xyx$, since the exceptional set $\{y,yxy\}$ could not
have contributed to $x$. Change only this one choice. The resulting
word has exactly one run of $y$ between possibly empty runs of
$x$, before long-word identification. Surround it with $x$ on
each side using seams $1$ or $x$ in $C$, possible since
$U C U C U=U$. This gives $xyx\in U$. Repetition with those same
seams proves the assertion. The proof works also for $L=3$ by
reading the words before projection. Interchange $x,y$ for the
other assertion.

If both $x,y$ belong to $U$, any alternating word from $x$ to
$y$ is obtained by appending $y$ to a word from $x$ to $x$ with
a seam chosen from $C\cap\{1,x\}$. The reverse holds too.
Thus for any pure letters $z,t\in U$ one has $z B t\subseteq U$.

Now fix $u,v\in U$. If either is long, $u b v$ has the same long
class for all $b$, so choosing a seam in $C$ suffices. Otherwise
write $u$ and $v$ as products in $(U C)^l U$ for $l>L$, possible
by idempotence. Each such spelling has a pure single-letter
$U$-factor. Indeed if every $U$-factor had reduced length at least
two, the total reduced length would be at least $l+2$, since
only one letter can be lost at each join of nonempty words.
Select such a factor $z$ in $u$ and $t$ in $v$. In $u b v$ the
portion from $z$ to $t$ inclusive evaluates in $z B t\subseteq U$.
Replacing the whole portion by this one $U$-factor leaves an
alternating list of $U$-factors and $C$-seams, proving $u b v\in U$.
This handles the two flanks even when their chosen pure factors differ.

## Scope and checkpoint

The unmarked case, termination, iteration, arbitrary input alphabet
and forest readout are as in the first note. The cover is aperiodic
when the starting cover is. Indeed for any nonempty subset of $B$,
a product of more than $L$ factors either has a factor equal to $1,x,y$
which can be duplicated, or is long and duplication of any factor
preserves the exterior endpoints. Its successive set powers therefore
eventually increase and stabilize. The cover need not preserve
$x^2=x^3$. For example take the rectangular band on two rows and
columns with identity adjoined, generated by the two diagonal entries.
In the triple construction of the first note with this band and
a three-element chain, every marked square equals its cube because
the internal product is a band product of the form $c b c$ and
$c b c b c=c b c$. Choose $L\ge 6$ in the new construction.
A state with actual internal word $x$ and seam $y$ then distinguishes
$xyx$ from $xyxyx$ at the square and cube. Such a state is represented
by $\# t_x\# t_y$ using lifts of letters with those labels.

The argument uses the idempotence of the two labels specifically when
isolating one $y$ among otherwise pure $x$ choices and when the
insertion leaves the source $x$ unchanged. With a nonidempotent $x$,
the source of that insertion is $x^\omega$, so it cannot generally
be substituted at one $x$ interval. A next test is whether groups of
consecutive equal junctions can be replaced at the threshold for
$x^\omega$ while retaining other arms that alternate at those same
positions. There are no running jobs.

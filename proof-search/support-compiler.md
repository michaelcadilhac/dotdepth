# A finite syntax for support and trace computation

Use the notation of [the stable expansion proof](stable-expansion-proof.md).
The extra ingredient is the [pointwise hull identity](pointwise-hull.md). With this
identity, a single binary support operation suffices. The input to the
algorithm is a finite expression, and its output at a finite observer
is a table of regular languages. Termination uses a closure argument
that also covers additions nested inside the target of another addition.

## Expressions

Use finite expressions for closed downset-valued relations on $K$.
The leaves give arbitrary finite downsets at a literal
$u\in A\cup\{\varepsilon\}$ and nothing elsewhere. Allow finite
unions, weakened products, adjoining the value of a finite observer
as an equality coordinate, and reordering and regrouping direct
product coordinates. Use two further constructors.

* Form $[B]$ when $B$ contains the unit at $\varepsilon$ and admits cuts.
* Form $C_i(Q,S)$ when $Q,S$ are targets, the label monoid of $Q$ is
  $L\times\mathcal D(D)$ with $D$ the label monoid of $S$, and
  $(l,F)\in Q(x)$ implies $F\subseteq D_{P_i}^S(x)$. This is the
  weakened strict addition of the stable expansion proof at level $i$,
  changing only $F$.

These side conditions are invariants of the constructions. No algorithm
to check arbitrary semantic assertions about an expression is needed.
In particular $C_i(Q,S)$ alone need not be a target. Write
$$
 A_i(Q,S)=Q\cup Q C_i(Q,S) Q .
$$
The cut argument in the stable expansion proof gives cuts for $A_i$
and for the hull of any admissible generator. Thus $[A_i(Q,S)]$ is
a target. Soundness of the addition follows by polynomial insertion,
and soundness of the hull by closed products.

## Compiling one support

For a target $T$ on $E$, put $D(x)=D_{P_k}^T(x)$.
Given $R,T$, construct an expression $R\uparrow_k T$ whose labels at
$x$ are exactly $(r,G)$ with $r\in R(x)$ and
$G\in\mathcal D(E)$ contained in $D(x)$. The full support satisfies
$D(xy)=D(x)D(y)$ by transfer of cuts and the target laws. Thus the
operation preserves any unit, product and cut laws present in $R$.
In particular for a cut one may take both full supports and then weaken.

The compiler first obtains the finitely many $D(u)$ at literals from
traces of $T$ as specified below. Its remaining recursion is structural
on $R$. At a literal use the known label table and every subdownset of
the computed support. Pass through unions, observer coordinates and
coordinate permutations, extending any permutation by the identity on
the new coordinate. Pass through a product by applying the operation
to both factors and taking their weakened product. This last equality
uses the full supports on both sides of each factorization.

At an addition the rule, up to switching the two demand coordinates, is
$$
 C_i(Q,S)\uparrow_k T=C_i(Q\uparrow_k T,S) .                 \tag{A}
$$
In the right operand of the equality read the old record as
$((l,G),F)$, so only $F$ changes. At $H^2=H$ one can extend an old
idempotent record by $D(H)$, itself idempotent, and weaken the result
to any requested $G$. Conversely forget the new coordinate in the old
record and retain its requested subdownset at the same $H$. Strictness
is unchanged. The old soundness condition is preserved by projection.
There is no comparison between $i$ and $k$ in this proof.

At a hull use the pointwise identity
$$
 [B]\uparrow_k T=Q_b,\qquad Q_0=[B\uparrow_k T],\qquad
 Q_{n+1}=[A_k(Q_n,T)],                                      \tag{B}
$$
where $b$ is the maximum strict principal two-sided ideal depth in
$\mathcal D(E)$. The only recursive compilation is on $B$. The finite
rounds simply build expressions. The generator of $Q_0$ has the unit
and cuts by preservation, and its support condition persists in all
rounds. In particular no observer is needed to compile a hull.

## Evaluating traces

At a finite observer $\beta$, compute regular $U_{c,r}$ with
$$
 \pi(\overline{U_{c,r}})=\{\pi x:\beta x=c,\ r\in R(x)\}.
$$
Use singleton or empty languages at leaves, join observers for an
observer coordinate, reindex permutations, and take unions and
concatenations for the corresponding operations. For a weakened
product sum over factor entries with exact observer product and
label product dominating the requested label. For $[B]$ use paths
in the monoid of observer and label starting at its unit, multiplying
by $(c,r)$ on an edge reading the corresponding trace of $B$, and
accepting at the prescribed observer and any dominating label.
This works because projected closures multiply and compact projection
takes the closure of a union to the closure of the projected union.

The traces used at the start of compilation give $T(u)$ by a finite
observer isolating $u$ and a regular nonemptiness test. For $k>1$
the singleton belongs to $P_k$ by the scattered subword tests and
Boolean closure, so $D(u)=T(u)$. For $k=1$ compute $D(\varepsilon)$
by the group identity test on traces of $T$ at $\delta$-values $d$
with $\delta\varepsilon\preceq d$. Indeed comparison from the unit
in $P_1$ is equivalent to comparison from the unit in $C$ by insertion,
and forces group identity. Now
$D(a)=D(\varepsilon)T(a)D(\varepsilon)$ by marked cut transfer and
multiplication. Only traces of the fixed target are used.

At $C_i(Q,S)$ use the exact addition calculation (8) in the stable
expansion proof. For idempotents $t=(l,F),c$, collect all $m$ admitting
$$
 t\in Q(h),\quad \beta h=c,\quad m\in S(z),\quad
 \pi h=\pi z=1,\quad h\le_{V_i}z.
$$
At $i=1$ use separate identity tests on $Q,S$ with the finite
$\delta$ comparison. At $i>1$, adjoin $(\beta,\delta)$ to $Q$ as
equality coordinates to get $Q'$. Compile and evaluate
$$
 S\uparrow_{i-1}Q'                                             \tag{C}
$$
at $\delta$. Require identity in a trace at value $d'$ with label
$m$ and demand containing $(t,c,d)$ for some $d\preceq d'$.
Indeed $z\le_{P_{i-1}} h$ forces matching group values, and the finite
comparison gives $h\le_C z$ on this fibre. Together these are precisely
the required comparison. Conversely take the full support at $z$.

For the collected set $J^*$ emit $\{\varepsilon\}$ at $c$ for all
weakenings of $t[J^*]$ if the update is strict. This is exact by the
common idempotent argument of (8). Multiply one $h$ for each passing
slot and take the omega power. Around each chosen occurrence the two
flanks carry $t$ by using an extra limiting block on either side.
Their actual upper witnesses and the middle $z$ give
$FJ^*F\subseteq J(H)$ at that one idempotent $H$, so $F^2=F$
realizes the emitted update there. The reverse inclusion uses the
actual idempotent as $h$. Every such source has group value one.

## Termination by closure

Call an expression **good at zero** if its trace algorithm terminates
with correct traces at every observer. Recursively, let $G_k$ for $k>0$ be the largest
class of expressions good at zero closed under the rule
$$
 R\in G_k,\qquad 1\le l\le k,\qquad
 T\in G_{l-1}\text{ a target}
 \quad\Longrightarrow\quad R\uparrow_l T\in G_k .
$$
Here $G_0$ denotes goodness at zero. The conclusion refers to the expression returned by the specified
compiler, without closure under arbitrary semantic equivalence.
The compiler in this rule always
terminates and is exact since its target has correct terminating traces
and the remaining steps are structural. The largest class exists by taking the union
of all classes with these properties. In particular $G_k\subseteq
G_{k-1}$ by dropping the last closure requirement. These classes
are only for the proof. The algorithm never tests membership in them.

**Claim.** $G_k$ contains the literals and is closed under the ordinary
constructors including admissible hulls. It also contains
$C_i(Q,S)$ whenever $i\le k+1$, $Q\in G_k$ and $S\in G_{i-1}$,
subject to the expression conditions above.

At zero the ordinary operations use only terminating constituent
traces, as does $C_1$. The trace rules prove correctness in each case. Assume the claim at $k-1$. Generate a class
$X$ from $G_k$ and literals by ordinary constructors including hulls,
and by $C_i(Q,S)$ with $i\le k$, $Q\in X$, $S\in G_{i-1}$.
By the induction hypothesis $X\subseteq G_{k-1}$, so every member
has correct terminating traces. Moreover $X$ is closed under the rule defining
$G_k$. Induct on its construction. A starting member of $G_k$ uses
its defining property. Literals and ordinary operations follow from
the compiler rules. In (A) only $Q$ is compiled, keeping $S$ unchanged.
In (B) the compiled generator belongs to $X$ by induction, and every
round uses only ordinary constructors and an allowed $C_l$ with the
given target in $G_{l-1}$. Thus $X\subseteq G_k$ by maximality.

It remains to allow $C_{k+1}(Q,S)$ with both operands in $G_k$.
All such expressions have correct terminating traces. Indeed $Q'\in G_k$
by the observer case just proved, hence $Q'\in G_{k-1}$, and (C)
belongs to $G_k$ by its defining rule. These expressions together
with all finite sequences of coordinate permutations and regroupings
are closed under that same rule
by (A), since the new source operand still belongs to $G_k$ and the
target is untouched. Maximality proves the claim.

Finally take $k$ at least the largest addition index in the original
finite expression. Structural induction using the claim and
$G_k\subseteq G_{i-1}$ for $i\le k+1$ puts the expression in $G_k$.
This proves total and correct trace evaluation and makes compilation
available for every finite target expression. The argument permits arbitrarily many copies of high-level additions in
the targets of lower ones.
